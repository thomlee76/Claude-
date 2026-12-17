/* 日本語 復習ノート — 오프라인 서비스 워커
   앱 셸: 미리 캐시(cache-first) · 수업 자료: 열어본 것만 캐시(앱 업데이트해도 유지)
   외부 자원(구글 폰트): stale-while-revalidate */
const VERSION = 'jpn-v44';
const SHELL = VERSION + '-shell';
const RUNTIME = VERSION + '-runtime';
const SHEETS = 'jpn-sheets-v2';
const VIDEO = 'jpn-video-v1';     // 사용자가 저장한 영상 — 버전과 무관   // 버전과 무관 — 한 번 받은 자료는 다시 받지 않음

const SHELL_FILES = [
  './',
  './index.html',
  './data.js',
  './app.js',
  './manifest.json',
  './icon-180.png',
  './icon-192.png',
  './icon-512.png',
  './favicon-32.png'
];

self.addEventListener('install', e => {
  e.waitUntil(
    caches.open(SHELL)
      .then(c => c.addAll(SHELL_FILES.map(u => new Request(u, { cache: 'reload' }))))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', e => {
  const keep = [SHELL, RUNTIME, SHEETS, VIDEO];
  e.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => keep.indexOf(k) < 0).map(k => caches.delete(k))))
      .then(() => caches.open(SHEETS).then(c => c.keys().then(ks => Promise.all(ks.filter(r => /\/img\/w\d+\.webp$/.test(r.url)).map(r => c.delete(r))))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('message', e => {
  if (e.data === 'skipWaiting') { self.skipWaiting(); return; }
  if (e.data && e.data.type === 'precache' && Array.isArray(e.data.urls)) e.waitUntil(precache(e.data.urls));
});

// 수업 자료 전체 선다운로드: 없는 파일만 순서대로 받고 진행률을 모든 창에 알림
let precaching = false;
async function precache(urls) {
  if (precaching) return;
  precaching = true;
  const c = await caches.open(SHEETS);
  const total = urls.length;
  let done = 0, failed = false;
  const notify = () => self.clients.matchAll({ includeUncontrolled: true })
    .then(cs => cs.forEach(x => x.postMessage({ type: 'precache', done, total, failed })));
  for (const u of urls) {
    const hit = await c.match(u, { ignoreSearch: true });
    if (!hit) {
      try {
        const r = await fetch(u, { cache: 'no-cache' });
        if (r && r.status === 200) await c.put(u, r); else { failed = true; break; }
      } catch (err) { failed = true; break; }
    }
    done++;
    if (done % 5 === 0) await notify();
  }
  await notify();
  precaching = false;
}

// 영상: 저장해 둔 파일이 있으면 Range 요청에 맞춰 잘라서 응답(오프라인 재생), 없으면 네트워크
async function videoResp(req) {
  let hit = null;
  try { hit = await (await caches.open(VIDEO)).match(req.url, { ignoreSearch: true }); } catch (err) {}
  if (!hit) return fetch(req);
  const blob = await hit.blob(), size = blob.size;
  const h = { 'Content-Type': 'video/mp4', 'Accept-Ranges': 'bytes' };
  const m = /^bytes=(\d*)-(\d*)$/.exec(req.headers.get('range') || '');
  if (!m || (m[1] === '' && m[2] === '')) { h['Content-Length'] = String(size); return new Response(blob, { status: 200, headers: h }); }
  let start, end;
  if (m[1] === '') { start = Math.max(0, size - parseInt(m[2], 10)); end = size - 1; }
  else { start = parseInt(m[1], 10); end = m[2] === '' ? size - 1 : Math.min(parseInt(m[2], 10), size - 1); }
  if (start >= size || start > end) return new Response(null, { status: 416, headers: { 'Content-Range': 'bytes */' + size } });
  h['Content-Range'] = 'bytes ' + start + '-' + end + '/' + size;
  h['Content-Length'] = String(end - start + 1);
  return new Response(blob.slice(start, end + 1, 'video/mp4'), { status: 206, headers: h });
}

function cacheFirst(req, cacheName) {
  return caches.open(cacheName).then(c =>
    c.match(req, { ignoreSearch: true }).then(hit => hit || fetch(req).then(res => {
      if (res && res.status === 200) c.put(req, res.clone());
      return res;
    }))
  );
}

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;

  const url = new URL(req.url);

  // 페이지 이동: 네트워크 우선, 실패 시 캐시된 셸로 오프라인 동작
  if (req.mode === 'navigate') {
    e.respondWith(
      fetch(req)
        .then(res => {
          const copy = res.clone();
          caches.open(SHELL).then(c => c.put('./index.html', copy));
          return res;
        })
        .catch(() => caches.match('./index.html', { ignoreSearch: true })
          .then(r => r || caches.match('./')))
    );
    return;
  }

  if (url.origin === location.origin) {
    // 영상: 캐시하지 않고 네트워크로 바로 (range 요청 지원)
    if (url.pathname.indexOf('/video/') >= 0) { e.respondWith(videoResp(req)); return; }
    // 수업 자료 이미지: 열어본 것만 따로 보관
    if (url.pathname.indexOf('/sheets/') >= 0 || url.pathname.indexOf('/img/m') >= 0) { e.respondWith(cacheFirst(req, SHEETS)); return; }
    // 그 밖의 같은 출처 파일: 앱 셸 캐시
    e.respondWith(cacheFirst(req, SHELL));
    return;
  }

  // 외부 자원(구글 폰트 등): 캐시 반환 후 백그라운드 갱신
  e.respondWith(
    caches.match(req).then(hit => {
      const net = fetch(req).then(res => {
        if (res && (res.status === 200 || res.type === 'opaque')) {
          const copy = res.clone();
          caches.open(RUNTIME).then(c => c.put(req, copy));
        }
        return res;
      }).catch(() => hit);
      return hit || net;
    })
  );
});
