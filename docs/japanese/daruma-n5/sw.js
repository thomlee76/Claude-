const CACHE="daruma-n5-323f9de74c";const IMGC="daruma-n5-img";const PRECACHE=["./", "index.html", "words.js", "tips.js", "manifest.webmanifest", "icon-192.png", "icon-512.png", "apple-touch-icon.png", "m2/cheer.webp", "m2/read.webp", "m2/recall.webp", "m2/star.webp", "m2/think.webp", "m2/walk.webp", "fonts/pt-var.woff2", "fonts/zmg-700.woff2", "fonts/zmg-900.woff2"];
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
