const CACHE = 'yeopjari-v3';
const VC = 'yeopjari-vid';            // 사용자가 저장한 영상: 버전이 바뀌어도 지우지 않음
const SHELL = __SHELL__;
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE && k !== VC).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
// 저장된 영상은 캐시에서 꺼내 Range(206) 요청까지 처리한다 — iOS Safari는 영상 재생에 Range가 필요하다
async function video(req) {
  const hit = await (await caches.open(VC)).match(req.url, {ignoreSearch: true});
  if (!hit) return fetch(req);
  const blob = await hit.blob(), size = blob.size, h = {'Content-Type': 'video/mp4', 'Accept-Ranges': 'bytes'};
  const m = /bytes=(\d*)-(\d*)/.exec(req.headers.get('range') || '');
  if (!m) return new Response(blob, {status: 200, headers: {...h, 'Content-Length': String(size)}});
  let s, en;
  if (m[1] === '') { s = Math.max(0, size - Number(m[2])); en = size - 1; }
  else { s = Number(m[1]); en = m[2] === '' ? size - 1 : Math.min(Number(m[2]), size - 1); }
  if (s >= size) return new Response(null, {status: 416, headers: {'Content-Range': 'bytes */' + size}});
  return new Response(blob.slice(s, en + 1), {status: 206, headers: {...h, 'Content-Range': `bytes ${s}-${en}/${size}`, 'Content-Length': String(en - s + 1)}});
}
self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET' || url.origin !== location.origin) return;
  if (url.pathname.endsWith('.mp4')) { e.respondWith(video(e.request)); return; }
  e.respondWith(
    fetch(e.request).then(r => { if (r.ok) { const copy = r.clone(); caches.open(CACHE).then(c => c.put(e.request, copy)); } return r; })
      .catch(() => caches.match(e.request, {ignoreSearch: true}))
  );
});
