#!/usr/bin/env node
/* Собирает все английские фразы, которые произносит приложение «동사 × 표현 100»
   (docs/duo): примеры, диалоги, ключевые фразы, ответы тестов, выражения для видео.
   Печатает JSON-массив уникальных строк — его читает tools/make-audio.py.

     node tools/audio-texts.js > /tmp/texts.json
*/
const path = require("path");
const ROOT = path.join(__dirname, "..");
global.window = {};
require(path.join(ROOT, "docs/data.js"));
require(path.join(ROOT, "docs/duo/expr-data.js"));
const W = global.window;

// то же, что speakable() в docs/duo/app.js — как выражение читается в видео главы
function speakable(p) {
  return p.replace(/p\.p\./g, "past participle").replace(/~|\.\.\./g, " ").replace(/-(ed|er|ing)\b/g, "$1")
    .replace(/[()]/g, "").replace(/\//g, " or ").replace(/\s+/g, " ").trim();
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
