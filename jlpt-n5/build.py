#!/usr/bin/env python3
"""그림 변환과 오프라인 목록 생성.
사용: python3 build.py [PNG 폴더]
 - PNG 폴더가 주어지면 <id>.png 를 img/<id>.webp (600px)로 변환한다.
 - assets.js (그림이 있는 단어 id 목록)와 sw.js (오프라인 캐시 목록)를 다시 만든다.
 - 영상(epNN.mp4)은 별도 저장소 n5-video에 있다. N5_VIDEO_DIR로 그 폴더를 주면 videos.js (영상 강의 목록)를 다시 만든다.
   영상은 용량이 커서 자동 캐시에 넣지 않는다. 사용자가 '오프라인 저장'한 편만 n5vid 캐시에 들어가고,
   서비스 워커가 구간 요청(Range)을 캐시에서 처리한다. 저장하지 않은 편은 네트워크로 스트리밍한다.
"""
import hashlib, json, os, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
IMG = ROOT / "img"
IMG.mkdir(exist_ok=True)

if len(sys.argv) > 1:
    from PIL import Image
    for p in sorted(Path(sys.argv[1]).glob("*.png")):
        im = Image.open(p).convert("RGB")
        if max(im.size) > 600:
            im.thumbnail((600, 600), Image.LANCZOS)
        im.save(IMG / (p.stem + ".webp"), "WEBP", quality=80, method=6)

ids = sorted(p.stem for p in IMG.glob("*.webp"))
(ROOT / "assets.js").write_text("window.IMGS=" + json.dumps(ids, separators=(",", ":")) + ";\n", encoding="utf-8")

# 영상 파일은 별도 저장소(thomlee76/n5-video, GitHub Pages)에 둔다 — 이 사이트의 1GB 한도를 넘지 않기 위해서다.
# 목록을 다시 만들 때: N5_VIDEO_DIR=<n5-video 체크아웃 경로> python3 build.py
# N5_VIDEO_DIR이 없거나 mp4가 없으면 기존 videos.js의 목록을 그대로 쓴다. 포스터(video/epNN.jpg)는 이 폴더에 둔다.
VIDEO_BASE = "https://thomlee76.github.io/n5-video/"
VID = Path(os.environ.get("N5_VIDEO_DIR", ROOT / "video"))
vids = []
for p in sorted(VID.glob("ep*.mp4")):
    n = int(p.stem[2:])
    v = {"n": n, "b": p.stat().st_size}
    if shutil.which("ffprobe"):
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                             capture_output=True, text=True).stdout.strip()
        if out:
            sec = round(float(out))
            v.update(s=sec, t="%d:%02d" % (sec // 60, sec % 60))
    vids.append(v)
VJS = ROOT / "videos.js"
if not vids and VJS.exists():
    m = re.search(r"window\.VIDS=(\[.*?\]);", VJS.read_text(encoding="utf-8"))
    vids = json.loads(m.group(1)) if m else []
VJS.write_text("window.VBASE=" + json.dumps(VIDEO_BASE) + ";window.VIDS=" + json.dumps(vids, separators=(",", ":")) + ";\n", encoding="utf-8")

core = ["./", "index.html", "words.js", "assets.js", "videos.js", "manifest.webmanifest",
        "icon-192.png", "icon-512.png", "apple-touch-icon.png"]
files = core + ["img/%s.webp" % i for i in ids] + ["video/ep%02d.jpg" % v["n"] for v in vids]
h = hashlib.sha1()
for f in files[1:]:
    p = ROOT / f
    if p.exists():
        h.update(f.encode()); h.update(p.read_bytes())
ver = h.hexdigest()[:10]

SW = r'''const CACHE="n5-%s";const CORE=%d;const PRECACHE=%s;
self.addEventListener("install",e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(PRECACHE.slice(0,CORE))).then(()=>self.skipWaiting()))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith("n5-")&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
async function ensure(){const c=await caches.open(CACHE);const have=new Set((await c.keys()).map(r=>new URL(r.url).pathname));
  const base=new URL("./",self.registration.scope);const miss=PRECACHE.filter(p=>!have.has(new URL(p,base).pathname));
  for(let i=0;i<miss.length;i+=8){await Promise.all(miss.slice(i,i+8).map(p=>c.add(p).catch(()=>{})))}}
self.addEventListener("message",e=>{if(e.data==="ensure")e.waitUntil(ensure())});
/* 영상: 사용자가 '저장'한 편만 n5vid 캐시에 보관(버전이 바뀌어도 지우지 않음). 구간 요청(Range)을 캐시에서 잘라 돌려준다 */
const VC="n5vid",VSET=new Set();
const vk=u=>{u=new URL(u);return u.origin+u.pathname};
caches.open(VC).then(c=>c.keys()).then(ks=>ks.forEach(r=>VSET.add(vk(r.url)))).catch(()=>{});
self.addEventListener("message",e=>{const d=e.data;if(d&&d.vid){const p=vk(d.url);if(d.vid==="add")VSET.add(p);else VSET.delete(p)}});
async function vidResp(req){const c=await caches.open(VC);const hit=await c.match(req.url,{ignoreSearch:true});
  if(!hit){try{return await fetch(req)}catch(err){return Response.error()}}
  const blob=await hit.blob(),size=blob.size,h={"Content-Type":"video/mp4","Accept-Ranges":"bytes"};
  const m=/bytes=(\d*)-(\d*)/.exec(req.headers.get("range")||"");
  if(!m)return new Response(blob,{status:200,headers:Object.assign({"Content-Length":String(size)},h)});
  let s,en;if(m[1]===""){s=Math.max(0,size-Number(m[2]));en=size-1}else{s=Number(m[1]);en=m[2]===""?size-1:Math.min(Number(m[2]),size-1)}
  if(s>=size)return new Response(null,{status:416,headers:{"Content-Range":"bytes */"+size}});
  return new Response(blob.slice(s,en+1),{status:206,headers:Object.assign({"Content-Range":"bytes "+s+"-"+en+"/"+size,"Content-Length":String(en-s+1)},h)})}
self.addEventListener("fetch",e=>{const u=new URL(e.request.url);if(e.request.method!=="GET")return;
  if(/\.mp4$/.test(u.pathname)){if(VSET.has(u.origin+u.pathname)||!self.navigator.onLine)e.respondWith(vidResp(e.request));return}
  if(u.origin!==location.origin)return;
  if(e.request.mode==="navigate"||/\/(index\.html|words\.js|assets\.js|videos\.js)$/.test(u.pathname)){
    const key=e.request.mode==="navigate"?"index.html":e.request;
    e.respondWith((async()=>{const c=await caches.open(CACHE);
      try{const ctl=new AbortController();const t=setTimeout(()=>ctl.abort(),4000);
        const r=await fetch(e.request,{cache:"no-store",signal:ctl.signal});clearTimeout(t);
        if(r.ok){c.put(key,r.clone());return r}}catch(err){}
      return (await c.match(key,{ignoreSearch:true}))||(await c.match("./"))||Response.error()})());return}
  e.respondWith((async()=>{const c=await caches.open(CACHE);const hit=await c.match(e.request,{ignoreSearch:true});if(hit)return hit;
    try{const r=await fetch(e.request);if(r.ok)c.put(e.request,r.clone());return r}catch(err){return Response.error()}})())});
'''
(ROOT / "sw.js").write_text(SW % (ver, len(core), json.dumps(files)), encoding="utf-8")
print("images:", len(ids), "cache:", "n5-" + ver)
