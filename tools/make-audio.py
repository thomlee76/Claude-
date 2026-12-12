#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Записывает английскую озвучку для «동사 × 표현 100» нейросетевым голосом Kokoro.

Kokoro-82M — открытая модель (Apache-2.0), работает локально на CPU, бесплатно.
Голос по умолчанию af_heart (американский женский).

Подготовка (один раз):
    pip install kokoro-onnx soundfile
    # модель и голоса (~350 МБ) — НЕ кладём в репозиторий:
    curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
    curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin

Запуск:
    python3 tools/make-audio.py --model-dir <папка с моделью> [--voice af_heart] [--limit N]

Результат:
    docs/english/audio/en/<id>.mp3   — по файлу на фразу (mono 48 kbit/s)
    docs/english/duo/audio-ids.js    — window.AUDIO_EN = "id id id…" (какие фразы озвучены)
id = FNV-1a 32 бит от текста (UTF-16), как audioId() в docs/english/duo/app.js.
Уже записанные файлы пропускаются, так что скрипт можно перезапускать.
"""
import argparse, json, os, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'docs/english/audio/en')


def audio_id(text):
    h = 0x811c9dc5
    data = text.strip().encode('utf-16-le')
    for i in range(0, len(data), 2):
        h ^= data[i] | (data[i + 1] << 8)
        h = (h * 0x01000193) & 0xffffffff
    return '%08x' % h


def write_ids():
    ids = sorted(f[:-4] for f in os.listdir(OUT) if f.endswith('.mp3'))
    js = ('/* Автогенерируемый файл (tools/make-audio.py): какие английские фразы озвучены '
          'голосом Kokoro — docs/english/audio/en/<id>.mp3 */\nwindow.AUDIO_EN = "' + ' '.join(ids) + '";\n')
    open(os.path.join(ROOT, 'docs/english/duo/audio-ids.js'), 'w').write(js)
    return len(ids)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--model-dir', required=True)
    ap.add_argument('--voice', default='af_heart')
    ap.add_argument('--limit', type=int, default=0)
    a = ap.parse_args()

    import soundfile as sf
    from kokoro_onnx import Kokoro
    k = Kokoro(os.path.join(a.model_dir, 'kokoro-v1.0.onnx'), os.path.join(a.model_dir, 'voices-v1.0.bin'))

    texts = json.loads(subprocess.check_output(['node', os.path.join(ROOT, 'tools/audio-texts.js')]))
    os.makedirs(OUT, exist_ok=True)
    seen, todo = {}, []
    for t in texts:
        i = audio_id(t)
        if i in seen and seen[i] != t:
            sys.exit('Коллизия id %s: "%s" / "%s"' % (i, seen[i], t))
        seen[i] = t
        if not os.path.exists(os.path.join(OUT, i + '.mp3')):
            todo.append((i, t))
    if a.limit:
        todo = todo[:a.limit]
    print('фраз всего %d, записать %d' % (len(texts), len(todo)), flush=True)
    t0 = time.time()
    tmp = os.path.join(OUT, '_tmp.wav')
    for n, (i, t) in enumerate(todo, 1):
        samples, sr = k.create(t, voice=a.voice, speed=1.0, lang='en-us')
        sf.write(tmp, samples, sr)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-ac', '1', '-b:a', '48k',
                        os.path.join(OUT, i + '.mp3')], check=True)
        if n % 100 == 0 or n == len(todo):
            el = time.time() - t0
            print('%d/%d  %.0f с, осталось ~%.0f мин' % (n, len(todo), el, el / n * (len(todo) - n) / 60), flush=True)
            write_ids()
    if os.path.exists(tmp):
        os.remove(tmp)
    print('готово: %d файлов в docs/english/audio/en' % write_ids())


if __name__ == '__main__':
    main()
