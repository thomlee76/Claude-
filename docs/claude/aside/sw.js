const CACHE = 'yeopjari-v1';
const SHELL = ["./", "index.html", "data.js", "manifest.webmanifest", "fonts/pretendard-sub.woff2", "icons/icon-192.png", "icons/icon-512.png", "icons/apple-touch-icon.png", "img/L01-1.webp", "img/L01-2.webp", "img/L01-3.webp", "img/L01-4.webp", "img/L02-1.webp", "img/L02-2.webp", "img/L02-3.webp", "img/L02-4.webp", "img/L03-1.webp", "img/L03-2.webp", "img/L03-3.webp", "img/L03-4.webp", "img/L04-1.webp", "img/L04-2.webp", "img/L04-3.webp", "img/L04-4.webp", "img/L05-1.webp", "img/L05-2.webp", "img/L05-3.webp", "img/L05-4.webp", "img/L06-1.webp", "img/L06-2.webp", "img/L06-3.webp", "img/L06-4.webp", "img/L07-1.webp", "img/L07-2.webp", "img/L07-3.webp", "img/L07-4.webp", "img/L08-1.webp", "img/L08-2.webp", "img/L08-3.webp", "img/L08-4.webp", "img/L09-1.webp", "img/L09-2.webp", "img/L09-3.webp", "img/L09-4.webp", "img/L10-1.webp", "img/L10-2.webp", "img/L10-3.webp", "img/L10-4.webp", "img/L11-1.webp", "img/L11-2.webp", "img/L11-3.webp", "img/L11-4.webp", "img/L12-1.webp", "img/L12-2.webp", "img/L12-3.webp", "img/L12-4.webp", "img/X-1.webp", "img/X-2.webp", "img/X-3.webp", "img/X-4.webp", "video/L01.jpg", "video/L02.jpg", "video/L03.jpg", "video/L04.jpg", "video/L05.jpg", "video/L06.jpg", "video/L07.jpg", "video/L08.jpg", "video/L09.jpg", "video/L10.jpg", "video/L11.jpg", "video/L12.jpg"];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET' || url.origin !== location.origin || url.pathname.endsWith('.mp4')) return;
  e.respondWith(
    fetch(e.request).then(r => { const copy = r.clone(); caches.open(CACHE).then(c => c.put(e.request, copy)); return r; })
      .catch(() => caches.match(e.request, {ignoreSearch: true}))
  );
});
