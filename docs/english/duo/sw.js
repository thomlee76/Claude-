/* 동사 × 표현 100 — офлайн-кэш.
   Обслуживает запросы своих страниц (scope /duo/): свои файлы и общие файлы
   из корня (../data.js, ../app.css, ../fonts, ../images, ../icons).
   Код и данные — сначала сеть (3 с), картинки и шрифты — сначала кэш.
   Удаляет только свои старые кэши duo100-*. */
var CACHE = "duo100-v14";
var CORE = ["./", "./index.html", "./app.js", "./duo.css", "./expr-data.js", "./manifest.webmanifest",
  "./fonts/bhs.css", "./fonts/BlackHanSans-subset.woff2", "../data.js", "../fonts.css", "../icons/alt/duo-180.png"];

self.addEventListener("install", function (e) {
  e.waitUntil(caches.open(CACHE).then(function (c) {
    return Promise.all(CORE.map(function (u) { return c.add(new Request(u, { cache: "reload" })).catch(function () {}); }));
  }).then(function () { return self.skipWaiting(); }));
});
self.addEventListener("activate", function (e) {
  e.waitUntil(caches.keys().then(function (ks) {
    return Promise.all(ks.filter(function (k) { return k.indexOf("duo100-") === 0 && k !== CACHE; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});

function networkFirst(req) {
  return caches.open(CACHE).then(function (c) {
    var ctl = typeof AbortController !== "undefined" ? new AbortController() : null;
    var timer = ctl ? setTimeout(function () { ctl.abort(); }, 3000) : null;
    return fetch(req, ctl ? { cache: "no-store", signal: ctl.signal } : { cache: "no-store" }).then(function (res) {
      if (timer) clearTimeout(timer);
      if (res && res.status === 200) c.put(req, res.clone());
      return res;
    }).catch(function () {
      return c.match(req, { ignoreSearch: true }).then(function (hit) { return hit || Response.error(); });
    });
  });
}
function cacheFirst(req) {
  return caches.match(req).then(function (hit) {
    var net = fetch(req).then(function (res) {
      if (res && res.status === 200) { var copy = res.clone(); caches.open(CACHE).then(function (c) { c.put(req, copy); }); }
      return res;
    }).catch(function () { return hit; });
    return hit || net;
  });
}

/* Аудио: Safari на iPhone запрашивает медиа кусками (Range) и ждёт ответ 206.
   Из кэша отдаём нужный кусок с 206; если в кэше нет — пропускаем запрос в сеть как есть. */
function audioFromCache(req) {
  return caches.match(req.url).then(function (hit) {
    if (!hit) return fetch(req);
    var range = req.headers.get("range");
    if (!range) return hit;
    return hit.arrayBuffer().then(function (buf) {
      var m = /bytes=(\d*)-(\d*)/.exec(range) || [], size = buf.byteLength;
      var start = m[1] ? +m[1] : 0, end = m[2] ? Math.min(+m[2], size - 1) : size - 1;
      if (!m[1] && m[2]) { start = Math.max(0, size - +m[2]); end = size - 1; }
      return new Response(buf.slice(start, end + 1), { status: 206, statusText: "Partial Content", headers: {
        "Content-Type": "audio/mpeg", "Content-Range": "bytes " + start + "-" + end + "/" + size,
        "Content-Length": String(end - start + 1), "Accept-Ranges": "bytes" } });
    });
  }).catch(function () { return fetch(req); });
}

self.addEventListener("fetch", function (e) {
  if (e.request.method !== "GET") return;
  var url = new URL(e.request.url);
  if (url.origin !== location.origin) return;
  var root = new URL("../", self.registration.scope).pathname;      // /Claude-/
  var own = new URL("./", self.registration.scope).pathname;        // /Claude-/duo/
  var p = url.pathname;
  if (p.indexOf(own) === 0) {
    var rel = p.slice(own.length);
    if (/^(|index\.html|app\.js|duo\.css|expr-data\.js|audio-ids\.js|audio-ids-ko\.js|manifest\.webmanifest|fonts\/bhs\.css)$/.test(rel)) return e.respondWith(networkFirst(e.request));
    if (/^(fonts|img)\/[^\/]+$/.test(rel)) return e.respondWith(cacheFirst(e.request));
    return;
  }
  if (p.indexOf(root) === 0) {
    var r = p.slice(root.length);
    if (/^(data\.js|app\.css|fonts\.css)$/.test(r)) return e.respondWith(networkFirst(e.request));
    if (/^audio\/.+\.mp3$/.test(r)) return e.respondWith(audioFromCache(e.request));
    if (/^(fonts|images)\/[^\/]+$|^icons\/.+$/.test(r)) return e.respondWith(cacheFirst(e.request));
  }
});
