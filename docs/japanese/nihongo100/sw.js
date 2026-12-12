// 日本語文法100 — offline cache. Bump CACHE when files change.
const CACHE = "nihongo100-2026-12-12.1";
const ASSETS = ["./", "./index.html", "./manifest.webmanifest", "./apple-touch-icon.png", "./icon-512.png"];
const FONT_HOSTS = ["fonts.googleapis.com", "fonts.gstatic.com"];
self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys()
    .then(ks => Promise.all(ks.filter(k => k.startsWith("nihongo100-") && k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
function timeout(ms) { return new Promise((_, rej) => setTimeout(() => rej(new Error("timeout")), ms)); }
self.addEventListener("fetch", e => {
  const r = e.request;
  if (r.method !== "GET") return;
  const url = new URL(r.url);
  // Google Fonts: cache on first use, then serve from cache.
  if (FONT_HOSTS.includes(url.hostname)) {
    e.respondWith(caches.open(CACHE).then(c => c.match(r).then(hit => hit ||
      fetch(r).then(res => { if (res.ok || res.type === "opaque") c.put(r, res.clone()); return res; })
    )));
    return;
  }
  if (url.origin !== location.origin) return;
  // Page: network first (3 s), fall back to cached copy offline.
  if (r.mode === "navigate") {
    e.respondWith(
      Promise.race([fetch(r), timeout(3000)])
        .then(res => { if (res.ok) { const cp = res.clone(); caches.open(CACHE).then(c => c.put("./index.html", cp)); } return res; })
        .catch(() => caches.match("./index.html"))
    );
    return;
  }
  e.respondWith(caches.match(r).then(hit => hit || fetch(r)));
});
