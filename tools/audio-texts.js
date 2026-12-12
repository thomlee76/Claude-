#!/usr/bin/env node
/* Собирает все английские фразы, которые произносит приложение «동사 × 표현 100»
   (docs/english/duo): примеры, диалоги, ключевые фразы, ответы тестов, выражения для видео.
   Печатает JSON-массив уникальных строк — его читает tools/make-audio.py.

     node tools/audio-texts.js > /tmp/texts.json
*/
const path = require("path");
const ROOT = path.join(__dirname, "..");
global.window = {};
require(path.join(ROOT, "docs/english/data.js"));
require(path.join(ROOT, "docs/english/duo/expr-data.js"));
const W = global.window;

// то же, что speakable() в docs/english/duo/app.js — как выражение читается в видео главы
function speakable(p) {
  return p.replace(/p\.p\./g, "past participle").replace(/~|\.\.\./g, " ").replace(/-(ed|er|ing)\b/g, "$1")
    .replace(/[()]/g, "").replace(/\//g, " or ").replace(/\s+/g, " ").trim();
}

// ---- режим «ko» / «ru»: пояснения, которые диктор произносит в видео глав ----
// Должно совпадать с buildChapterScript() в docs/english/duo/app.js.
const MODE = process.argv[2] || "en";
if (MODE === "ko" || MODE === "ru") {
  const ko = MODE === "ko", L = W.EXPR_LESSONS, set = new Set();
  const put = (s) => { if (s && s.trim()) set.add(s.trim()); };
  const t = (o) => (ko ? o.ko || o.ru : o.ru || o.ko);
  const first2 = (x) => (x || "").split(/(?<=[.!?。])\s+/).slice(0, 2).join(" ");
  const gloss = (d) => (ko ? d.ko : d.ru || d.ko).replace(/~/g, "…");
  for (let i = 1; i <= 8; i++) put(ko ? i + "번." : i + ".");
  for (let i = 1; i <= 3; i++) put(ko ? "예문 " + i + "." : "Пример " + i + ".");
  put(ko ? "마지막으로 복습 퀴즈! 우리말을 듣고 영어로 말해 보세요." : "Напоследок — мини-повторение. Услышите перевод — скажите по-английски.");
  Object.keys(W.EXPR_CHAPTERS).forEach((k) => {
    const ch = W.EXPR_CHAPTERS[k], days = W.EXPR_DAYS.filter((d) => d.day >= ch.from && d.day <= ch.to);
    put(ko ? "챕터 " + k + ". " + ch.ko + "." : "Глава " + k + ". " + ch.ru + ".");
    put(ko ? "이번 챕터에서는 표현 " + days.length + "개를 배워요." : "В этой главе " + days.length + " выражений.");
    put(ko ? "챕터 " + k + " 끝! 이제 레슨에서 직접 말해 보세요." : "Глава " + k + " пройдена! Теперь потренируйтесь в уроках.");
    days.forEach((d) => {
      const f = L[d.day]; if (!f) return;
      put(gloss(d)); put(ko ? d.day + "일차." : "День " + d.day + ".");
      put(first2(t(f.meaning)));
      [f.examples[0], f.examples[1], (f.more || [])[0] || f.examples[2]].forEach((e) => put(ko ? e.ko : e.ru));
      const q = f.quiz.filter((x) => x.type === "pick")[0];
      if (q) { put(ko ? "확인 문제. " + (q.q_ko || q.q_ru) : "Проверка. " + q.q_ru); put(t(q.why)); }
      const r = (f.more || [])[1] || f.examples[0]; put(ko ? r.ko : r.ru);
    });
  });
  process.stdout.write(JSON.stringify([...set]));
  process.exit(0);
}

const out = new Set();
const add = (s) => { if (s && typeof s === "string" && /[A-Za-z]/.test(s)) out.add(s.trim()); };
function lesson(f) {
  if (!f) return;
  ["examples", "more", "dialogue"].forEach((k) => (f[k] || []).forEach((e) => add(e.en)));
  (f.quiz || []).forEach((q) => {
    if (q.type === "build") add(q.answer);
    if (q.type === "pick") (q.options || []).forEach((o) => { if (o.ok) add(o.en); });
  });
}
(W.DAYS || []).forEach((d) => add(d.en));
Object.values(W.LESSONS || {}).forEach(lesson);
(W.EXPR_DAYS || []).forEach((d) => add(speakable(d.pattern)));
Object.values(W.EXPR_LESSONS || {}).forEach(lesson);
process.stdout.write(JSON.stringify([...out]));
