const CACHE="duet-5a96437d66";const CORE=7;const PRECACHE=["./", "index.html", "manifest.webmanifest", "icons/icon.svg", "icons/icon-192.png", "icons/icon-512.png", "icons/apple-touch-icon.png", "img/header.webp", "img/quiz.webp", "img/s1.webp", "img/s10.webp", "img/s10a.webp", "img/s10b.webp", "img/s10c.webp", "img/s1a.webp", "img/s1b.webp", "img/s1c.webp", "img/s2.webp", "img/s2a.webp", "img/s2b.webp", "img/s2c.webp", "img/s3.webp", "img/s3a.webp", "img/s3b.webp", "img/s3c.webp", "img/s4.webp", "img/s4a.webp", "img/s4b.webp", "img/s4c.webp", "img/s5.webp", "img/s5a.webp", "img/s5b.webp", "img/s5c.webp", "img/s6.webp", "img/s6a.webp", "img/s6b.webp", "img/s6c.webp", "img/s7.webp", "img/s7a.webp", "img/s7b.webp", "img/s7c.webp", "img/s8.webp", "img/s8a.webp", "img/s8b.webp", "img/s8c.webp", "img/s9.webp", "img/s9a.webp", "img/s9b.webp", "img/s9c.webp", "img/win.webp", "video/s1-poster.jpg", "video/s2-poster.jpg", "video/s3-poster.jpg", "video/s4-poster.jpg", "video/s5-poster.jpg", "video/s6-poster.jpg", "video/s7-poster.jpg", "video/s8-poster.jpg", "video/s9-poster.jpg", "video/s10-poster.jpg"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(PRECACHE.slice(0,CORE))).then(()=>self.skipWaiting()))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>(k.startsWith("duet-")&&k!==CACHE)||k==="duetvid").map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
async function ensure(){const c=await caches.open(CACHE);const have=new Set((await c.keys()).map(r=>new URL(r.url).pathname));
  const base=new URL("./",self.registration.scope);const miss=PRECACHE.filter(p=>!have.has(new URL(p,base).pathname));
  for(let i=0;i<miss.length;i+=6){await Promise.all(miss.slice(i,i+6).map(p=>c.add(p).catch(()=>{})))}}
self.addEventListener("message",e=>{if(e.data==="ensure")e.waitUntil(ensure())});
/* 영상: 사용자가 저장 버튼으로 받은 것만 duetvid 캐시에 있다. 구간 요청(Range)은 캐시에서 잘라 206으로 돌려준다 */
async function vidResp(req){const c=await caches.open("duetvid2");const hit=await c.match(req.url,{ignoreSearch:true});
  if(!hit){try{return await fetch(req)}catch(err){return Response.error()}}
  const blob=await hit.blob(),size=blob.size,h={"Content-Type":"video/mp4","Accept-Ranges":"bytes"};
  const m=/bytes=(\d*)-(\d*)/.exec(req.headers.get("range")||"");
  if(!m)return new Response(blob,{status:200,headers:Object.assign({"Content-Length":String(size)},h)});
  let s,en;if(m[1]===""){s=Math.max(0,size-Number(m[2]));en=size-1}else{s=Number(m[1]);en=m[2]===""?size-1:Math.min(Number(m[2]),size-1)}
  if(s>=size)return new Response(null,{status:416,headers:{"Content-Range":"bytes */"+size}});
  return new Response(blob.slice(s,en+1),{status:206,headers:Object.assign({"Content-Range":"bytes "+s+"-"+en+"/"+size,"Content-Length":String(en-s+1)},h)})}
self.addEventListener("fetch",e=>{const u=new URL(e.request.url);if(e.request.method!=="GET"||u.origin!==location.origin)return;
  if(/\.mp4$/.test(u.pathname)){e.respondWith(vidResp(e.request));return}
  if(e.request.mode==="navigate"||/\/index\.html$/.test(u.pathname)){
    e.respondWith((async()=>{const c=await caches.open(CACHE);
      try{const ctl=new AbortController();const t=setTimeout(()=>ctl.abort(),4000);
        const r=await fetch(e.request,{cache:"no-store",signal:ctl.signal});clearTimeout(t);
        if(r.ok){c.put("index.html",r.clone());return r}}catch(err){}
      return (await c.match("index.html"))||(await c.match("./"))||Response.error()})());return}
  e.respondWith((async()=>{const c=await caches.open(CACHE);const hit=await c.match(e.request,{ignoreSearch:true});if(hit)return hit;
    try{const r=await fetch(e.request);if(r.ok)c.put(e.request,r.clone());return r}catch(err){return Response.error()}})())});
