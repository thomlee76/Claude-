/* ============================================================
   동사 × 표현 100 — два курса параллельно, по уроку каждого в день
   1) 김재우의 기본 동사 100      — данные ../data.js (DAYS, LESSONS, CHAPTERS)
   2) 빨모쌤의 영어회화 기초표현 100 — данные expr-data.js (EXPR_*)
   Каждый урок начинается с цитаты из книги (оглавление: Day, страница,
   выражение). Примеры, диалоги и тесты в приложении — авторские.
   ============================================================ */
(function () {
"use strict";

/* ---------- состояние ---------- */
var KEY = "duo.v1";
var DEFAULTS = {
  lang: "ko", theme: "auto", rate: 0.95, voice: "en-US", reminder: "10:00",
  start: null,                       // дата первого урока в этом приложении
  done: { verb: {}, expr: {} },      // { "1": "2026-11-29" }
  queue: [],                         // карточки повторения
  mapTab: "expr",
  imported: false
};
var S = load();

function load() {
  var o = {};
  try { o = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) {}
  var s = Object.assign({}, DEFAULTS, o);
  s.done = Object.assign({ verb: {}, expr: {} }, o.done || {});
  return s;
}
function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }

/* Прогресс «Базовых глаголов» из старого приложения (тот же сайт) — один раз. */
(function importVerb100() {
  if (S.imported) return;
  try {
    var old = JSON.parse(localStorage.getItem("verb100.v1") || "null");
    if (old && old.done && Object.keys(old.done).length && !Object.keys(S.done.verb).length) {
      S.done.verb = old.done;
      (old.queue || []).forEach(function (c) { c.course = "verb"; c.k = "verb|" + c.k; S.queue.push(c); });
    }
  } catch (e) {}
  S.imported = true;
  if (!S.start) S.start = todayISO();
  save();
})();

/* ---------- строки интерфейса [ru, ko] ---------- */
var UI = {
  appTitle:   ["Глаголы × Выражения", "동사 × 표현 100"],
  appSub:     ["Две книги параллельно · 2 урока в день", "두 권 병행 · 하루 2레슨"],
  cVerb:      ["Базовые глаголы", "기본 동사"],
  cExpr:      ["Базовые выражения", "기초표현"],
  bookVerb:   ["김재우의 기본 동사 100", "김재우의 기본 동사 100"],
  bookExpr:   ["빨모쌤의 영어회화 기초표현 100", "빨모쌤의 영어회화 기초표현 100"],
  todayLbl:   ["Сегодня", "오늘"],
  todayPlan:  ["План на сегодня", "오늘의 학습"],
  doneToday:  ["сделано сегодня", "오늘 완료"],
  courseDone: ["Курс пройден", "과정 완료"],
  start:      ["Начать урок", "레슨 시작"],
  again:      ["Повторить урок", "다시 학습"],
  min12:      ["12 мин", "12분"],
  min10:      ["10 мин", "10분"],
  statVerb:   ["глаголы", "기본 동사"],
  statExpr:   ["выражения", "기초표현"],
  statDue:    ["карточек к повтору", "복습할 카드"],
  reviewNow:  ["Повторить карточки · %1", "카드 복습하기 · %1"],
  chapterN:   ["Глава %1", "챕터 %1"],
  map:        ["Все 100 дней", "100일 전체 보기"],
  cite:       ["Цитата из книги", "책 인용"],
  citeVerb:   ["Ключевая фраза дня в книге. Объяснение и примеры автора — в книге, DAY %1.", "책의 DAY %1 핵심 문장입니다. 저자 설명과 예문은 책에서 함께 보세요."],
  citeExpr:   ["Выражение и перевод — из оглавления книги. Объяснение автора — с. %1–%2; аудио и видео — QR-код на с. 7.", "목차의 표현과 뜻 그대로입니다. 저자 설명은 책 %1–%2쪽, 음원·영상은 7쪽 QR코드로 보세요."],
  ownNote:    ["Примеры, диалог и тест ниже составлены для приложения, не из книги.", "아래 예문·대화·테스트는 앱용으로 새로 쓴 것입니다(책 본문 아님)."],
  meaning:    ["Что значит", "의미와 쓰임"],
  stepEx:     ["Примеры", "예문"],
  stepTest:   ["Тест", "테스트"],
  listenAll:  ["▶ Слушать все", "▶ 모두 듣기"],
  listen:     ["▶ Слушать", "▶ 듣기"],
  hideTr:     ["Скрыть перевод", "번역 숨기기"],
  moreEx:     ["Ещё примеры", "추가 예문"],
  phrasesN:   ["%1 фраз", "%1문장"],
  minApprox:  ["≈ %1 мин", "약 %1분"],
  quizN:      ["%1 задания", "%1문제"],
  hintDlg:    ["Последняя реплика — ваша: скажите вслух, потом нажмите.", "마지막 대사는 여러분 차례입니다. 소리 내어 말한 뒤 누르세요."],
  you:        ["вы", "나"],
  yourLine:   ["Ваша реплика…", "여러분의 대사…"],
  buildIt:    ["Соберите предложение", "문장 배열하기"],
  pickIt:     ["Что звучит естественно", "자연스러운 표현 고르기"],
  clear:      ["Очистить", "지우기"],
  correct:    ["Верно.", "정답입니다."],
  wrong:      ["Мимо.", "아쉽네요."],
  notMatch:   ["Не сходится.", "순서가 맞지 않습니다."],
  rightOrder: ["Правильно: ", "정답: "],
  allRight:   ["Все ответы верные.", "모두 정답입니다."],
  someWrong:  ["Фразы с ошибками попадут в карточки.", "틀린 문장은 복습 카드로 들어갑니다."],
  finish:     ["Завершить урок", "레슨 마치기"],
  dayDone:    ["%1 · Day %2 пройден", "%1 · Day %2 완료"],
  nextOther:  ["Теперь второй урок: %1", "이제 두 번째 레슨: %1"],
  bothDone:   ["Оба урока на сегодня сделаны 👏", "오늘 두 레슨 모두 완료 👏"],
  review:     ["Повторение", "복습"],
  srsCards:   ["Интервальные карточки", "간격 반복 카드"],
  emptyTitle: ["Пусто", "비어 있습니다"],
  emptyBody:  ["Карточки появятся завтра. Интервалы — 1, 3, 7, 21 и 60 дней.", "카드는 내일부터 나옵니다. 간격은 1, 3, 7, 21, 60일입니다."],
  cardOf:     ["Карточка %1 из %2", "카드 %1 / %2"],
  sayAloud:   ["Скажите по-английски вслух, потом откройте.", "영어로 소리 내어 말한 뒤 열어 보세요."],
  show:       ["Показать", "보기"],
  forgot:     ["Не вспомнил", "기억 안 남"],
  knew:       ["Знал", "알았음"],
  reviewDone: ["Повторение окончено: %1 из %2", "복습 완료: %2개 중 %1개"],
  back:       ["Назад", "뒤로"],
  settings:   ["Настройки", "설정"],
  langLabel:  ["Язык объяснений", "설명 언어"],
  theme:      ["Тема", "테마"],
  tAuto:      ["Авто", "자동"], tLight: ["Свет", "밝게"], tDark: ["Ночь", "어둡게"],
  rate:       ["Скорость речи", "말하기 속도"],
  accent:     ["Произношение", "발음"],
  progVerb:   ["Базовые глаголы: пройдено до DAY", "기본 동사: 완료한 DAY"],
  progHint:   ["Если начали в другом приложении — укажите последний пройденный день", "다른 앱에서 하던 진도가 있다면 마지막 완료 DAY를 입력하세요"],
  progSet:    ["Прогресс: DAY 1–%1", "진도 설정: DAY 1–%1"],
  offline:    ["Офлайн", "오프라인"],
  offHint:    ["Скачать оба курса и картинки", "두 과정과 이미지를 기기에 내려받기"],
  download:   ["Скачать", "내려받기"],
  downloading:["%1 из %2", "%2개 중 %1개"],
  offReady:   ["Загружено · %1 МБ", "완료 · %1 MB"],
  offAgain:   ["Обновить", "다시 받기"],
  offFail:    ["Не удалось. Проверьте интернет", "실패했습니다. 인터넷을 확인하세요"],
  offNo:      ["Браузер не умеет сохранять офлайн", "이 브라우저는 오프라인 저장을 지원하지 않습니다"],
  reset:      ["Сбросить прогресс", "진도 초기화"],
  resetQ:     ["Сбросить прогресс обоих курсов и карточки?", "두 과정의 진도와 카드를 모두 초기화할까요?"],
  watching:   ["Видео к урокам", "강의 영상"],
  ytVerb:     ["Базовые глаголы · DAY %1–%2 (плейлист)", "기본 동사 · DAY %1–%2 (플레이리스트)"],
  ytExpr:     ["빨모쌤 · поиск видео по выражению", "빨모쌤 · 오늘 표현 영상 검색"],
  open:       ["Открыть", "열기"],
  noTts:      ["Озвучка недоступна в этом браузере", "이 브라우저에서는 음성 재생이 지원되지 않습니다"],
  footer:     ["Курс по двум книгам: «김재우의 기본 동사 100» (상상스퀘어) и «빨모쌤의 영어회화 기초표현 100» (빨모쌤 신용하). Из книг цитируются только оглавления: Day, страницы, ключевые фразы. Прогресс хранится на этом устройстве.",
               "《김재우의 기본 동사 100》(상상스퀘어)와 《빨모쌤의 영어회화 기초표현 100》(빨모쌤 신용하) 두 권을 병행하는 학습 앱입니다. 책에서는 목차(Day·쪽수·핵심 문장)만 인용합니다. 학습 기록은 이 기기에만 저장됩니다."],
  otherApps:  ["Другие курсы: Базовые глаголы + Фразовые глаголы", "다른 앱: 기본 동사 + 구동사"]
};
function ui(k, a, b) {
  var s = UI[k][S.lang === "ko" ? 1 : 0];
  if (a !== undefined) s = s.replace("%1", a);
  if (b !== undefined) s = s.replace("%2", b);
  return s;
}

/* ---------- даты ---------- */
function pad(n) { return n < 10 ? "0" + n : "" + n; }
function todayISO() { var d = new Date(); return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate()); }
function parseISO(s) { var p = s.split("-"); return new Date(+p[0], +p[1] - 1, +p[2]); }
function addDays(iso, n) { var d = parseISO(iso); d.setDate(d.getDate() + n); return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate()); }
function diffDays(a, b) { return Math.round((parseISO(b) - parseISO(a)) / 86400000); }

/* ---------- утилиты ---------- */
var view = document.getElementById("view");
var bar = document.getElementById("bar");
var stepsNav = document.getElementById("steps");
function h(html) { var d = document.createElement("div"); d.innerHTML = html.trim(); return d.firstChild; }
function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
function toast(msg) {
  var old = document.querySelector(".toast"); if (old) old.remove();
  var el = h('<div class="toast">' + esc(msg) + "</div>");
  document.body.appendChild(el);
  setTimeout(function () { el.remove(); }, 2600);
}
function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var x = a[i]; a[i] = a[j]; a[j] = x; } return a; }
function t(obj) { return !obj ? "" : (S.lang === "ko" ? (obj.ko || obj.ru) : (obj.ru || obj.ko)); }
function tr(item) { return S.lang === "ko" ? item.ko : item.ru; }

/* ---------- озвучка ---------- */
var voices = [];
function loadVoices() { try { voices = speechSynthesis.getVoices() || []; } catch (e) {} }
if (window.speechSynthesis) { loadVoices(); speechSynthesis.onvoiceschanged = loadVoices; }
function pickVoice() { return voices.filter(function (x) { return x.lang === S.voice || x.lang.replace("_", "-") === S.voice; })[0]; }
function clearPlaying() { document.querySelectorAll(".playing").forEach(function (x) { x.classList.remove("playing"); }); }
function speak(text, el) {
  if (!window.speechSynthesis) return toast(ui("noTts"));
  speechSynthesis.cancel(); clearPlaying();
  var u = new SpeechSynthesisUtterance(text);
  u.lang = S.voice; u.rate = S.rate;
  var v = pickVoice(); if (v) u.voice = v;
  if (el) { el.classList.add("playing"); u.onend = u.onerror = function () { el.classList.remove("playing"); }; }
  speechSynthesis.speak(u);
}
function sayList(els) {
  if (!window.speechSynthesis) return toast(ui("noTts"));
  speechSynthesis.cancel();
  var i = 0;
  (function next() {
    clearPlaying();
    if (i >= els.length || !els[i].isConnected) return;
    var el = els[i++]; el.classList.add("playing");
    var u = new SpeechSynthesisUtterance(el.dataset.say);
    u.lang = S.voice; u.rate = S.rate;
    var v = pickVoice(); if (v) u.voice = v;
    u.onend = u.onerror = next;
    speechSynthesis.speak(u);
  })();
}

/* ============================================================
   КУРСЫ
   ============================================================ */
var FORMS = {
  HAVE: "have has had having", GET: "get gets got gotten getting", MAKE: "make makes made making",
  TAKE: "take takes took taken taking", DO: "do does did done doing", LIKE: "like likes liked liking",
  SEE: "see sees saw seen seeing", KNOW: "know knows knew known knowing", WORK: "work works worked working",
  GO: "go goes went gone going", WANT: "want wants wanted wanting", SAY: "say says said saying",
  LET: "let lets letting", GIVE: "give gives gave given giving", KEEP: "keep keeps kept keeping",
  LEAVE: "leave leaves left leaving", BRING: "bring brings brought bringing", HEAD: "head heads headed heading",
  COME: "come comes came coming", PUT: "put puts putting", FEEL: "feel feels felt feeling",
  TURN: "turn turns turned turning", MOVE: "move moves moved moving", RUN: "run runs ran running",
  TRY: "try tries tried trying", STAND: "stand stands stood standing", BREAK: "break breaks broke broken breaking",
  HURT: "hurt hurts hurting", NOTICE: "notice notices noticed noticing", EXPECT: "expect expects expected expecting",
  LOSE: "lose loses lost losing", CATCH: "catch catches caught catching", COST: "cost costs costing",
  OFFER: "offer offers offered offering", REQUIRE: "require requires required requiring", GAIN: "gain gains gained gaining",
  MENTION: "mention mentions mentioned mentioning", HANDLE: "handle handles handled handling", SELL: "sell sells sold selling",
  SUIT: "suit suits suited suiting", MISS: "miss misses missed missing", FINISH: "finish finishes finished finishing",
  BELONG: "belong belongs belonged belonging", AFFORD: "afford affords afforded affording", GRAB: "grab grabs grabbed grabbing",
  FIX: "fix fixes fixed fixing", DESERVE: "deserve deserves deserved deserving", MIND: "mind minds minded minding",
  BOOK: "book books booked booking", SEEM: "seem seems seemed seeming", BOTHER: "bother bothers bothered bothering",
  SPARE: "spare spares spared sparing", RUIN: "ruin ruins ruined ruining", OWE: "owe owes owed owing",
  QUIT: "quit quits quitting", ARRANGE: "arrange arranges arranged arranging", SKIP: "skip skips skipped skipping",
  SPOIL: "spoil spoils spoiled spoilt spoiling"
};
var reCache = {};
function escRe(s) { return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }
function hlWith(text, words, wordBoundary) {
  var key = words.join("|") + (wordBoundary ? "/b" : "");
  var re = reCache[key] || (reCache[key] = new RegExp((wordBoundary ? "\\b(" : "(") + words.map(escRe).join("|") + (wordBoundary ? ")\\b" : ")"), "gi"));
  return esc(text).replace(re, '<b class="v">$1</b>');
}
function senseHTML(s) { return s ? '<span class="sn">' + (s.charCodeAt(0) - 0x2460 + 1) + "</span>" : ""; }

var COURSES = {
  verb: {
    id: "verb", min: "min12",
    days: function () { return window.DAYS || []; },
    base: function (n) { return (window.DAYS || []).filter(function (d) { return d.day === n; })[0]; },
    full: function (n) { return (window.LESSONS || {})[String(n)] || null; },
    chapters: function () { return window.CHAPTERS || {}; },
    hl: function (text, n) { var b = this.base(n); return hlWith(text, (FORMS[b.verb] || b.verb.toLowerCase()).split(" "), true); },
    title: function (b) { return '<span class="v">' + esc(b.verb.toLowerCase()) + "</span>" + senseHTML(b.sense); },
    small: function (b) { return esc(b.verb.toLowerCase()) + (b.sense ? " " + senseHTML(b.sense) : ""); },
    keyLine: function (b) { return { en: b.en, ru: b.ru, ko: b.ko }; },
    label: function (b) { return b.sense ? senseHTML(b.sense) : esc(b.verb.toLowerCase()); },
    group: function (b) { return b.verb.toLowerCase(); }
  },
  expr: {
    id: "expr", min: "min10",
    days: function () { return window.EXPR_DAYS || []; },
    base: function (n) { return (window.EXPR_DAYS || [])[n - 1]; },
    full: function (n) { return (window.EXPR_LESSONS || {})[String(n)] || null; },
    chapters: function () { return window.EXPR_CHAPTERS || {}; },
    hl: function (text, n) { var f = this.full(n); return f && f.key ? hlWith(text, f.key, false) : esc(text); },
    title: function (b) { return esc(b.pattern).replace(/~|\.\.\./g, function (m) { return '<span class="p">' + m + "</span>"; }); },
    small: function (b) { return esc(b.pattern); },
    keyLine: null,
    label: function (b) { return esc(b.pattern); },
    group: null
  }
};
function cname(id) { return id === "verb" ? ui("cVerb") : ui("cExpr"); }
function doneCount(id) { return Object.keys(S.done[id]).length; }
function currentDay(id) { for (var i = 1; i <= 100; i++) if (!S.done[id][i]) return i; return 100; }
function chapterOf(id, n) {
  var ch = COURSES[id].chapters();
  for (var k in ch) if (n >= ch[k].from && n <= ch[k].to) return { n: +k, meta: ch[k] };
  return { n: 1, meta: { ru: "", ko: "" } };
}
function doneTodayFor(id) {
  var t0 = todayISO();
  return Object.keys(S.done[id]).some(function (k) { return S.done[id][k] === t0; });
}
function dueCards() { var t0 = todayISO(); return S.queue.filter(function (c) { return diffDays(c.due, t0) >= 0; }); }

/* Цитата из книги — главное, что просили: в каждом уроке. */
function citeBox(id, n) {
  var c = COURSES[id], b = c.base(n);
  if (id === "verb") {
    return '<div class="cite verb"><div class="cite-h">📖 ' + ui("cite") + " · " + ui("bookVerb") + "</div>" +
      '<div class="cite-src">DAY ' + n + " · " + esc(b.verb) + (b.sense ? " " + b.sense : "") + "</div>" +
      '<div class="cite-say" tabindex="0" data-say="' + esc(b.en) + '"><div><blockquote class="en">“' + COURSES.verb.hl(b.en, n) + "”</blockquote>" +
      '<div class="cite-tr">' + esc(tr(b)) + "</div></div>" + PLAY + "</div>" +
      '<p class="cite-n">' + ui("citeVerb", n) + "</p></div>";
  }
  var nextPage = n < 100 ? COURSES.expr.base(n + 1).page - 1 : b.page + 2;
  var to = Math.min(nextPage, b.page + 2);
  return '<div class="cite expr"><div class="cite-h">📖 ' + ui("cite") + " · " + ui("bookExpr") + "</div>" +
    '<div class="cite-src">Day ' + n + " · p." + b.page + "–" + to + "</div>" +
    '<blockquote><span class="en">' + esc(b.pattern) + '</span> <span class="ko">' + esc(b.ko) + "</span></blockquote>" +
    '<p class="cite-n">' + ui("citeExpr", b.page, to) + "</p></div>";
}

/* ---------- видео ---------- */
var YT = { list: "PLWGv_i60H2Exc_BaZS_4D39KSjnXLzw1i",
  ranges: [[1, 20, "DqrkMre_rVA"], [21, 40, "x6gXJ3z8I_U"], [41, 60, "IqO1VfZTAlM"], [61, 80, "y2168ClNKho"], [81, 100, "JdQ9_UGwo5s"]] };
function ytVerb(n) { var r = YT.ranges.filter(function (x) { return n >= x[0] && n <= x[1]; })[0] || YT.ranges[0]; return { from: r[0], to: r[1], url: "https://www.youtube.com/watch?v=" + r[2] + "&list=" + YT.list }; }
function ytExpr(n) { var b = COURSES.expr.base(n); return "https://www.youtube.com/results?search_query=" + encodeURIComponent("빨모쌤 " + b.pattern.replace(/~|\.\.\./g, " ")); }

/* ============================================================
   ШАПКА / ЭКРАН
   ============================================================ */
var ICON_GEAR = '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M19.1 4.9 17 7M7 17l-2.1 2.1"/></svg>';
var PLAY = '<span class="spk"><svg viewBox="0 0 10 10"><path d="M1 0l8 5-8 5z"/></svg></span>';
function setBar(html, steps) { bar.innerHTML = html; stepsNav.innerHTML = steps || ""; stepsNav.hidden = !steps; }
function render(html) { view.innerHTML = html; window.scrollTo(0, 0); }
function backBtn() { return '<button class="icon-btn" data-home="1" aria-label="' + ui("back") + '">←</button>'; }
function langToggle() {
  return '<div class="seg"><button data-lang="ru" class="' + (S.lang === "ru" ? "on" : "") + '">RU</button>' +
    '<button data-lang="ko" class="' + (S.lang === "ko" ? "on" : "") + '">한</button></div>';
}

/* ============================================================
   ГЛАВНАЯ
   ============================================================ */
function todayCard(id, num) {
  var c = COURSES[id], n = currentDay(id), b = c.base(n), fin = doneCount(id) >= 100;
  var ch = chapterOf(id, n), dt = doneTodayFor(id);
  var html = '<div class="today ' + id + (dt ? " did" : "") + '">' +
    '<div class="row-top"><span class="ctag ' + id + '">' + num + " · " + cname(id) + "</span>" +
      (dt ? '<span class="okmark">✓ ' + ui("doneToday") + "</span>" : "") + "</div>" +
    '<div class="eyebrow">' + (fin ? ui("courseDone") : "DAY " + pad(n)) + " · " + ui("chapterN", ch.n) + "</div>" +
    '<div class="pv ' + id + '">' + c.title(b) + "</div>";
  if (id === "verb") html += '<div class="en">' + c.hl(b.en, n) + '</div><div class="ru">' + esc(tr(b)) + "</div>";
  else html += '<div class="ru big">' + esc(b.ko) + "</div>" + (S.lang === "ru" && c.full(n) ? '<div class="ru">' + esc(c.full(n).meaning.ru.split(". ")[0]) + "</div>" : "");
  html += '<div class="mini-cite">📖 ' + (id === "verb" ? ui("bookVerb") + " · DAY " + n : ui("bookExpr") + " · Day " + n + " · p." + b.page) + "</div>" +
    '<button class="btn ' + id + '" data-lesson="' + id + ":" + n + '">' + (fin ? ui("again") : ui("start")) + " · " + ui(c.min) + "</button></div>";
  return html;
}

function home() {
  lessonState = null; reviewState = null; stopTimer();
  try { speechSynthesis.cancel(); } catch (e) {}
  document.body.classList.remove("hide-tr");
  setBar("<h1>" + ui("appTitle") + "<small>" + ui("appSub") + "</small></h1>" +
    '<button class="icon-btn" data-scroll="settings" aria-label="' + ui("settings") + '">' + ICON_GEAR + "</button>");
  var due = dueCards().length;
  var html = '<div class="eyebrow plan">' + ui("todayPlan") + "</div>" +
    '<div class="pair">' + todayCard("verb", "①") + todayCard("expr", "②") + "</div>" +
    (doneTodayFor("verb") && doneTodayFor("expr") ? '<div class="note center">' + ui("bothDone") + "</div>" : "") +
    '<div class="stats">' +
      '<div class="stat"><b>' + doneCount("verb") + "<small>/100</small></b><span>" + ui("statVerb") + "</span></div>" +
      '<div class="stat"><b>' + doneCount("expr") + "<small>/100</small></b><span>" + ui("statExpr") + "</span></div>" +
      '<button class="stat" data-go="review"><b>' + due + "</b><span>" + ui("statDue") + "</span></button>" +
    "</div>" +
    (due ? '<button class="btn ghost duebar" data-go="review">' + ui("reviewNow", due) + "</button>" : "");

  /* карта: вкладки по курсам */
  html += '<div class="sec-h"><h2>' + ui("map") + "</h2></div>" +
    '<div class="tabs"><button data-tab="verb" class="' + (S.mapTab === "verb" ? "on" : "") + '">① ' + ui("cVerb") + "</button>" +
    '<button data-tab="expr" class="' + (S.mapTab === "expr" ? "on" : "") + '">② ' + ui("cExpr") + "</button></div>" +
    '<div class="map">' + mapHTML(S.mapTab) + "</div>";

  html += '<div class="foot">' + ytBox() + settingsBox() +
    '<p class="fine">' + ui("footer") + '</p><p class="fine"><a href="../" style="text-decoration:underline">' + ui("otherApps") + "</a></p></div>";
  render(html);
  wireSettings();
}

function mapHTML(id) {
  var c = COURSES[id], chs = c.chapters(), days = c.days(), cur = currentDay(id), html = "", i = 0;
  Object.keys(chs).forEach(function (k) {
    var ch = chs[k];
    html += '<div class="chap"><div class="eyebrow">' + ui("chapterN", k) + " · DAY " + ch.from + "–" + ch.to + "</div><p>" + esc(t(ch)) + "</p></div>";
    if (id === "verb") {
      while (i < days.length && days[i].day <= ch.to) {
        var verb = days[i].verb, group = [];
        while (i < days.length && days[i].verb === verb && days[i].day <= ch.to) group.push(days[i++]);
        html += '<div class="group"><h3>' + esc(verb.toLowerCase()) + "<span>DAY " + group[0].day + (group.length > 1 ? "–" + group[group.length - 1].day : "") + "</span></h3>" +
          '<div class="chips">' + group.map(function (d) { return chip(id, d.day, c.label(d)); }).join("") + "</div></div>";
      }
    } else {
      var items = days.filter(function (d) { return d.day >= ch.from && d.day <= ch.to; });
      html += '<div class="chips col">' + items.map(function (d) {
        return chip(id, d.day, '<span class="pt">' + esc(d.pattern) + '</span><span class="gl">' + esc(d.ko) + "</span>");
      }).join("") + "</div>";
    }
  });
  return html;
}
function chip(id, n, label) {
  var cls = S.done[id][n] ? " done" : (n === currentDay(id) ? " next" : "");
  return '<button class="chip' + cls + '" data-lesson="' + id + ":" + n + '"><i>' + pad(n) + "</i>" + label + "</button>";
}

function ytBox() {
  var v = ytVerb(currentDay("verb"));
  return '<div class="box"><h3>' + ui("watching") + "</h3>" +
    '<a class="yt" target="_blank" rel="noopener" href="' + v.url + '"><div class="grow">' + ui("ytVerb", v.from, v.to) + "</div><span class=\"pill\">" + ui("open") + "</span></a>" +
    '<a class="yt" style="margin-top:10px" target="_blank" rel="noopener" href="' + ytExpr(currentDay("expr")) + '"><div class="grow">' + ui("ytExpr") + "</div><span class=\"pill\">" + ui("open") + "</span></a></div>";
}

function settingsBox() {
  function row(label, hint, ctrl) {
    return '<div class="srow"><div><label>' + label + "</label>" + (hint ? '<div class="hint">' + hint + "</div>" : "") + "</div>" + ctrl + "</div>";
  }
  function seg(attr, items, cur) {
    return '<div class="seg">' + items.map(function (x) {
      return '<button ' + attr + '="' + x[0] + '" class="' + (String(cur) === String(x[0]) ? "on" : "") + '">' + x[1] + "</button>";
    }).join("") + "</div>";
  }
  return '<div class="box settings" id="settings"><h3 style="margin:0">' + ui("settings") + "</h3>" +
    row(ui("langLabel"), "", langToggle()) +
    row(ui("theme"), "", seg("data-set-theme", [["auto", ui("tAuto")], ["light", ui("tLight")], ["dark", ui("tDark")]], S.theme)) +
    row(ui("rate"), "", seg("data-rate", [[0.75, "0.75×"], [0.95, "0.95×"], [1.1, "1.1×"]], S.rate)) +
    row(ui("accent"), "", seg("data-voice", [["en-US", "US"], ["en-GB", "UK"]], S.voice)) +
    row(ui("progVerb"), ui("progHint"), '<input type="number" id="progVerb" min="0" max="100" inputmode="numeric" value="' + doneCount("verb") + '" style="width:76px">') +
    row(ui("offline"), '<span id="offHint">' + ui("offHint") + "</span>", '<button class="pill" id="offBtn">' + ui("download") + "</button>") +
    '<button class="danger" id="reset">' + ui("reset") + "</button></div>";
}

function wireSettings() {
  var pv = document.getElementById("progVerb");
  pv.onchange = function () {
    var n = Math.max(0, Math.min(100, parseInt(this.value, 10) || 0)), d = {}, t0 = addDays(todayISO(), -1);
    for (var i = 1; i <= n; i++) d[i] = S.done.verb[i] || t0;
    S.done.verb = d; save(); toast(ui("progSet", n)); home();
  };
  document.getElementById("reset").onclick = function () {
    if (!confirm(ui("resetQ"))) return;
    S.done = { verb: {}, expr: {} }; S.queue = []; save(); home();
  };
  var offBtn = document.getElementById("offBtn"), offHint = document.getElementById("offHint");
  function show() {
    offlineStatus().then(function (st) {
      if (!st) { offBtn.hidden = true; offHint.textContent = ui("offNo"); return; }
      var ready = st.have >= st.total;
      offHint.textContent = ready ? ui("offReady", Math.round(st.bytes / 1048576)) : ui("offHint");
      offBtn.textContent = ready ? ui("offAgain") : ui("download");
    });
  }
  show();
  offBtn.onclick = function () {
    offBtn.disabled = true;
    downloadOffline(function (d, total) { offHint.textContent = ui("downloading", d, total); })
      .then(function () { offBtn.disabled = false; show(); })
      .catch(function () { offBtn.disabled = false; offHint.textContent = ui("offFail"); });
  };
}

/* ============================================================
   УРОК (общий для обоих курсов)
   ============================================================ */
var lessonState = null, timerId = null, tStart = 0;
function startTimer() { stopTimer(); tStart = Date.now(); timerId = setInterval(tick, 1000); }
function stopTimer() { if (timerId) clearInterval(timerId); timerId = null; tStart = 0; }
function tick() {
  var el = document.getElementById("timer"); if (!el || !tStart || !lessonState) return;
  var s = Math.floor((Date.now() - tStart) / 1000), lim = lessonState.id === "verb" ? 12 : 10;
  el.textContent = Math.floor(s / 60) + ":" + pad(s % 60) + " / " + lim + ":00";
  el.classList.toggle("over", s >= lim * 60);
}

function startLesson(id, n) {
  reviewState = null;
  var f = COURSES[id].full(n);
  lessonState = { id: id, day: n, wrong: 0, answered: {}, picked: {}, choice: {}, pools: {}, revealed: false };
  if (f) f.quiz.forEach(function (q, i) {
    if (q.type === "build") { lessonState.picked[i] = []; lessonState.pools[i] = shuffle(q.answer.split(/\s+/).filter(Boolean).concat(q.extra || [])); }
  });
  document.body.classList.remove("hide-tr");
  renderLesson(); startTimer();
}

function lineHTML(item, lead, cls) {
  var c = COURSES[lessonState.id];
  return '<div class="line ' + (cls || "") + '" tabindex="0" data-say="' + esc(item.en) + '">' + lead +
    '<div><div class="en">' + c.hl(item.en, lessonState.day) + '</div><div class="tr">' + esc(tr(item)) + "</div></div>" + PLAY + "</div>";
}

function renderLesson() {
  var id = lessonState.id, n = lessonState.day, c = COURSES[id], b = c.base(n), f = c.full(n), ch = chapterOf(id, n);
  var lim = id === "verb" ? 12 : 10;
  setBar(backBtn() + "<h1>" + (id === "verb" ? "DAY " : "Day ") + pad(n) + "<small>" + c.small(b) + "</small></h1>" +
    '<span class="timer" id="timer">0:00 / ' + lim + ":00</span>" + langToggle(),
    f ? '<a href="#s1" class="on">1 · ' + ui("stepEx") + '</a><a href="#s2">2 · Small talk</a><a href="#s3">3 · ' + ui("stepTest") + "</a>" : "");
  tick();

  var html = '<div class="hero"><div class="row-top"><span class="ctag ' + id + '">' + cname(id) + "</span></div>" +
    '<div class="eyebrow">' + ui("chapterN", ch.n) + " · " + esc(t(ch.meta)) + "</div>" +
    '<div class="pv ' + id + '">' + c.title(b) + "</div>" + (id === "expr" ? '<div class="ru big">' + esc(b.ko) + "</div>" : "") + "</div>" +
    citeBox(id, n);

  if (id === "verb") {
    var yv = ytVerb(n);
    html += (b.image ? '<div class="scene"><img src="' + esc((window.IMG_BASE || "../images/") + b.image) + '" alt=""><div class="kws"><span class="kw">' + c.small(b) + "</span>" +
        '<a class="kw" target="_blank" rel="noopener" href="' + yv.url + '">🎬 DAY ' + yv.from + "–" + yv.to + "</a></div></div>" : "");
  } else {
    html += '<div class="tools" style="margin-top:12px"><a class="pill" target="_blank" rel="noopener" href="' + ytExpr(n) + '">🎬 YouTube · 빨모쌤</a></div>';
  }
  if (!f) {
    html += '<div style="margin-top:20px"><button class="btn" data-finish="1">' + ui("finish") + "</button></div>";
    render(html); return;
  }
  html += '<div class="note"><div class="eyebrow">' + ui("meaning") + "</div><p>" + esc(t(f.meaning)) + "</p></div>" +
    '<p class="fine own">' + ui("ownNote") + "</p>";

  var more = f.more || [];
  html += '<section id="s1"><div class="sec-h"><h2>Model Examples</h2><span>' + ui("phrasesN", f.examples.length + more.length) + "</span></div>" +
    '<div class="tools"><button class="pill" data-playall="ex">' + ui("listenAll") + "</button>" +
    '<button class="pill" data-hidetr="1" aria-pressed="' + document.body.classList.contains("hide-tr") + '">' + ui("hideTr") + "</button></div>" +
    '<div class="dlg" id="ex">' + f.examples.map(function (e, i) { return lineHTML(e, '<div class="num">' + (i + 1) + "</div>", "nw"); }).join("") + "</div>";
  if (more.length) html += '<div class="talk"><div class="talk-h"><span class="tag t3">' + ui("moreEx") + '</span><button class="play" data-playall="more">' + ui("listen") + "</button></div>" +
    '<div class="dlg" id="more">' + more.map(function (e, i) { return lineHTML(e, '<div class="num">' + (f.examples.length + i + 1) + "</div>", "nw"); }).join("") + "</div></div>";
  html += "</section>";

  html += '<section id="s2"><div class="sec-h"><h2>Small Talk</h2><span>' + ui("minApprox", 2) + "</span></div>" +
    '<div class="tools"><button class="pill" data-playall="dlg">' + ui("listenAll") + "</button></div>" +
    '<p class="fine" style="margin:-2px 0 10px">' + ui("hintDlg") + "</p>" +
    '<div class="dlg" id="dlg">' + f.dialogue.map(function (l) {
      if (l.you && !lessonState.revealed) {
        return '<div class="line you" tabindex="0" data-reveal="1"><div class="who">' + esc(l.s) + " · " + ui("you") + "</div>" +
          '<div><div class="en">' + ui("yourLine") + '</div><div class="tr">' + esc(tr(l)) + "</div></div>" + PLAY + "</div>";
      }
      return lineHTML(l, '<div class="who">' + esc(l.s) + (l.you ? " · " + ui("you") : "") + "</div>");
    }).join("") + "</div>" +
    '<div class="note"><div class="eyebrow">Further Studies</div><ol>' + f.notes.map(function (x) { return "<li>" + esc(t(x)) + "</li>"; }).join("") + "</ol></div></section>";

  html += '<section id="s3"><div class="sec-h"><h2>' + ui("stepTest") + "</h2><span>" + ui("quizN", f.quiz.length) + "</span></div>" +
    f.quiz.map(function (q, i) {
      if (q.type === "build") {
        return '<div class="q" id="q' + i + '"><div class="eyebrow">' + ui("buildIt") + '</div><div class="prompt">' + esc(S.lang === "ko" ? (q.ko || q.ru) : q.ru) + "</div>" +
          '<div class="slot" id="slot' + i + '"></div><div class="tokens">' + lessonState.pools[i].map(function (w, k) {
            return '<button class="tok" data-tok="' + i + ":" + k + '">' + esc(w) + "</button>";
          }).join("") + '</div><div class="qbtns"><button class="pill" data-clear="' + i + '">' + ui("clear") + '</button></div><div class="expl" id="v' + i + '"></div></div>';
      }
      return '<div class="q" id="q' + i + '"><div class="eyebrow">' + ui("pickIt") + '</div><div class="prompt">' + esc(S.lang === "ko" ? (q.q_ko || q.q_ru) : q.q_ru) + "</div>" +
        '<div class="opts">' + q.options.map(function (o, j) { return '<button class="opt" data-opt="' + i + ":" + j + '">' + esc(o.en) + "</button>"; }).join("") + "</div>" +
        '<div class="expl" id="v' + i + '"></div></div>';
    }).join("") +
    '<div id="result"></div><div style="margin-top:16px"><button class="btn ' + id + '" data-finish="1">' + ui("finish") + "</button></div></section>";

  render(html);
  f.quiz.forEach(function (q, i) { drawQ(i); });
  drawResult();
}

function lessonFull() { return COURSES[lessonState.id].full(lessonState.day); }
function drawQ(i) {
  var q = lessonFull().quiz[i], v = document.getElementById("v" + i);
  if (q.type === "build") {
    var pool = lessonState.pools[i], picked = lessonState.picked[i], target = q.answer.split(/\s+/).filter(Boolean);
    var slot = document.getElementById("slot" + i);
    slot.innerHTML = picked.map(function (k, p) { return '<button class="tok" data-un="' + i + ":" + p + '">' + esc(pool[k]) + "</button>"; }).join("");
    document.querySelectorAll("#q" + i + " [data-tok]").forEach(function (el) { el.classList.toggle("used", picked.indexOf(+el.dataset.tok.split(":")[1]) >= 0); });
    var full = picked.length === target.length;
    var ok = full && picked.map(function (k) { return pool[k]; }).join(" ") === target.join(" ");
    slot.className = "slot" + (full ? (ok ? " ok" : " bad") : "");
    document.querySelector("#q" + i + " .qbtns").hidden = ok;
    v.innerHTML = !full ? "" : ok ? "<b>" + ui("correct") + "</b> " + esc(q.answer) : "<b>" + ui("notMatch") + "</b> " + ui("rightOrder") + esc(q.answer);
  } else {
    var c = lessonState.choice[i]; if (c === undefined) return;
    document.querySelectorAll("#q" + i + " .opt").forEach(function (el, j) {
      el.disabled = true; el.classList.toggle("ok", q.options[j].ok); el.classList.toggle("no", j === c && !q.options[j].ok);
    });
    v.innerHTML = "<b>" + (q.options[c].ok ? ui("correct") : ui("wrong")) + "</b> " + esc(t(q.why));
  }
}
function answerBuild(i) {
  var q = lessonFull().quiz[i], pool = lessonState.pools[i], picked = lessonState.picked[i], target = q.answer.split(/\s+/).filter(Boolean);
  if (picked.length !== target.length) return;
  var ok = picked.map(function (k) { return pool[k]; }).join(" ") === target.join(" ");
  if (lessonState.answered[i] === undefined) { lessonState.answered[i] = ok; if (!ok) lessonState.wrong++; pushCard(lessonState.id, lessonState.day, q.answer, !ok); }
  if (ok) speak(q.answer);
  drawResult();
}
function drawResult() {
  var f = lessonFull(), box = document.getElementById("result"); if (!box) return;
  var keys = Object.keys(lessonState.answered);
  if (keys.length < f.quiz.length) { box.innerHTML = ""; return; }
  var ok = keys.filter(function (k) { return lessonState.answered[k]; }).length;
  box.innerHTML = '<div class="result"><div class="score">' + ok + "/" + f.quiz.length + "</div><p>" + (ok === f.quiz.length ? ui("allRight") : ui("someWrong")) + "</p></div>";
}
function finishLesson() {
  var id = lessonState.id, n = lessonState.day, f = COURSES[id].full(n);
  if (!S.done[id][n]) S.done[id][n] = todayISO();
  if (f) f.examples.slice(0, 3).forEach(function (e) { pushCard(id, n, e.en); });
  save();
  var other = id === "verb" ? "expr" : "verb";
  toast(doneTodayFor(other) ? ui("bothDone") : ui("dayDone", cname(id), n) + " · " + ui("nextOther", cname(other)));
  home();
}

/* ---------- интервальное повторение ---------- */
var INTERVALS = [1, 3, 7, 21, 60];
function pushCard(id, day, en, hard) {
  var k = id + "|" + day + "|" + en, ex = S.queue.filter(function (c) { return c.k === k; })[0];
  var c = COURSES[id], b = c.base(day), f = c.full(day);
  var src = f ? f.examples.concat(f.dialogue, f.more || []).filter(function (x) { return x.en === en; })[0] : null;
  if (!src) src = { en: en, ru: b.ru || b.ko, ko: b.ko };
  if (ex) { if (hard) { ex.level = 0; ex.due = addDays(todayISO(), 1); save(); } return; }
  S.queue.push({ k: k, course: id, day: day, en: en, ru: src.ru, ko: src.ko, level: 0, due: addDays(todayISO(), 1) });
  save();
}

var reviewState = null;
function viewReview() {
  lessonState = null; stopTimer();
  var due = dueCards();
  if (!due.length) {
    reviewState = null;
    setBar(backBtn() + "<h1>" + ui("review") + "<small>" + ui("srsCards") + "</small></h1>" + langToggle());
    render('<div class="empty"><b>' + ui("emptyTitle") + "</b><p>" + ui("emptyBody") + "</p></div>");
    return;
  }
  reviewState = { cards: shuffle(due), i: 0, revealed: false, right: 0 };
  renderCard();
}
function renderCard() {
  var r = reviewState, cd = r.cards[r.i], id = cd.course || "verb";
  setBar(backBtn() + "<h1>" + ui("review") + "<small>" + ui("cardOf", r.i + 1, r.cards.length) + "</small></h1>" + langToggle());
  var body = '<div class="card"><span class="ctag ' + id + '">' + cname(id) + " · Day " + pad(cd.day) + "</span>";
  if (!r.revealed) {
    body += '<div class="ask">' + esc(S.lang === "ko" ? cd.ko : cd.ru) + "</div></div>" +
      '<p class="fine" style="text-align:center;margin:12px 0">' + ui("sayAloud") + '</p><button class="btn" data-reveal-card="1">' + ui("show") + "</button>";
  } else {
    body += '<div class="en" style="font-size:20px">' + COURSES[id].hl(cd.en, cd.day) + '</div><div class="tr">' + esc(S.lang === "ko" ? cd.ko : cd.ru) + "</div>" +
      '<button class="pill" data-say="' + esc(cd.en) + '">' + ui("listen") + "</button></div>" +
      '<div class="btnrow"><button class="btn ghost" data-grade="0">' + ui("forgot") + '</button><button class="btn" data-grade="1">' + ui("knew") + "</button></div>";
  }
  render(body);
}
function grade(ok) {
  var r = reviewState, cd = r.cards[r.i];
  var real = S.queue.filter(function (x) { return x.k === cd.k; })[0] || cd;
  if (ok) { real.level = Math.min(real.level + 1, INTERVALS.length - 1); r.right++; } else real.level = 0;
  real.due = addDays(todayISO(), INTERVALS[real.level]);
  save(); r.i++; r.revealed = false;
  if (r.i >= r.cards.length) { toast(ui("reviewDone", r.right, r.cards.length)); home(); } else renderCard();
}

/* ---------- офлайн ---------- */
var CACHE = "duo100-v1";
function offlineUrls() {
  var list = ["./", "index.html", "app.js", "duo.css", "expr-data.js", "manifest.webmanifest",
    "../data.js", "../app.css", "../fonts.css", "../icons/alt/duo-180.png", "../icons/alt/duo-192.png", "../icons/alt/duo-512.png"];
  (window.FONT_FILES || []).forEach(function (f) { list.push("../" + f); });
  (window.DAYS || []).forEach(function (d) { if (d.image) list.push("../images/" + d.image); });
  return list;
}
function offlineStatus() {
  if (!window.caches) return Promise.resolve(null);
  var urls = offlineUrls();
  return caches.open(CACHE).then(function (c) {
    return Promise.all(urls.map(function (u) { return c.match(u).then(function (r) { return r ? (r.headers.get("content-length") | 0) || 1 : 0; }); }));
  }).then(function (sz) {
    return { have: sz.filter(Boolean).length, total: urls.length, bytes: sz.reduce(function (a, b) { return a + b; }, 0) };
  });
}
function downloadOffline(onProgress) {
  var urls = offlineUrls(), done = 0;
  return caches.open(CACHE).then(function (c) {
    var queue = urls.slice();
    function worker() {
      var u = queue.shift(); if (!u) return Promise.resolve();
      return fetch(u, { cache: "reload" }).then(function (r) { return r.ok ? c.put(u, r) : null; }).catch(function () {})
        .then(function () { onProgress(++done, urls.length); return worker(); });
    }
    var lanes = []; for (var i = 0; i < 6; i++) lanes.push(worker());
    return Promise.all(lanes);
  });
}

/* ============================================================
   СОБЫТИЯ
   ============================================================ */
function rerender() {
  var y = window.scrollY;
  if (lessonState) renderLesson(); else if (reviewState) renderCard(); else home();
  window.scrollTo(0, y);
}
function applyTheme() {
  if (S.theme === "auto") document.documentElement.removeAttribute("data-theme");
  else document.documentElement.setAttribute("data-theme", S.theme);
}

document.addEventListener("click", function (e) {
  var el, p;
  if ((el = e.target.closest(".steps a"))) {
    e.preventDefault();
    var sec = document.querySelector(el.getAttribute("href"));
    if (sec) window.scrollTo({ top: sec.getBoundingClientRect().top + window.scrollY - 118, behavior: "smooth" });
    return;
  }
  if (e.target.closest("[data-home]")) { home(); return; }
  if ((el = e.target.closest("[data-go]"))) { if (el.dataset.go === "review") viewReview(); else home(); return; }
  if ((el = e.target.closest("[data-scroll]"))) { var tg = document.getElementById(el.dataset.scroll); if (tg) tg.scrollIntoView({ behavior: "smooth" }); return; }
  if ((el = e.target.closest("[data-tab]"))) { S.mapTab = el.dataset.tab; save(); rerender(); return; }
  if ((el = e.target.closest("[data-lesson]"))) { p = el.dataset.lesson.split(":"); startLesson(p[0], +p[1]); return; }
  if ((el = e.target.closest("[data-lang]"))) { S.lang = el.dataset.lang; save(); rerender(); return; }
  if ((el = e.target.closest("[data-set-theme]"))) { S.theme = el.dataset.setTheme; save(); applyTheme(); rerender(); return; }
  if ((el = e.target.closest("[data-rate]"))) { S.rate = parseFloat(el.dataset.rate); save(); rerender(); return; }
  if ((el = e.target.closest("[data-voice]"))) { S.voice = el.dataset.voice; save(); rerender(); return; }

  if ((el = e.target.closest("[data-playall]"))) { sayList(Array.prototype.slice.call(document.querySelectorAll("#" + el.dataset.playall + " [data-say]"))); return; }
  if ((el = e.target.closest("[data-hidetr]"))) {
    var on = document.body.classList.toggle("hide-tr"); el.setAttribute("aria-pressed", on);
    document.querySelectorAll(".tr.show").forEach(function (x) { x.classList.remove("show"); }); return;
  }
  if ((el = e.target.closest("[data-reveal]"))) {
    lessonState.revealed = true;
    var line = lessonFull().dialogue.filter(function (l) { return l.you; })[0];
    var fresh = h(lineHTML(line, '<div class="who">' + esc(line.s) + " · " + ui("you") + "</div>"));
    el.replaceWith(fresh); speak(line.en, fresh); return;
  }
  if ((el = e.target.closest(".tr")) && document.body.classList.contains("hide-tr")) { el.classList.toggle("show"); return; }
  if ((el = e.target.closest("[data-tok]"))) {
    p = el.dataset.tok.split(":"); var qi = +p[0], picked = lessonState.picked[qi];
    if (el.classList.contains("used") || lessonState.answered[qi] === true) return;
    if (picked.length >= lessonFull().quiz[qi].answer.split(/\s+/).filter(Boolean).length) return;
    picked.push(+p[1]); drawQ(qi); answerBuild(qi); return;
  }
  if ((el = e.target.closest("[data-un]"))) {
    p = el.dataset.un.split(":"); if (lessonState.answered[+p[0]] === true) return;
    lessonState.picked[+p[0]].splice(+p[1], 1); drawQ(+p[0]); return;
  }
  if ((el = e.target.closest("[data-clear]"))) {
    var ci = +el.dataset.clear; if (lessonState.answered[ci] === true) return;
    lessonState.picked[ci] = []; drawQ(ci); return;
  }
  if ((el = e.target.closest("[data-opt]"))) {
    p = el.dataset.opt.split(":"); var oi = +p[0], j = +p[1];
    if (lessonState.choice[oi] !== undefined) return;
    var q = lessonFull().quiz[oi];
    lessonState.choice[oi] = j; lessonState.answered[oi] = !!q.options[j].ok;
    if (!q.options[j].ok) lessonState.wrong++;
    var right = q.options.filter(function (x) { return x.ok; })[0];
    if (right) pushCard(lessonState.id, lessonState.day, right.en, !q.options[j].ok);
    drawQ(oi); drawResult(); return;
  }
  if (e.target.closest("[data-finish]")) { finishLesson(); return; }
  if (e.target.closest("[data-reveal-card]")) { reviewState.revealed = true; renderCard(); return; }
  if ((el = e.target.closest("[data-grade]"))) { grade(el.dataset.grade === "1"); return; }
  if ((el = e.target.closest("[data-say]"))) { speak(el.dataset.say, el); return; }
});
document.addEventListener("keydown", function (e) {
  if ((e.key === "Enter" || e.key === " ") && e.target.matches && e.target.matches(".line,.keyline")) { e.preventDefault(); e.target.click(); }
});
var spyT;
window.addEventListener("scroll", function () {
  clearTimeout(spyT);
  spyT = setTimeout(function () {
    if (stepsNav.hidden) return;
    var on = 0;
    ["s1", "s2", "s3"].forEach(function (id, i) { var s = document.getElementById(id); if (s && s.getBoundingClientRect().top < 160) on = i; });
    stepsNav.querySelectorAll("a").forEach(function (a, i) { a.classList.toggle("on", i === on); });
  }, 80);
}, { passive: true });

applyTheme();
home();
if ("serviceWorker" in navigator) window.addEventListener("load", function () { navigator.serviceWorker.register("sw.js").catch(function () {}); });
})();
