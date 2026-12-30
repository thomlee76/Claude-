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
  lang: "ko", theme: "auto", rate: 0.95, voice: "en-US", voiceEn: "", voiceNat: {}, reminder: "10:00",
  start: null,                       // дата первого урока в этом приложении
  done: { verb: {}, expr: {} },      // { "1": "2026-11-29" }
  queue: [],                         // карточки повторения
  mapTab: "expr",
  tab: "today",
  imported: false
};
var S = load();

function load() {
  var o = {};
  try { o = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) {}
  var s = Object.assign({}, DEFAULTS, o);
  s.done = Object.assign({ verb: {}, expr: {} }, o.done || {});
  if (s.recV !== 2) { s.recV = 2; s.rec = true; }   // один раз включаем AI-запись всем (раньше выбор был отдельным переключателем)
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
  otherApps:  ["Другие курсы: Базовые глаголы + Фразовые глаголы", "다른 앱: 기본 동사 + 구동사"],
  titleA1:    ["Сегодня тоже", "오늘도"],
  titleA2a:   ["два урока,", "두 판"],
  titleA2b:   ["поехали!", "가자!"],
  titleDone:  ["Оба урока<br>сделаны! 👏", "오늘 두 판<br>끝! 👏"],
  streakN:    ["%1 дн. подряд!", "%1일 연속!"],
  letsGo:     ["Начнём!", "시작해요!"],
  tabToday:   ["Сегодня", "오늘"],
  tabMap:     ["100 дней", "100일"],
  tabReview:  ["Повтор", "복습"],
  tabSettings:["Настройки", "설정"],
  reviewToday:["🃏 Карточки на сегодня", "🃏 오늘 복습 카드"],
  cardsN:     ["%1", "%1장"],
  nextStep:   ["Дальше →", "다음 단계 →"],
  st_intro:   ["Выражение и цитата из книги", "표현 · 책 인용"],
  st_ex:      ["Model Examples", "Model Examples"],
  exWork:     ["💼 По работе", "💼 업무"],
  recAi:      ["AI-запись", "AI 녹음"],
  recIos:     ["Голос iPhone", "아이폰 음성"],
  vEn:        ["Голос: английский", "영어 음성"],
  vNat:       ["Голос: пояснения", "설명 음성"],
  vAuto:      ["Авто (лучший)", "자동 (최상)"],
  vTest:      ["▶ Проба", "▶ 듣기"],
  vHint:      ["Лучше всего звучат голоса с пометкой Premium/Enhanced. Скачать: Настройки iPhone → Универсальный доступ → Устный контент → Голоса → English → Ava или Zoe (Premium); для пояснений — Русский → Milena (улучшенный) / 한국어 → Yuna (고품질). Потом перезапустите приложение.",
               "Premium/고품질 표시가 있는 음성이 가장 자연스럽습니다. 다운로드: iPhone 설정 → 손쉬운 사용 → 읽기 및 말하기 → 음성 → 영어 → Ava 또는 Zoe (프리미엄), 설명용은 한국어 → 유나 (고품질). 받은 뒤 앱을 다시 실행하세요."],
  exLife:     ["🏠 В жизни", "🏠 일상"],
  video:      ["🎬 Видео главы %1", "🎬 챕터 %1 영상"],
  videoHint:  ["~%1 мин · обзор → уроки → повторение", "약 %1분 · 개요 → 레슨 → 복습"],
  lessonVid:  ["🎬 Видео с этого урока", "🎬 이 레슨부터 영상"],
  st_talk:    ["Small Talk", "Small Talk"],
  st_notes:   ["Further Studies", "Further Studies"],
  st_quiz:    ["Тест", "테스트"],
  quizHint:   ["Ответьте на все задания теста — тогда урок можно завершить", "테스트를 모두 풀어야 레슨을 마칠 수 있습니다"],
  prevLesson: ["Пред.", "이전"],
  nextLesson: ["След.", "다음"],
  mapSearch:  ["Поиск: день, глагол, выражение…", "검색: DAY·동사·표현…"],
  mapJump:    ["◎ К текущему дню", "◎ 오늘 DAY로"],
  mapNone:    ["Ничего не нашлось", "검색 결과가 없습니다"]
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
if (window.speechSynthesis) {
  loadVoices();
  speechSynthesis.onvoiceschanged = function () {   // на iOS список голосов приходит не сразу
    loadVoices();
    if (S.tab === "settings" && !lessonState && !reviewState && !player && document.getElementById("selEn")) viewSettings();
  };
}
/* Выбор голоса. Раньше брался первый голос языка, а на iPhone первыми часто идут
   роботизированные/шуточные (Albert, Fred, Bubbles, Zarvox…). Теперь: голос из настроек,
   иначе лучший по рейтингу — Premium/Enhanced, затем известные хорошие имена. */
var VOICE_BAD = /Albert|Bad News|Bahh|Bells|Boing|Bubbles|Cellos|Good News|Jester|Organ|Superstar|Trinoids|Whisper|Wobble|Zarvox|Fred|Junior|Kathy|Ralph|Grandma|Grandpa|Eddy|Flo|Reed|Rocko|Sandy|Shelley|Novelty/i;
// на корейском/русском iPhone пометки качества и имена локализованы: «(프리미엄)», «(고품질)», «(улучшенный)», «유나», «Милена»
var VOICE_HQ = /Premium|프리미엄|Enhanced|향상|고품질|Neural|Natural|Siri|Online|премиум|улучш/i;
var VOICE_GOOD = /유나|수라|민수|Милена|Юрий|Катя|Ava|Samantha|Allison|Susan|Zoe|Evan|Nathan|Joelle|Noelle|Tom|Nicky|Aaron|Daniel|Kate|Serena|Arthur|Martha|Stephanie|Jamie|Oliver|Yuna|Sora|Minsu|Jian|Milena|Yuri|Katya|Google|Microsoft/i;
function vLang(v) { return (v.lang || "").replace("_", "-"); }
/* На iPhone качество видно не в имени («Ava»), а в voiceURI:
   com.apple.voice.premium.en-US.Ava, …enhanced…, …compact…;
   роботизированные — com.apple.eloquence.* и com.apple.speech.synthesis.* */
function vQual(v) {
  var u = v.voiceURI || "", n = v.name || "";
  if (/premium/i.test(u) || /Premium|프리미엄|премиум/i.test(n)) return 3;
  if (/enhanced/i.test(u) || VOICE_HQ.test(n)) return 2;
  if (/eloquence|speech\.synthesis|novelty/i.test(u)) return -1;
  return /compact/i.test(u) ? 0 : 1;
}
function vLabel(v) {   // имя + качество: одинаковые имена (Yuna compact / Yuna enhanced) различимы
  var q = vQual(v);
  return v.name + (q === 3 ? " ★★ Premium" : q === 2 ? " ★ Enhanced" : q === 0 ? " (compact)" : "");
}
function voiceScore(v, lang) {
  var n = v.name || "", sc = 0, q = vQual(v);
  if (VOICE_BAD.test(n) || q < 0) sc -= 1000;
  sc += q === 3 ? 120 : q === 2 ? 90 : 0;
  if (VOICE_GOOD.test(n)) sc += 40;
  if (vLang(v) === lang) sc += 15;
  if (v.localService) sc += 5;
  return sc;
}
function voicesFor(lang) {   // голоса языка, лучшие сверху
  var pre = lang.slice(0, 2);
  return voices.filter(function (v) { return vLang(v).indexOf(pre) === 0; })
    .sort(function (a, b) { return voiceScore(b, lang) - voiceScore(a, lang); });
}
function bestVoice(lang, wanted) {
  var list = voicesFor(lang);
  if (wanted) { var w = list.filter(function (v) { return v.voiceURI === wanted; })[0] || list.filter(function (v) { return v.name === wanted; })[0]; if (w) return w; }
  return list[0];
}
function pickVoice() { return bestVoice(S.voice, S.voiceEn); }
function natVoice(lang) { return bestVoice(lang, S.voiceNat && S.voiceNat[lang]); }
function clearPlaying() { document.querySelectorAll(".playing").forEach(function (x) { x.classList.remove("playing"); }); }
/* Английский: если фраза есть в записи нейроголоса Kokoro (docs/audio/en/<id>.mp3,
   список — audio-ids.js), играем MP3; иначе — системный голос. Один общий <audio>:
   iOS разрешает дальнейшие play() без касания, если элемент уже был запущен по касанию. */
var AUDIO_BASE = "../audio/en/";
var AUDIO_SET = {};
(window.AUDIO_EN || "").split(" ").forEach(function (x) { if (x) AUDIO_SET[x] = 1; });
function audioId(text) {   // FNV-1a 32 бит по UTF-16 — как audio_id() в tools/make-audio.py
  var h = 0x811c9dc5, s = String(text).trim();
  for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 0x01000193) >>> 0; }
  return ("0000000" + h.toString(16)).slice(-8);
}
var AUD = typeof Audio !== "undefined" ? new Audio() : null, audUnlocked = false, sayTok = 0;
if (AUD) AUD.preload = "auto";
function unlockAudio() {
  if (audUnlocked || !AUD) return; audUnlocked = true;
  try { AUD.src = "../audio/silence.mp3"; var pr = AUD.play(); if (pr && pr.catch) pr.catch(function () {}); } catch (e) {}
}
function stopAll() {
  sayTok++;
  try { speechSynthesis.cancel(); } catch (e) {}
  if (AUD) { AUD.onended = AUD.onerror = null; try { AUD.pause(); } catch (e) {} }
}
/* Пояснения к видео глав (корейский): запись голосом Supertonic 2 — docs/audio/ko/<id>.mp3 */
var NAT_REC = { "ko-KR": { base: "../audio/ko/", set: {}, label: "F1 (Supertonic)", sample: "챕터 1. 일어난 일에 대해 자세히 말하기." } };
(window.AUDIO_KO || "").split(" ").forEach(function (x) { if (x) NAT_REC["ko-KR"].set[x] = 1; });
function natRec(lang) { var r = NAT_REC[lang]; return r && Object.keys(r.set).length ? r : null; }
function hasRec(text) { return S.rec !== false && AUD && AUDIO_SET[audioId(text)]; }
function sayEn(text, rate, onend) { sayText(text, "en", rate, onend); }
function sayText(text, lang, rate, onend) {   // onend вызывается один раз: по концу, по ошибке или если перебили
  var tok = ++sayTok, fired = false, en = lang === "en", nr = en ? null : natRec(lang);
  function end() { if (fired || tok !== sayTok) return; fired = true; if (onend) onend(); }
  function tts() {
    if (!window.speechSynthesis) { toast(ui("noTts")); return end(); }
    var u = new SpeechSynthesisUtterance(text);
    u.lang = en ? S.voice : lang; u.rate = rate; var v = en ? pickVoice() : natVoice(lang); if (v) u.voice = v;
    u.onend = u.onerror = end;
    try { speechSynthesis.speak(u); } catch (e) { end(); }
  }
  var src = en ? (hasRec(text) ? AUDIO_BASE + audioId(text) + ".mp3" : "")
    : (nr && S.recNat !== false && AUD && nr.set[audioId(text)] ? nr.base + audioId(text) + ".mp3" : "");
  if (!src) return tts();
  AUD.onended = end;
  AUD.onerror = function () { if (tok === sayTok) tts(); };
  AUD.src = src;
  try { AUD.preservesPitch = true; AUD.webkitPreservesPitch = true; } catch (e) {}
  AUD.defaultPlaybackRate = AUD.playbackRate = rate;
  var pr = AUD.play();
  if (pr && pr.catch) pr.catch(function () { if (tok === sayTok && !fired) tts(); });
}
function speak(text, el) {
  stopAll(); clearPlaying();
  if (el) el.classList.add("playing");
  sayEn(text, S.rate, function () { if (el) el.classList.remove("playing"); });
}
function sayList(els) {
  stopAll();
  var i = 0;
  (function next() {
    clearPlaying();
    if (i >= els.length || !els[i].isConnected) return;
    var el = els[i++]; el.classList.add("playing");
    sayEn(el.dataset.say, S.rate, next);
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
function gloss(d) { return S.lang === "ko" ? d.ko : (d.ru || d.ko); }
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
    (S.lang !== "ko" && b.ru ? '<p class="cite-tr">≈ ' + esc(b.ru) + "</p>" : "") +   // перевод цитаты (наш, не из книги)
    '<p class="cite-n">' + ui("citeExpr", b.page, to) + "</p></div>";
}

/* ---------- видео ---------- */
var YT = { list: "PLWGv_i60H2Exc_BaZS_4D39KSjnXLzw1i",
  ranges: [[1, 20, "DqrkMre_rVA"], [21, 40, "x6gXJ3z8I_U"], [41, 60, "IqO1VfZTAlM"], [61, 80, "y2168ClNKho"], [81, 100, "JdQ9_UGwo5s"]] };
function ytVerb(n) { var r = YT.ranges.filter(function (x) { return n >= x[0] && n <= x[1]; })[0] || YT.ranges[0]; return { from: r[0], to: r[1], url: "https://www.youtube.com/watch?v=" + r[2] + "&list=" + YT.list }; }
function ytExpr(n) { var b = COURSES.expr.base(n); return "https://www.youtube.com/results?search_query=" + encodeURIComponent("빨모쌤 " + b.pattern.replace(/~|\.\.\./g, " ")); }

/* ============================================================
   ЭКРАН · стиль A «POP 노트»: жёлтый фон, чёрные рамки, жёсткие тени,
   красный — 기본 동사, синий — 기초표현, нижняя панель вкладок,
   урок по шагам 1/5 … 5/5
   ============================================================ */
var tabbar = document.getElementById("tabbar");
var PLAY = '<span class="pl" aria-hidden="true">▶</span>';
var WEEK_KO = ["일요일", "월요일", "화요일", "수요일", "목요일", "금요일", "토요일"];
var WEEK_RU = ["воскресенье", "понедельник", "вторник", "среда", "четверг", "пятница", "суббота"];
var MON_RU = ["января", "февраля", "марта", "апреля", "мая", "июня", "июля", "августа", "сентября", "октября", "ноября", "декабря"];
function humanDate() {
  var d = new Date();
  return S.lang === "ko" ? (d.getMonth() + 1) + "월 " + d.getDate() + "일 " + WEEK_KO[d.getDay()]
    : d.getDate() + " " + MON_RU[d.getMonth()] + ", " + WEEK_RU[d.getDay()];
}
function streak() {
  var dates = {};
  ["verb", "expr"].forEach(function (id) { Object.keys(S.done[id]).forEach(function (k) { dates[S.done[id][k]] = 1; }); });
  var n = 0, cur = todayISO();
  if (!dates[cur]) cur = addDays(cur, -1);
  while (dates[cur]) { n++; cur = addDays(cur, -1); }
  return n;
}
function render(html, tab) {
  view.innerHTML = html;
  window.scrollTo(0, 0);
  tabbar.hidden = !tab;
  document.body.classList.toggle("in-lesson", !tab);
  if (tab) {
    S.tab = tab;
    tabbar.innerHTML = [["today", "🏠", "tabToday"], ["map", "🗺️", "tabMap"], ["review", "🃏", "tabReview"], ["settings", "⚙️", "tabSettings"]].map(function (x) {
      var badge = x[0] === "review" && dueCards().length ? '<i class="badge">' + dueCards().length + "</i>" : "";
      return '<button data-tab-go="' + x[0] + '" class="' + (tab === x[0] ? "on" : "") + '"><span>' + x[1] + "</span>" + ui(x[2]) + badge + "</button>";
    }).join("");
  }
}
function langBtn() {
  return '<button class="sticker sm" data-lang="' + (S.lang === "ko" ? "ru" : "ko") + '">' + (S.lang === "ko" ? "RU" : "한") + "</button>";
}
function segBars(n, cls) {
  var on = Math.round(n / 10), s = "";
  for (var i = 0; i < 10; i++) s += "<i" + (i < on ? ' class="on"' : "") + "></i>";
  return '<div class="seg ' + cls + '">' + s + "</div>";
}

/* ---------- 오늘 ---------- */
function todayCard(id) {
  var c = COURSES[id], n = currentDay(id), b = c.base(n), fin = doneCount(id) >= 100, dt = doneTodayFor(id);
  var lab = (id === "verb" ? "①" : "②") + " " + cname(id) + " · " + (id === "verb" ? "DAY " : "Day ") + n + (id === "expr" ? " · p." + b.page : "");
  var body = id === "verb"
    ? '<div class="w">' + c.title(b) + '</div><div class="s">' + esc(b.en) + '</div><div class="k">' + esc(tr(b)) + "</div>"
    : '<div class="w expr">' + c.title(b) + '</div><div class="k kb">' + esc(gloss(b)) + "</div>";
  return '<button class="card b ' + (id === "verb" ? "red" : "blue") + (dt ? " did" : "") + '" data-lesson="' + id + ":" + n + '">' +
    '<div class="lab">' + lab + (dt ? ' <span class="okm">✓ ' + ui("doneToday") + "</span>" : "") + (fin ? " · " + ui("courseDone") : "") + "</div>" +
    body + '<span class="go">' + (dt ? "↻" : "▶") + "</span></button>";
}
function viewToday() {
  lessonState = null; reviewState = null;
  stopAll();
  var st = streak(), due = dueCards().length, both = doneTodayFor("verb") && doneTodayFor("expr");
  var title = both ? ui("titleDone") : ui("titleA1") + "<br><em>" + ui("titleA2a") + "</em> " + ui("titleA2b");
  var html = '<div class="pad">' +
    (st ? '<span class="sticker tilt">🔥 ' + ui("streakN", st) + "</span>" : '<span class="sticker tilt">✏️ ' + ui("letsGo") + "</span>") +
    '<h1 class="title">' + title + "</h1>" +
    '<div class="date">' + esc(humanDate()) + "</div>" +
    todayCard("verb") + todayCard("expr") + videoBtn(chapterOf("expr", currentDay("expr")).n) +
    '<div class="bars b">' +
      '<div class="bar"><span>' + ui("cVerb") + "</span>" + segBars(doneCount("verb"), "r") + "<b>" + doneCount("verb") + "</b></div>" +
      '<div class="bar"><span>' + ui("cExpr") + "</span>" + segBars(doneCount("expr"), "bl") + "<b>" + doneCount("expr") + "</b></div>" +
    "</div>" +
    '<button class="rev b" data-tab-go="review"><span>' + ui("reviewToday") + "</span><b>" + ui("cardsN", due) + "</b></button>" +
  "</div>";
  render(html, "today");
}

/* ---------- 100일 ---------- */
function viewMap() {
  lessonState = null; reviewState = null;
  var id = S.mapTab || "expr", c = COURSES[id], chs = c.chapters(), days = c.days(), cur = currentDay(id), html = "", i = 0;
  html += '<div class="pad"><h1 class="title sm">' + ui("map") + "</h1>" +
    '<div class="tabs"><button class="sticker ' + (id === "verb" ? "on red" : "") + '" data-tab="verb">① ' + ui("cVerb") + "</button>" +
    '<button class="sticker ' + (id === "expr" ? "on blue" : "") + '" data-tab="expr">② ' + ui("cExpr") + "</button></div>" +
    '<div class="maptools"><input id="mapSearch" type="search" placeholder="' + ui("mapSearch") + '" autocomplete="off">' +
    '<button class="sticker sm" data-map-jump="1">' + ui("mapJump") + '</button></div>' +
    '<p class="fine" id="mapNone" hidden>' + ui("mapNone") + "</p>";
  function chip(n, label, search) {
    var cls = S.done[id][n] ? " done" : (n === cur ? " next" : "");
    return '<button class="chip b' + cls + '" data-lesson="' + id + ":" + n + '" data-search="' + esc((n + " " + pad(n) + " day " + search).toLowerCase()) + '"><i>' + pad(n) + "</i>" + label + "</button>";
  }
  Object.keys(chs).forEach(function (k) {
    var ch = chs[k];
    html += '<div class="chap"><span class="sticker sm">' + ui("chapterN", k) + "</span> <b>" + esc(t(ch)) + "</b> <small>DAY " + ch.from + "–" + ch.to + "</small>" +
      (id === "expr" ? ' <button class="sticker sm on blue vchip" data-video="' + k + '">🎬</button>' : "") + "</div>";
    if (id === "verb") {
      while (i < days.length && days[i].day <= ch.to) {
        var verb = days[i].verb, group = [];
        while (i < days.length && days[i].verb === verb && days[i].day <= ch.to) group.push(days[i++]);
        html += '<div class="grp"><b>' + esc(verb.toLowerCase()) + '</b><div class="chips">' + group.map(function (d) { return chip(d.day, c.label(d), verb + " " + (d.en || "") + " " + (d.ko || "") + " " + (d.ru || "")); }).join("") + "</div></div>";
      }
    } else {
      html += '<div class="chips col">' + days.filter(function (d) { return d.day >= ch.from && d.day <= ch.to; }).map(function (d) {
        return chip(d.day, '<span class="pt">' + esc(d.pattern) + '</span><span class="gl">' + esc(gloss(d)) + "</span>", d.pattern + " " + (d.ko || "") + " " + (d.ru || ""));
      }).join("") + "</div>";
    }
  });
  render(html + "</div>", "map");
}

/* ---------- 설정 ---------- */
function viewSettings() {
  lessonState = null; reviewState = null;
  function row(label, hint, ctrl) {
    return '<div class="srow"><div><label>' + label + "</label>" + (hint ? '<div class="hint">' + hint + "</div>" : "") + "</div>" + ctrl + "</div>";
  }
  function seg(attr, items, cur) {
    return '<div class="segc">' + items.map(function (x) {
      return '<button ' + attr + '="' + x[0] + '" class="' + (String(cur) === String(x[0]) ? "on" : "") + '">' + x[1] + "</button>";
    }).join("") + "</div>";
  }
  var v = ytVerb(currentDay("verb"));
  var html = '<div class="pad"><h1 class="title sm">' + ui("settings") + "</h1>" +
    '<div class="box b">' +
      row(ui("langLabel"), "", seg("data-lang", [["ko", "한국어"], ["ru", "Русский"]], S.lang)) +
      row(ui("theme"), "", seg("data-set-theme", [["auto", ui("tAuto")], ["light", ui("tLight")], ["dark", ui("tDark")]], S.theme)) +
      row(ui("rate"), "", seg("data-rate", [[0.75, "0.75"], [0.95, "0.95"], [1.1, "1.1"]], S.rate)) +
      row(ui("accent"), "", seg("data-voice", [["en-US", "US"], ["en-GB", "UK"]], S.voice)) +
      voiceRow("vEn", "selEn", S.voice, S.voiceEn, recSample(), "Heart (Kokoro)", S.rec !== false) +
      voiceRow("vNat", "selNat", natLang(), (S.voiceNat || {})[natLang()],
        natRec(natLang()) ? natRec(natLang()).sample : (S.lang === "ko" ? "방금 비행기를 놓칠 뻔했어요." : "Я чуть не опоздал на рейс."),
        natRec(natLang()) ? natRec(natLang()).label : "", S.recNat !== false) +
      '<p class="fine">' + ui("vHint") + "</p>" +
    "</div>" +
    '<div class="box b">' +
      row(ui("progVerb"), ui("progHint"), '<input type="number" id="progVerb" min="0" max="100" inputmode="numeric" value="' + doneCount("verb") + '">') +
      row(ui("offline"), '<span id="offHint">' + ui("offHint") + "</span>", '<button class="sticker" id="offBtn">' + ui("download") + "</button>") +
    "</div>" +
    '<div class="box b"><div class="srow"><div><label>' + ui("watching") + "</label></div></div>" +
      '<a class="link" target="_blank" rel="noopener" href="' + v.url + '">▶ ' + ui("ytVerb", v.from, v.to) + "</a>" +
      '<a class="link" target="_blank" rel="noopener" href="' + ytExpr(currentDay("expr")) + '">▶ ' + ui("ytExpr") + "</a></div>" +
    '<button class="danger" id="reset">' + ui("reset") + "</button>" +
    '<p class="fine">' + ui("footer") + ' · v15</p><p class="fine"><a href="../../">' + ui("otherApps") + " →</a></p></div>";
  render(html, "settings");
  wireSettings();
}
function recSample() {   // фраза, у которой точно есть запись
  var f = COURSES.expr.full(2) || COURSES.expr.full(1), c = f ? f.examples.concat(f.more || []) : [];
  for (var i = 0; i < c.length; i++) if (AUDIO_SET[audioId(c[i].en)]) return c[i].en;
  return "I almost missed my flight.";
}
function voiceRow(label, id, lang, cur, sample, withAi, aiOn) {
  // withAi (название AI-голоса): первой строкой списка идёт записанный AI-голос, ниже — голоса iPhone
  var list = voicesFor(lang), ai = withAi && aiOn;
  var opts = (withAi ? '<option value="__ai__"' + (ai ? " selected" : "") + ">★★★ AI · " + esc(withAi) + " — " + ui("recAi") + "</option>" : "") +
    '<option value=""' + (withAi && !ai && !cur ? " selected" : "") + ">" + (withAi ? ui("recIos") + " · " : "") + ui("vAuto") + (list[0] ? " — " + esc(vLabel(list[0])) : "") + "</option>" + list.map(function (v) {
    var bad = voiceScore(v, lang) < 0 ? " ✗" : "";
    return '<option value="' + esc(v.voiceURI || v.name) + '"' + (!ai && (v.voiceURI || v.name) === cur ? " selected" : "") + ">" + esc(vLabel(v)) + " · " + esc(vLang(v)) + bad + "</option>";
  }).join("");
  return '<div class="srow"><div><label>' + ui(label) + '</label></div><div class="vsel"><select id="' + id + '" data-lang="' + lang + '">' + opts + "</select>" +
    '<button class="sticker sm" data-vtest="' + id + '" data-sample="' + esc(sample) + '">' + ui("vTest") + "</button></div></div>";
}
function wireSettings() {
  var sEn = document.getElementById("selEn"), sNat = document.getElementById("selNat");
  if (sEn) sEn.onchange = function () {
    if (this.value === "__ai__") S.rec = true; else { S.rec = false; S.voiceEn = this.value; }
    save();
  };
  if (sNat) sNat.onchange = function () {
    if (this.value === "__ai__") S.recNat = true;
    else { S.recNat = false; S.voiceNat = S.voiceNat || {}; S.voiceNat[this.getAttribute("data-lang")] = this.value; }
    save();
  };
  document.getElementById("progVerb").onchange = function () {
    var n = Math.max(0, Math.min(100, parseInt(this.value, 10) || 0)), d = {}, t0 = addDays(todayISO(), -1);
    for (var i = 1; i <= n; i++) d[i] = S.done.verb[i] || t0;
    S.done.verb = d; save(); toast(ui("progSet", n));
  };
  document.getElementById("reset").onclick = function () {
    if (!confirm(ui("resetQ"))) return;
    S.done = { verb: {}, expr: {} }; S.queue = []; save(); viewToday();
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
   УРОК — 5 шагов: 표현 · 예문 · Small talk · Further · 테스트
   ============================================================ */
var lessonState = null;
var STEPS = ["intro", "ex", "talk", "notes", "quiz"];

function startLesson(id, n) {
  reviewState = null;
  var f = COURSES[id].full(n);
  lessonState = { id: id, day: n, step: 0, wrong: 0, answered: {}, picked: {}, choice: {}, pools: {}, revealed: false };
  if (f) f.quiz.forEach(function (q, i) {
    if (q.type === "build") { lessonState.picked[i] = []; lessonState.pools[i] = shuffle(q.answer.split(/\s+/).filter(Boolean).concat(q.extra || [])); }
  });
  document.body.classList.remove("hide-tr");
  renderLesson();
}
function lessonFull() { return COURSES[lessonState.id].full(lessonState.day); }
function exCard(item, num) {
  var c = COURSES[lessonState.id];
  return '<div class="ex b" tabindex="0" data-say="' + esc(item.en) + '"><div class="n">' + num + '</div><div class="e">' + c.hl(item.en, lessonState.day) +
    '<div class="t">' + esc(tr(item)) + "</div></div>" + PLAY + "</div>";
}

function lessonNav(id, n) {   // ◀ предыдущий урок · следующий урок ▶
  var c = COURSES[id], d = id === "verb" ? "DAY " : "Day ";
  function btn(m, prev) {
    var b = m >= 1 && m <= 100 ? c.base(m) : null;
    if (!b) return "<span></span>";
    var name = id === "verb" ? b.verb.toLowerCase() : b.pattern;
    return '<button class="lnav' + (prev ? "" : " r") + '" data-lesson="' + id + ":" + m + '">' + (prev ? "◀ " + ui("prevLesson") + " " : ui("nextLesson") + " ") + d + m + " · <i>" + esc(name) + "</i>" + (prev ? "" : " ▶") + "</button>";
  }
  return '<div class="lnavrow">' + btn(n - 1, true) + '<span class="lnav cur">' + d + n + "</span>" + btn(n + 1, false) + "</div>";
}
function renderLesson() {
  var id = lessonState.id, n = lessonState.day, c = COURSES[id], b = c.base(n), f = c.full(n);
  var steps = f ? STEPS : ["intro"], k = lessonState.step, step = steps[k], last = k === steps.length - 1;
  var col = id === "verb" ? "red" : "blue";
  var html = '<div class="pad lesson">' +
    '<div class="top"><button class="x b" data-home="1" aria-label="' + ui("back") + '">✕</button>' +
    '<div class="prog ' + col + '"><i style="width:' + Math.round((k + 1) / steps.length * 100) + '%"></i></div>' +
    '<span class="sticker sm">' + (k + 1) + " / " + steps.length + "</span>" + langBtn() + "</div>" +
    lessonNav(id, n) +
    '<div class="stepname">' + ui("st_" + step) + (step === "ex" && f ? " · " + (f.examples.length + (f.more || []).length) + (S.lang === "ko" ? "문장" : " фраз") : "") + "</div>";

  if (step === "intro") {
    html += '<div class="pat b ' + col + '"><div class="lab">' + (id === "verb" ? "① " : "② ") + cname(id) + " · " + (id === "verb" ? "DAY " : "Day ") + n + "</div>" +
      '<div class="w' + (id === "expr" ? " expr" : "") + '">' + c.title(b) + "</div>" + (id === "expr" ? '<div class="k">' + esc(gloss(b)) + "</div>" : "") + "</div>" +
      citeBox(id, n);
    if (id === "verb" && b.image) {
      var yv = ytVerb(n);
      html += '<div class="scene b"><img src="' + esc((window.IMG_BASE || "../images/") + b.image) + '" alt=""><a class="sticker sm yt" target="_blank" rel="noopener" href="' + yv.url + '">🎬 DAY ' + yv.from + "–" + yv.to + "</a></div>";
    } else if (id === "expr") {
      if (b.image) html += '<div class="scene b"><img src="' + esc(b.image) + '" alt=""></div>';
      html += '<div class="vrow"><button class="sticker on blue" data-video="' + chapterOf("expr", n).n + ":" + n + '">' + ui("lessonVid") + "</button>" +
        '<a class="sticker ytl" target="_blank" rel="noopener" href="' + ytExpr(n) + '">▶ YouTube · 빨모쌤</a></div>';
    }
    if (f) html += '<div class="mean b"><div class="lab2">' + ui("meaning") + "</div>" + esc(t(f.meaning)) + "</div>" +
      '<p class="fine">' + ui("ownNote") + "</p>";
  }
  if (step === "ex") {
    var more = f.more || [];
    html += '<div class="tools"><button class="sticker" data-playall="exs">' + ui("listenAll") + "</button>" +
      '<button class="sticker' + (document.body.classList.contains("hide-tr") ? " on" : "") + '" data-hidetr="1">' + ui("hideTr") + "</button></div>" +
      '<div id="exs">' + (id === "expr"   // 기초표현: 4 по работе + 4 из жизни
        ? '<div class="exh">' + ui("exWork") + "</div>" + f.examples.map(function (e, i) { return exCard(e, i + 1); }).join("") +
          '<div class="exh">' + ui("exLife") + "</div>" + more.map(function (e, i) { return exCard(e, f.examples.length + i + 1); }).join("")
        : f.examples.concat(more).map(function (e, i) { return exCard(e, i + 1); }).join("")) + "</div>";
  }
  if (step === "talk") {
    html += '<div class="tools"><button class="sticker" data-playall="dlg">' + ui("listenAll") + '</button></div><p class="fine">' + ui("hintDlg") + "</p>" +
      '<div id="dlg" class="dlg">' + f.dialogue.map(function (l) {
        var side = l.s === "A" ? "a" : "bside";
        if (l.you && !lessonState.revealed) {
          return '<div class="bub ' + side + ' you b" tabindex="0" data-reveal="1"><div class="who">' + esc(l.s) + " · " + ui("you") + '</div><div class="e">' + ui("yourLine") + '</div><div class="t">' + esc(tr(l)) + "</div></div>";
        }
        return '<div class="bub ' + side + ' b" tabindex="0" data-say="' + esc(l.en) + '"><div class="who">' + esc(l.s) + (l.you ? " · " + ui("you") : "") + '</div><div class="e">' +
          COURSES[id].hl(l.en, n) + '</div><div class="t">' + esc(tr(l)) + "</div></div>";
      }).join("") + "</div>";
  }
  if (step === "notes") {
    html += f.notes.map(function (x, i) { return '<div class="note b"><span class="n">' + (i + 1) + "</span><div>" + esc(t(x)) + "</div></div>"; }).join("");
  }
  if (step === "quiz") {
    html += f.quiz.map(function (q, i) {
      if (q.type === "build") {
        return '<div class="q b" id="q' + i + '"><div class="lab2">' + ui("buildIt") + '</div><div class="prompt">' + esc(S.lang === "ko" ? (q.ko || q.ru) : q.ru) + "</div>" +
          '<div class="slot" id="slot' + i + '"></div><div class="tokens">' + lessonState.pools[i].map(function (w, j) {
            return '<button class="tok" data-tok="' + i + ":" + j + '">' + esc(w) + "</button>";
          }).join("") + '</div><div class="qbtns"><button class="sticker sm" data-clear="' + i + '">' + ui("clear") + '</button></div><div class="expl" id="v' + i + '"></div></div>';
      }
      return '<div class="q b" id="q' + i + '"><div class="lab2">' + ui("pickIt") + '</div><div class="prompt">' + esc(S.lang === "ko" ? (q.q_ko || q.q_ru) : q.q_ru) + "</div>" +
        '<div class="opts">' + q.options.map(function (o, j) { return '<button class="opt" data-opt="' + i + ":" + j + '">' + esc(o.en) + "</button>"; }).join("") + "</div>" +
        '<div class="expl" id="v' + i + '"></div></div>';
    }).join("") + '<div id="result"></div>';
  }
  var quizLeft = step === "quiz" && f ? f.quiz.length - Object.keys(lessonState.answered).length : 0;
  html += "</div>" +
    '<div class="cta">' + (quizLeft > 0 ? '<div class="quizhint" id="quizHint">' + ui("quizHint") + "</div>" : "") +
    '<div class="ctarow">' + (k > 0 ? '<button class="b back" data-prev="1" aria-label="' + ui("back") + '">←</button>' : "") +
    '<button class="b ' + col + '"' + (last ? ' id="finishBtn"' : "") + (quizLeft > 0 ? " disabled" : "") + ' data-' + (last ? "finish" : "next") + '="1">' + (last ? ui("finish") + " ✓" : ui("nextStep")) + "</button></div></div>";
  render(html, null);
  if (step === "quiz") { f.quiz.forEach(function (q, i) { drawQ(i); }); drawResult(); }
}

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
  var fb = document.getElementById("finishBtn"), qh = document.getElementById("quizHint");
  if (fb) fb.disabled = keys.length < f.quiz.length;
  if (qh) qh.hidden = keys.length >= f.quiz.length;
  if (keys.length < f.quiz.length) { box.innerHTML = ""; return; }
  var ok = keys.filter(function (k) { return lessonState.answered[k]; }).length;
  box.innerHTML = '<div class="result b"><div class="score">' + ok + "/" + f.quiz.length + "</div><p>" + (ok === f.quiz.length ? ui("allRight") : ui("someWrong")) + "</p></div>";
}
function finishLesson() {
  var id = lessonState.id, n = lessonState.day, f = COURSES[id].full(n);
  if (f && Object.keys(lessonState.answered).length < f.quiz.length) { toast(ui("quizHint")); return; }
  if (!S.done[id][n]) S.done[id][n] = todayISO();
  if (f) f.examples.slice(0, 3).forEach(function (e) { pushCard(id, n, e.en); });
  save();
  var other = id === "verb" ? "expr" : "verb";
  toast(doneTodayFor(other) ? ui("bothDone") : ui("dayDone", cname(id), n) + " · " + ui("nextOther", cname(other)));
  viewToday();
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
  lessonState = null;
  var due = dueCards();
  if (!due.length) {
    reviewState = null;
    render('<div class="pad"><h1 class="title sm">' + ui("review") + '</h1><div class="empty b"><b>' + ui("emptyTitle") + "</b><p>" + ui("emptyBody") + "</p></div></div>", "review");
    return;
  }
  reviewState = { cards: shuffle(due), i: 0, revealed: false, right: 0 };
  renderCard();
}
function renderCard() {
  var r = reviewState, cd = r.cards[r.i], id = cd.course || "verb", col = id === "verb" ? "red" : "blue";
  var body = '<div class="pad"><h1 class="title sm">' + ui("review") + ' <span class="sticker sm">' + (r.i + 1) + " / " + r.cards.length + "</span></h1>" +
    '<div class="rcard b"><span class="sticker sm ' + col + ' on">' + cname(id) + " · Day " + pad(cd.day) + "</span>";
  if (!r.revealed) {
    body += '<div class="ask">' + esc(S.lang === "ko" ? cd.ko : cd.ru) + '</div></div><p class="fine c">' + ui("sayAloud") + "</p>" +
      '<button class="big b ' + col + '" data-reveal-card="1">' + ui("show") + "</button>";
  } else {
    body += '<div class="ans">' + COURSES[id].hl(cd.en, cd.day) + '</div><div class="t">' + esc(S.lang === "ko" ? cd.ko : cd.ru) + "</div>" +
      '<button class="sticker" data-say="' + esc(cd.en) + '">' + ui("listen") + "</button></div>" +
      '<div class="btnrow"><button class="big b" data-grade="0">' + ui("forgot") + '</button><button class="big b ' + col + '" data-grade="1">' + ui("knew") + "</button></div>";
  }
  render(body + "</div>", "review");
}
function grade(ok) {
  var r = reviewState, cd = r.cards[r.i];
  var real = S.queue.filter(function (x) { return x.k === cd.k; })[0] || cd;
  if (ok) { real.level = Math.min(real.level + 1, INTERVALS.length - 1); r.right++; } else real.level = 0;
  real.due = addDays(todayISO(), INTERVALS[real.level]);
  save(); r.i++; r.revealed = false;
  if (r.i >= r.cards.length) { toast(ui("reviewDone", r.right, r.cards.length)); reviewState = null; viewToday(); } else renderCard();
}

/* ---------- офлайн ---------- */
var CACHE = "duo100-v15";
function offlineUrls() {
  var list = ["./", "index.html", "app.js", "duo.css", "expr-data.js", "manifest.webmanifest", "fonts/bhs.css", "fonts/BlackHanSans-subset.woff2",
    "../data.js", "../fonts.css", "../icons/alt/duo-180.png", "../icons/alt/duo-192.png", "../icons/alt/duo-512.png"];
  (window.FONT_FILES || []).forEach(function (f) { list.push("../" + f); });
  (window.DAYS || []).forEach(function (d) { if (d.image) list.push("../images/" + d.image); });
  (window.EXPR_DAYS || []).forEach(function (d) { if (d.image) list.push(d.image); });
  list.push("audio-ids.js", "audio-ids-ko.js", "../audio/silence.mp3");
  Object.keys(NAT_REC).forEach(function (l) { Object.keys(NAT_REC[l].set).forEach(function (id) { list.push(NAT_REC[l].base + id + ".mp3"); }); });
  Object.keys(AUDIO_SET).forEach(function (id) { list.push(AUDIO_BASE + id + ".mp3"); });
  return list;
}
function offlineStatus() {
  if (!window.caches) return Promise.resolve(null);
  var urls = offlineUrls();
  return caches.open(CACHE).then(function (c) {
    return Promise.all(urls.map(function (u) { return c.match(u).then(function (r) { return r ? (r.headers.get("content-length") | 0) || 1 : 0; }); }));
  }).then(function (sz) { return { have: sz.filter(Boolean).length, total: urls.length, bytes: sz.reduce(function (a, b) { return a + b; }, 0) }; });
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
   ВИДЕО ГЛАВЫ 기초표현 — собирается из данных урока и озвучивается
   голосами iPhone (английский + корейский/русский). Порядок:
   обзор главы → по каждому уроку: картинка, выражение, смысл,
   3 примера крупно (EN ×2 + перевод), быстрая проверка → итог.
   ~1.5–2 мин на урок, ~10 мин на главу.
   ============================================================ */
var player = null;
function speakable(p) {
  return p.replace(/p\.p\./g, "past participle").replace(/~|\.\.\./g, " ").replace(/-(ed|er|ing)\b/g, "$1")
    .replace(/[()]/g, "").replace(/\//g, " or ").replace(/\s+/g, " ").trim();
}
function firstSentences(text, n) {
  var parts = (text || "").split(/(?<=[.!?。])\s+/);
  return parts.slice(0, n).join(" ");
}
function natLang() { return S.lang === "ko" ? "ko-KR" : "ru-RU"; }
function buildChapterScript(k) {
  var ch = window.EXPR_CHAPTERS[k], ko = S.lang === "ko", steps = [];
  var days = window.EXPR_DAYS.filter(function (d) { return d.day >= ch.from && d.day <= ch.to; });
  var seg = 0;   // сегменты для ⏮/⏭: заставка, обзор, каждый урок, повторение, итог
  function add(scene, say, lang, extra) { steps.push(Object.assign({ scene: scene, say: say, lang: lang, seg: seg }, extra || {})); }
  var titleScene = { type: "title", ch: k };
  add(titleScene, ko ? "챕터 " + k + ". " + ch.ko + "." : "Глава " + k + ". " + ch.ru + ".", natLang());
  add(titleScene, ko ? "이번 챕터에서는 표현 " + days.length + "개를 배워요." : "В этой главе " + days.length + " выражений.", natLang());
  seg++;
  var listScene = { type: "list", ch: k };
  days.forEach(function (d, i) {
    var sc = Object.assign({}, listScene, { hi: i });
    add(sc, ko ? (i + 1) + "번." : (i + 1) + ".", natLang());
    add(sc, speakable(d.pattern), "en");
    add(sc, gloss(d).replace(/~/g, "…"), natLang());
  });
  days.forEach(function (d) {
    var f = COURSES.expr.full(d.day); if (!f) return;
    seg++;
    var ls = { type: "lesson", day: d.day };
    add(ls, ko ? d.day + "일차." : "День " + d.day + ".", natLang(), { mark: d.day });
    add(ls, speakable(d.pattern), "en");
    add(ls, gloss(d).replace(/~/g, "…"), natLang());
    add(ls, firstSentences(t(f.meaning), 2), natLang());
    [f.examples[0], f.examples[1], (f.more || [])[0] || f.examples[2]].forEach(function (e, i) {   // 2 по работе + 1 из жизни
      var es = { type: "ex", day: d.day, i: i, e: e };
      add(es, ko ? "예문 " + (i + 1) + "." : "Пример " + (i + 1) + ".", natLang());
      add(es, e.en, "en");
      add(es, e.en, "en", { slow: true });
      add(es, tr(e), natLang());
      add(Object.assign({}, es, { shadow: true }), "", null, { wait: 1800 + e.en.length * 70 });   // пауза: повторить вслух
    });
    var q = f.quiz.filter(function (x) { return x.type === "pick"; })[0];
    if (q) {
      var right = q.options.filter(function (o) { return o.ok; })[0];
      var qs = { type: "check", day: d.day, q: q, reveal: false };
      add(qs, ko ? "확인 문제. " + (q.q_ko || q.q_ru) : "Проверка. " + q.q_ru, natLang());
      add(qs, "", null, { wait: 3500 });
      add(Object.assign({}, qs, { reveal: true }), right.en, "en");
      add(Object.assign({}, qs, { reveal: true }), t(q.why), natLang());
    }
  });
  seg++;
  // повторение главы: перевод → пауза → английский (вспомнить самому)
  add({ type: "recapT", ch: k }, ko ? "마지막으로 복습 퀴즈! 우리말을 듣고 영어로 말해 보세요." : "Напоследок — мини-повторение. Услышите перевод — скажите по-английски.", natLang());
  days.forEach(function (d) {
    var f = COURSES.expr.full(d.day); if (!f) return;
    var e = (f.more || [])[1] || f.examples[0], rs = { type: "recap", day: d.day, e: e, reveal: false };
    add(rs, tr(e), natLang());
    add(rs, "", null, { wait: 2500 + e.en.length * 60 });
    add(Object.assign({}, rs, { reveal: true }), e.en, "en");
  });
  seg++;
  add({ type: "outro", ch: k }, ko ? "챕터 " + k + " 끝! 이제 레슨에서 직접 말해 보세요." : "Глава " + k + " пройдена! Теперь потренируйтесь в уроках.", natLang());
  return steps;
}

function openPlayer(k, startDay) {
  stopAll();
  var steps = buildChapterScript(k);
  var start = 0;
  if (startDay) for (var i = 0; i < steps.length; i++) if (steps[i].mark === startDay) { start = i; break; }
  player = { ch: k, steps: steps, i: start, playing: true, token: 0, lastScene: null };
  var el = document.getElementById("player") || document.body.appendChild(h('<div id="player" role="dialog"></div>'));
  el.hidden = false;
  document.body.classList.add("noscroll");
  playerStep();
}
function closePlayer() {
  if (!player) return;
  player.token++; player = null;
  stopAll();
  var el = document.getElementById("player"); if (el) { el.hidden = true; el.innerHTML = ""; }
  document.body.classList.remove("noscroll");
}
function sceneKey(sc) { return JSON.stringify([sc.type, sc.ch, sc.day, sc.i, sc.hi, !!sc.reveal]); }
function sceneHTML(sc) {
  var ko = S.lang === "ko";
  function img(d) {
    var b = COURSES.expr.base(d);
    return b.image ? '<div class="pv-img"><img src="' + esc(b.image) + '" alt=""></div>'
      : '<div class="pv-img ph"><span>' + esc(b.pattern) + "</span></div>";
  }
  if (sc.type === "title" || sc.type === "outro") {
    var ch = window.EXPR_CHAPTERS[sc.ch];
    return '<div class="pv-center"><span class="sticker on red">' + (ko ? "챕터 " : "Глава ") + sc.ch + "</span>" +
      '<div class="pv-h">' + esc(t(ch)) + "</div><div class=\"pv-sub\">📖 빨모쌤의 영어회화 기초표현 100 · Day " + ch.from + "–" + ch.to + "</div>" +
      (sc.type === "outro" ? '<div class="pv-sub big">✓ ' + (ko ? "챕터 완료" : "Глава пройдена") + "</div>" : "") + "</div>";
  }
  if (sc.type === "list") {
    var c2 = window.EXPR_CHAPTERS[sc.ch];
    var days = window.EXPR_DAYS.filter(function (d) { return d.day >= c2.from && d.day <= c2.to; });
    return '<div class="pv-list">' + days.map(function (d, i) {
      return '<div class="pv-li' + (i === sc.hi ? " on" : "") + '">' + (d.image ? '<img src="' + esc(d.image) + '" alt="">' : '<i></i>') +
        '<div><b>' + esc(d.pattern) + "</b><span>" + esc(gloss(d)) + "</span></div></div>";
    }).join("") + "</div>";
  }
  var b = COURSES.expr.base(sc.day), f = COURSES.expr.full(sc.day);
  if (sc.type === "lesson") {
    return img(sc.day) + '<div class="pv-txt"><span class="sticker sm on blue">Day ' + sc.day + " · p." + b.page + "</span>" +
      '<div class="pv-pat">' + COURSES.expr.title(b) + '</div><div class="pv-ko">' + esc(gloss(b)) + "</div>" +
      '<div class="pv-mean">' + esc(firstSentences(t(f.meaning), 2)) + "</div></div>";
  }
  if (sc.type === "ex") {
    return img(sc.day) + '<div class="pv-txt"><span class="sticker sm">' + esc(b.pattern) + " · " + (sc.i + 1) + "/3</span>" +
      '<div class="pv-en">' + COURSES.expr.hl(sc.e.en, sc.day) + '</div><div class="pv-tr">' + esc(tr(sc.e)) + "</div>" +
      (sc.shadow ? '<div class="pv-wait">🗣 ' + (ko ? "따라 말해 보세요" : "Повторите вслух") + "</div>" : "") + "</div>";
  }
  if (sc.type === "recapT") {
    return '<div class="pv-center"><span class="sticker on red">' + (ko ? "복습 퀴즈" : "Повторение") + '</span><div class="pv-h">' + (ko ? "우리말 → 영어" : "Перевод → English") + "</div>" +
      '<div class="pv-sub">' + (ko ? "듣고, 영어로 말하고, 확인!" : "Слушаем, говорим по-английски, проверяем!") + "</div></div>";
  }
  if (sc.type === "recap") {
    return img(sc.day) + '<div class="pv-txt"><span class="sticker sm on red">' + esc(b.pattern) + "</span>" +
      '<div class="pv-q">' + esc(tr(sc.e)) + "</div>" +
      (sc.reveal ? '<div class="pv-en">' + COURSES.expr.hl(sc.e.en, sc.day) + "</div>" : '<div class="pv-wait">🗣 ' + (ko ? "영어로 말해 보세요…" : "Скажите по-английски…") + "</div>") + "</div>";
  }
  if (sc.type === "check") {
    var right = sc.q.options.filter(function (o) { return o.ok; })[0];
    return img(sc.day) + '<div class="pv-txt"><span class="sticker sm on red">' + (ko ? "확인 문제" : "Проверка") + "</span>" +
      '<div class="pv-q">' + esc(ko ? (sc.q.q_ko || sc.q.q_ru) : sc.q.q_ru) + "</div>" +
      (sc.reveal ? '<div class="pv-en ok">✓ ' + esc(right.en) + '</div><div class="pv-tr">' + esc(t(sc.q.why)) + "</div>"
        : '<div class="pv-wait">' + (ko ? "속으로 말해 보세요…" : "Скажите про себя…") + "</div>") + "</div>";
  }
  return "";
}
function playerFrame() {
  var p = player, st = p.steps[p.i], ch = window.EXPR_CHAPTERS[p.ch];
  var lessons = window.EXPR_DAYS.filter(function (d) { return d.day >= ch.from && d.day <= ch.to; });
  var curDay = st.scene.day;
  return '<div class="pv-top"><button class="pv-x" data-pv="close" aria-label="close">✕</button>' +
    '<div class="pv-ttl">🎬 ' + (S.lang === "ko" ? "챕터 " : "Глава ") + p.ch + " · " + esc(t(ch)) + "</div></div>" +
    '<div class="pv-bar"><i style="width:' + Math.round((p.i + 1) / p.steps.length * 100) + '%"></i></div>' +
    '<div class="pv-stage" id="pvStage"></div>' +
    '<div class="pv-ctl"><button data-pv="prev">⏮</button><button class="pp" data-pv="toggle">' + (p.playing ? "⏸" : "▶") + '</button><button data-pv="next">⏭</button></div>' +
    '<div class="pv-chips">' + lessons.map(function (d) {
      return '<button data-pv-day="' + d.day + '" class="' + (d.day === curDay ? "on" : "") + '">' + d.day + "</button>";
    }).join("") + "</div>";
}
function playerStep() {
  var p = player; if (!p) return;
  var el = document.getElementById("player");
  if (p.i >= p.steps.length) { p.i = p.steps.length - 1; p.playing = false; }
  var st = p.steps[p.i], key = sceneKey(st.scene);
  el.innerHTML = playerFrame();
  var stage = document.getElementById("pvStage");
  stage.innerHTML = sceneHTML(st.scene);
  if (key !== p.lastScene) { stage.classList.add("enter"); p.lastScene = key; }
  if (!p.playing) return;
  var tok = ++p.token;
  function next() { if (!player || player.token !== tok || !player.playing) return; player.i++; if (player.i >= player.steps.length) { player.playing = false; player.i = player.steps.length - 1; playerStep(); return; } setTimeout(playerStep, 350); }
  if (st.wait) { setTimeout(next, st.wait); return; }
  if (!st.say) { setTimeout(next, 300); return; }
  var done = false, fallback = setTimeout(function () { if (!done) { done = true; next(); } }, 2500 + st.say.length * 160);
  var t0 = Date.now(), est = 600 + st.say.length * (st.lang === "en" ? 75 : 140);
  function fin() {   // без голоса (ошибка/мгновенный конец) держим сцену расчётное время
    if (done) return; done = true; clearTimeout(fallback);
    var left = est * 0.6 - (Date.now() - t0); left > 0 ? setTimeout(next, left) : next();
  }
  if (st.lang === "en") { sayEn(st.say, st.slow ? Math.max(0.6, S.rate - 0.25) : S.rate, fin); return; }
  sayText(st.say, st.lang, 1, fin);
}
function playerCmd(cmd, day) {
  var p = player; if (!p) return;
  stopAll();
  p.token++;
  function sceneStart(i) { var k = sceneKey(p.steps[i].scene); while (i > 0 && sceneKey(p.steps[i - 1].scene) === k) i--; return i; }
  if (cmd === "toggle") { p.playing = !p.playing; if (p.playing) p.i = sceneStart(p.i); }
  else if (cmd === "next") { var g = p.steps[p.i].seg, i = p.i; while (i < p.steps.length - 1 && p.steps[i].seg === g) i++; p.i = i; p.playing = true; }
  else if (cmd === "prev") {   // в начало сегмента, а если уже в начале — в предыдущий
    var g2 = p.steps[p.i].seg, j2 = p.i; while (j2 > 0 && p.steps[j2 - 1].seg === g2) j2--;
    if (p.i - j2 < 2 && j2 > 0) { g2 = p.steps[j2 - 1].seg; while (j2 > 0 && p.steps[j2 - 1].seg >= g2) j2--; }
    p.i = j2; p.playing = true;
  }
  else if (cmd === "day") { for (var j = 0; j < p.steps.length; j++) if (p.steps[j].mark === day) { p.i = j; break; } p.playing = true; }
  p.lastScene = null;
  playerStep();
}
function chapterMinutes(k) {   // оценка длительности по объёму текста (ko ~6.5 зн/с, en ~13 зн/с, паузы)
  var sec = 0;
  buildChapterScript(k).forEach(function (st) {
    sec += 0.35 + (st.wait ? st.wait / 1000 : 0) + (st.say ? st.say.length / (st.lang === "en" ? 13 : (S.lang === "ko" ? 6.5 : 13)) : 0);
  });
  return Math.max(1, Math.round(sec / 60));
}
function videoBtn(k) {
  return '<button class="vbtn b" data-video="' + k + '"><b>' + ui("video", k) + "</b><span>" + esc(t(window.EXPR_CHAPTERS[k])) + " · " + ui("videoHint", chapterMinutes(k)) + "</span><i>▶</i></button>";
}

/* ============================================================
   СОБЫТИЯ
   ============================================================ */
function go(tab) {
  if (tab === "map") viewMap(); else if (tab === "review") viewReview(); else if (tab === "settings") viewSettings(); else viewToday();
}
function rerender() {
  var y = window.scrollY;
  if (lessonState) renderLesson(); else if (reviewState) renderCard(); else go(S.tab);
  window.scrollTo(0, y);
}
function applyTheme() {
  if (S.theme === "auto") document.documentElement.removeAttribute("data-theme");
  else document.documentElement.setAttribute("data-theme", S.theme);
}

document.addEventListener("click", function (e) {
  var el, p;
  unlockAudio();
  if ((el = e.target.closest("[data-pv]"))) { if (el.dataset.pv === "close") closePlayer(); else playerCmd(el.dataset.pv); return; }
  if ((el = e.target.closest("[data-pv-day]"))) { playerCmd("day", +el.dataset.pvDay); return; }
  if ((el = e.target.closest("[data-video]"))) { p = el.dataset.video.split(":"); openPlayer(+p[0], p[1] ? +p[1] : 0); return; }
  if ((el = e.target.closest("[data-tab-go]"))) { save(); go(el.dataset.tabGo); return; }
  if (e.target.closest("[data-home]")) { go(S.tab === "map" ? "map" : "today"); return; }
  if ((el = e.target.closest("[data-tab]"))) { S.mapTab = el.dataset.tab; save(); viewMap(); return; }
  if (e.target.closest("[data-map-jump]")) {
    var inp = document.getElementById("mapSearch");
    if (inp && inp.value) { inp.value = ""; filterMap(""); }
    var curChip = document.querySelector(".chip.next") || document.querySelector(".chip");
    if (curChip) { curChip.scrollIntoView({ block: "center", behavior: "smooth" }); curChip.classList.add("flash"); setTimeout(function () { curChip.classList.remove("flash"); }, 1600); }
    return;
  }
  if ((el = e.target.closest("[data-lesson]"))) { p = el.dataset.lesson.split(":"); startLesson(p[0], +p[1]); return; }
  if ((el = e.target.closest("[data-vtest]"))) {
    var sel = document.getElementById(el.dataset.vtest), lg = sel.getAttribute("data-lang");
    if (sel.value === "__ai__") { stopAll(); sayText(el.dataset.sample, el.dataset.vtest === "selEn" ? "en" : lg, el.dataset.vtest === "selEn" ? S.rate : 1); return; }
    stopAll();
    var tu = new SpeechSynthesisUtterance(el.dataset.sample), tv = bestVoice(lg, sel.value);
    tu.lang = lg; if (tv) tu.voice = tv; tu.rate = lg.indexOf("en") === 0 ? S.rate : 1;
    speechSynthesis.speak(tu); return;
  }
  if (e.target.closest("select")) return;
  if ((el = e.target.closest("[data-lang]"))) { S.lang = el.dataset.lang; save(); rerender(); return; }
  if ((el = e.target.closest("[data-set-theme]"))) { S.theme = el.dataset.setTheme; save(); applyTheme(); rerender(); return; }
  if ((el = e.target.closest("[data-rate]"))) { S.rate = parseFloat(el.dataset.rate); save(); rerender(); return; }
  if ((el = e.target.closest("[data-rec]"))) { S.rec = el.dataset.rec === "1"; save(); rerender(); return; }
  if ((el = e.target.closest("[data-voice]"))) { S.voice = el.dataset.voice; save(); rerender(); return; }

  if (e.target.closest("[data-prev]")) { if (lessonState.step > 0) lessonState.step--; stopAll(); renderLesson(); return; }
  if (e.target.closest("[data-next]")) { lessonState.step++; stopAll(); renderLesson(); return; }
  if (e.target.closest("[data-finish]")) { finishLesson(); return; }
  if ((el = e.target.closest("[data-playall]"))) { sayList(Array.prototype.slice.call(document.querySelectorAll("#" + el.dataset.playall + " [data-say]"))); return; }
  if ((el = e.target.closest("[data-hidetr]"))) {
    var on = document.body.classList.toggle("hide-tr"); el.classList.toggle("on", on);
    document.querySelectorAll(".t.show").forEach(function (x) { x.classList.remove("show"); }); return;
  }
  if ((el = e.target.closest("[data-reveal]"))) {
    lessonState.revealed = true;
    var line = lessonFull().dialogue.filter(function (l) { return l.you; })[0];
    renderLesson();
    var last = document.querySelectorAll("#dlg [data-say]");
    for (var i = 0; i < last.length; i++) if (last[i].dataset.say === line.en) speak(line.en, last[i]);
    return;
  }
  if ((el = e.target.closest(".t")) && document.body.classList.contains("hide-tr") && lessonState) { el.classList.toggle("show"); return; }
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
  if (e.target.closest("[data-reveal-card]")) { reviewState.revealed = true; renderCard(); return; }
  if ((el = e.target.closest("[data-grade]"))) { grade(el.dataset.grade === "1"); return; }
  if ((el = e.target.closest("[data-say]"))) { speak(el.dataset.say, el); return; }
});
function filterMap(q) {
  q = (q || "").trim().toLowerCase();
  var any = false;
  document.querySelectorAll(".chip[data-search]").forEach(function (ch) {
    var show = !q || ch.dataset.search.indexOf(q) >= 0;
    ch.hidden = !show; if (show) any = true;
  });
  document.querySelectorAll(".grp").forEach(function (g) {
    g.hidden = !g.querySelector(".chip:not([hidden])");
  });
  document.querySelectorAll(".chap").forEach(function (h) {
    var show = false, el = h.nextElementSibling;
    while (el && !el.classList.contains("chap")) {
      if (el.querySelector && el.querySelector(".chip:not([hidden])")) { show = true; break; }
      el = el.nextElementSibling;
    }
    h.hidden = !show;
  });
  var none = document.getElementById("mapNone");
  if (none) none.hidden = any;
}
document.addEventListener("input", function (e) {
  if (e.target.id === "mapSearch") filterMap(e.target.value);
});
document.addEventListener("keydown", function (e) {
  if (player) {
    if (e.key === "Escape") { closePlayer(); e.preventDefault(); return; }
    if (e.key === " ") { playerCmd("toggle"); e.preventDefault(); return; }
    if (e.key === "ArrowRight") { playerCmd("next"); return; }
    if (e.key === "ArrowLeft") { playerCmd("prev"); return; }
  }
  if ((e.key === "Enter" || e.key === " ") && e.target.matches && e.target.matches(".ex,.bub,.cite-say")) { e.preventDefault(); e.target.click(); }
});

applyTheme();
go(S.tab === "settings" ? "today" : (S.tab || "today"));
if ("serviceWorker" in navigator) window.addEventListener("load", function () { navigator.serviceWorker.register("sw.js").catch(function () {}); });
})();
