#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Собирает docs/english/duo/expr-data.js — курс «빨모쌤의 영어회화 기초표현 100».

Источники:
  content/expr/toc.json         — оглавление книги (pattern, ko, page — цитата из книги)
  content/expr/src/lessons_*.py — уроки L[day] = {...}, написаны самостоятельно

Проверяет: 4 примера work (работа: экспорт медоборудования) + 4 примера life
(быт), 4 реплики диалога (ровно одна you=True), 3 notes, 2 задания
(build + pick), непустые key и переводы, нет повторов, ключевые слова урока
встречаются хотя бы в 7 из 8 примеров. В expr-data.js work уходит в
examples, life — в more (так их читает приложение).
"""
import glob, importlib, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'content/expr/src')
sys.path.insert(0, SRC)

toc = json.load(open(os.path.join(ROOT, 'content/expr/toc.json'), encoding='utf-8'))
days = {d['day']: d for d in toc['days']}

lessons, errors = {}, []
for path in sorted(glob.glob(os.path.join(SRC, 'lessons_*.py'))):
    mod = importlib.import_module(os.path.basename(path)[:-3])
    for day, body in mod.L.items():
        if day in lessons:
            errors.append('Day %d встречается дважды' % day)
        lessons[day] = body


def norm(t):
    return ''.join(ch for ch in t.lower() if ch.isalnum())


for day, b in sorted(lessons.items()):
    tag = 'Day %d' % day
    if day not in days:
        errors.append('%s: нет в оглавлении' % tag); continue
    for key, n in (('work', 4), ('life', 4), ('dialogue', 4), ('notes', 3), ('quiz', 2)):
        if len(b.get(key, [])) != n:
            errors.append('%s: %s — %d вместо %d' % (tag, key, len(b.get(key, [])), n))
    keys = b.get('key') or []
    if not keys or not all(isinstance(k, str) and k.strip() for k in keys):
        errors.append('%s: пустой key' % tag)
    for lang in ('ru', 'ko'):
        if not b.get('meaning', {}).get(lang):
            errors.append('%s: meaning.%s пустое' % (tag, lang))
    if sum(1 for d in b.get('dialogue', []) if d.get('you')) != 1:
        errors.append('%s: в диалоге должна быть ровно одна реплика ученика' % tag)
    seen = set()
    for item in b.get('work', []) + b.get('life', []) + b.get('dialogue', []):
        for lang in ('en', 'ru', 'ko'):
            if not item.get(lang):
                errors.append('%s: пустое поле %s в "%s"' % (tag, lang, item.get('en', '?')))
        k = norm(item.get('en', ''))
        if k in seen:
            errors.append('%s: повтор "%s"' % (tag, item.get('en')))
        seen.add(k)
    if keys:
        rx = re.compile('|'.join(re.escape(k) for k in keys), re.I)
        hits = sum(1 for e in b.get('work', []) + b.get('life', []) if rx.search(e['en']))
        if hits < 7:
            errors.append('%s: key %s встречается только в %d из 8 примеров' % (tag, keys, hits))
    types = sorted(q.get('type') for q in b.get('quiz', []))
    if types != ['build', 'pick']:
        errors.append('%s: нужно одно задание build и одно pick, есть %s' % (tag, types))
    for q in b.get('quiz', []):
        if q.get('type') == 'build':
            if any(w in q['extra'] for w in q['answer'].split()):
                errors.append('%s: лишнее слово теста совпадает с нужным' % tag)
        elif q.get('type') == 'pick':
            if sum(1 for o in q['options'] if o['ok']) != 1:
                errors.append('%s: у вопроса должен быть ровно один верный вариант' % tag)

if errors:
    days_arg = [int(a) for a in sys.argv[1:3]] if len(sys.argv) > 2 else None
    if days_arg:   # python3 tools/build-expr.py 21 40 — показать ошибки только этих уроков
        errors = [e for e in errors if not re.match(r'Day (\d+)', e) or days_arg[0] <= int(re.match(r'Day (\d+)', e).group(1)) <= days_arg[1]]
        print('ОШИБКИ (Day %d–%d):' % tuple(days_arg) if errors else 'Day %d–%d: ошибок нет' % tuple(days_arg))
        for e in errors:
            print('  ' + e)
        sys.exit(1 if errors else 0)
    print('ОШИБКИ:')
    for e in errors:
        print('  ' + e)
    sys.exit(1)

# картинки уроков (docs/english/duo/img/e-NNN.jpg, нарезка tools/cut-expr-grid.py)
for d in toc['days']:
    img = 'img/e-%03d.jpg' % d['day']
    if os.path.exists(os.path.join(ROOT, 'docs/english/duo', img)):
        d['image'] = img
    else:
        d.pop('image', None)

# приложение читает examples/more: работа → examples, быт → more
for b in lessons.values():
    b['examples'] = b.pop('work')
    b['more'] = b.pop('life')

out_dir = os.path.join(ROOT, 'docs/english/duo')
os.makedirs(out_dir, exist_ok=True)
js = ("/* Автогенерируемый файл — правьте content/expr/* и запускайте tools/build-expr.py */\n"
      "window.EXPR_BOOK=" + json.dumps(toc['book'], ensure_ascii=False) + ";\n"
      "window.EXPR_CHAPTERS=" + json.dumps(toc['chapters'], ensure_ascii=False) + ";\n"
      "window.EXPR_DAYS=" + json.dumps(toc['days'], ensure_ascii=False) + ";\n"
      "window.EXPR_LESSONS=" + json.dumps({str(k): v for k, v in sorted(lessons.items())}, ensure_ascii=False) + ";\n")
open(os.path.join(out_dir, 'expr-data.js'), 'w', encoding='utf-8').write(js)
missing = [d for d in range(1, 101) if d not in lessons]
print('docs/english/duo/expr-data.js — %d уроков из 100, %d с картинкой' % (len(lessons), sum(1 for d in toc['days'] if d.get('image'))) + ('' if not missing else ' (нет: %s)' % ', '.join(map(str, missing))))
