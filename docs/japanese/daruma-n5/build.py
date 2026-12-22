#!/usr/bin/env python3
"""sw.js(오프라인 캐시 목록)를 다시 만든다. 앱 파일을 고친 뒤 실행: python3 build.py
그림은 ../jlpt-n5/img 의 것을 그대로 쓰고, 앱이 처음 열릴 때 서비스 워커가 받아 둔다."""
import hashlib, json
from pathlib import Path
ROOT = Path(__file__).resolve().parent
core = ["./", "index.html", "words.js", "tips.js", "manifest.webmanifest", "icon-192.png", "icon-512.png",
        "apple-touch-icon.png"] + sorted("m2/" + p.name for p in (ROOT / "m2").glob("*.webp")) + sorted("fonts/" + p.name for p in (ROOT / "fonts").glob("*.woff2") if p.name != "sm-800.woff2")
h = hashlib.sha1()
for f in core[1:]:
    h.update(f.encode()); h.update((ROOT / f).read_bytes())
SW = r'''const CACHE="daruma-n5-%s";const IMGC="daruma-n5-img";const PRECACHE=%s;
self.addEventListener("install",e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(PRECACHE)).then(()=>self.skipWaiting()))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith("daruma-n5-")&&k!==CACHE&&k!==IMGC).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
async function ensure(urls){const c=await caches.open(IMGC);const have=new Set((await c.keys()).map(r=>r.url));const miss=urls.filter(u=>!have.has(u));
  for(let i=0;i<miss.length;i+=8){await Promise.all(miss.slice(i,i+8).map(u=>c.add(u).catch(()=>{})))}}
self.addEventListener("message",e=>{if(e.data&&e.data.ensure)e.waitUntil(ensure(e.data.ensure))});
self.addEventListener("fetch",e=>{const u=new URL(e.request.url);if(e.request.method!=="GET"||u.origin!==location.origin)return;
  if(/\/jlpt-n5\/img\//.test(u.pathname)){e.respondWith((async()=>{const c=await caches.open(IMGC);const hit=await c.match(e.request);if(hit)return hit;
    try{const r=await fetch(e.request);if(r.ok)c.put(e.request,r.clone());return r}catch(err){return Response.error()}})());return}
  if(!u.pathname.startsWith(new URL("./",self.registration.scope).pathname))return;
  if(e.request.mode==="navigate"||/\/(index\.html|words\.js|tips\.js)$/.test(u.pathname)){const key=e.request.mode==="navigate"?"index.html":e.request;
    e.respondWith((async()=>{const c=await caches.open(CACHE);
      try{const ctl=new AbortController();const t=setTimeout(()=>ctl.abort(),4000);const r=await fetch(e.request,{cache:"no-store",signal:ctl.signal});clearTimeout(t);
        if(r.ok){c.put(key,r.clone());return r}}catch(err){}
      return (await c.match(key,{ignoreSearch:true}))||(await c.match("./"))||Response.error()})());return}
  e.respondWith((async()=>{const c=await caches.open(CACHE);const hit=await c.match(e.request,{ignoreSearch:true});if(hit)return hit;
    try{const r=await fetch(e.request);if(r.ok)c.put(e.request,r.clone());return r}catch(err){return Response.error()}})())});
'''
(ROOT / "sw.js").write_text(SW % (h.hexdigest()[:10], json.dumps(core)), encoding="utf-8")
print("cache:", h.hexdigest()[:10], "files:", len(core))
