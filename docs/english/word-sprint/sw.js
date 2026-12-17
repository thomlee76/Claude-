const CACHE = "ws-62ce49419e";
const MEDIA = "ws-media";
const FONTS = "ws-fonts";
const PRECACHE = ["./", "index.html", "manifest.webmanifest", "icon-192.png", "icon-512.png", "apple-touch-icon.png", "img/app-icon-512.png", "img/app-icon-64.png"];
const FONT_HOSTS = ["fonts.googleapis.com", "fonts.gstatic.com", "cdn.jsdelivr.net"];
self.addEventListener("install", e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(PRECACHE)).then(() => self.skipWaiting())) });
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith("ws-") && k !== CACHE && k !== MEDIA && k !== FONTS).map(k => caches.delete(k)))).then(() => self.clients.claim())) });
self.addEventListener("fetch", e => {
  const u = new URL(e.request.url);
  if (e.request.method !== "GET") return;
  /* шрифты: из кэша, обновляем в фоне */
  if (FONT_HOSTS.includes(u.hostname)) {
    e.respondWith((async () => { const c = await caches.open(FONTS); const hit = await c.match(e.request);
      const net = fetch(e.request).then(r => { if (r.ok || r.type === "opaque") c.put(e.request, r.clone()); return r }).catch(() => hit || Response.error());
      return hit || net })()); return }
  if (u.origin !== location.origin) return;
  /* картинки слов: кэш навсегда */
  if (/\/img\//.test(u.pathname)) {
    e.respondWith((async () => { const c = await caches.open(MEDIA); const hit = await caches.match(e.request, {ignoreSearch: true}); if (hit) return hit;
      try { const r = await fetch(e.request); if (r.ok) c.put(e.request, r.clone()); return r } catch (err) { return Response.error() } })()); return }
  /* страница: сначала сеть (свежая версия), без сети — из кэша */
  if (e.request.mode === "navigate" || u.pathname.endsWith("/index.html")) {
    e.respondWith((async () => { const c = await caches.open(CACHE);
      try { const ctl = new AbortController(); const t = setTimeout(() => ctl.abort(), 4000);
        const r = await fetch(e.request, {cache: "no-store", signal: ctl.signal}); clearTimeout(t);
        if (r.ok) { c.put("index.html", r.clone()); return r } } catch (err) {}
      return (await c.match("index.html")) || (await c.match("./")) || Response.error() })()); return }
  e.respondWith((async () => { const c = await caches.open(CACHE); const hit = await c.match(e.request, {ignoreSearch: true}); if (hit) return hit;
    try { const r = await fetch(e.request); if (r.ok && r.status === 200) c.put(e.request, r.clone()); return r } catch (err) { return Response.error() } })());
});
