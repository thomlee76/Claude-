#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Записывает пояснения к видео глав (корейский) нейросетевым голосом Supertonic 2.

Supertonic 2 (Supertone Inc.) — открытая модель, работает локально на CPU, бесплатно.
Код вывода ниже — сокращённый перенос py/helper.py из github.com/supertone-inc/supertonic
(MIT License, © Supertone Inc.); веса модели — лицензия OpenRAIL-M.

Подготовка (один раз), модель ~265 МБ — НЕ кладём в репозиторий:
    pip install onnxruntime numpy soundfile
    # в <model-dir>/onnx:  duration_predictor.onnx text_encoder.onnx vector_estimator.onnx
    #                      vocoder.onnx tts.json unicode_indexer.json
    # в <model-dir>/voice_styles: F1.json … M5.json
    # из https://huggingface.co/Supertone/supertonic-2

Проба голоса:
    python3 -I tools/make-narration.py --model-dir DIR --voice F1 --sample "문장" --out /tmp/x.mp3
Вся озвучка (тексты берёт у `node tools/audio-texts.js ko`):
    python3 -I tools/make-narration.py --model-dir DIR --voice F1

Результат: docs/english/audio/ko/<id>.mp3 и window.AUDIO_KO в docs/english/duo/audio-ids-ko.js.
id — FNV-1a от исходного текста (как audioId() в docs/english/duo/app.js); перед синтезом
текст приводится к «произносимому» виду функцией spoken().
"""
import argparse, json, os, re, subprocess, sys, time
from unicodedata import normalize

import numpy as np
import onnxruntime as ort
import soundfile as sf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# ---------- перенос helper.py (MIT, Supertone Inc.) ----------
def preprocess(text, lang):
    text = normalize("NFKD", text)
    for k, v in {"–": "-", "‑": "-", "—": "-", "_": " ", "“": '"', "”": '"', "‘": "'",
                 "’": "'", "´": "'", "`": "'", "[": " ", "]": " ", "|": " ", "/": " ", "#": " ",
                 "→": " ", "←": " "}.items():
        text = text.replace(k, v)
    for p in (r" ,", r" \.", r" !", r" \?", r" ;", r" :", r" '"):
        text = re.sub(p, p[-1], text)
    text = re.sub(r"\s+", " ", text).strip()
    if not re.search(r"[.!?;:,'\"')\]}…。」』】〉》›»]$", text):
        text += "."
    return "<%s>%s</%s>" % (lang, text, lang)


def length_to_mask(lengths):
    ids = np.arange(0, lengths.max())
    return (ids < np.expand_dims(lengths, axis=1)).astype(np.float32).reshape(-1, 1, lengths.max())


class TTS:
    def __init__(self, onnx_dir):
        opts, prov = ort.SessionOptions(), ["CPUExecutionProvider"]
        load = lambda n: ort.InferenceSession(os.path.join(onnx_dir, n), sess_options=opts, providers=prov)
        self.dp, self.enc = load("duration_predictor.onnx"), load("text_encoder.onnx")
        self.est, self.voc = load("vector_estimator.onnx"), load("vocoder.onnx")
        cfg = json.load(open(os.path.join(onnx_dir, "tts.json")))
        self.indexer = json.load(open(os.path.join(onnx_dir, "unicode_indexer.json")))
        self.sr = cfg["ae"]["sample_rate"]
        self.base = cfg["ae"]["base_chunk_size"]
        self.ccf = cfg["ttl"]["chunk_compress_factor"]
        self.ldim = cfg["ttl"]["latent_dim"]

    def infer(self, text, lang, style, steps, speed):
        ttl, dp = style
        t = preprocess(text, lang)
        ids = np.array([[self.indexer[ord(c)] for c in t]], dtype=np.int64)
        mask = length_to_mask(np.array([len(t)], dtype=np.int64))
        dur, *_ = self.dp.run(None, {"text_ids": ids, "style_dp": dp, "text_mask": mask})
        dur = dur / speed
        emb, *_ = self.enc.run(None, {"text_ids": ids, "style_ttl": ttl, "text_mask": mask})
        wav_len = (dur * self.sr).astype(np.int64)
        chunk = self.base * self.ccf
        latent_len = int((dur.max() * self.sr + chunk - 1) / chunk)
        xt = np.random.randn(1, self.ldim * self.ccf, latent_len).astype(np.float32)
        lmask = length_to_mask((wav_len + chunk - 1) // chunk)
        xt = xt * lmask
        total = np.array([steps], dtype=np.float32)
        for step in range(steps):
            xt, *_ = self.est.run(None, {"noisy_latent": xt, "text_emb": emb, "style_ttl": ttl, "text_mask": mask,
                                         "latent_mask": lmask, "current_step": np.array([step], dtype=np.float32),
                                         "total_step": total})
        wav, *_ = self.voc.run(None, {"latent": xt})
        return wav[0, : int(self.sr * float(dur[0]))]

    def say(self, text, lang, style, steps=8, speed=1.0):
        parts, cur = [], ""
        for s in re.split(r"(?<=[.!?])\s+", text.strip()):
            if len(cur) + len(s) + 1 <= 110:
                cur += (" " if cur else "") + s
            else:
                if cur:
                    parts.append(cur)
                cur = s
        if cur:
            parts.append(cur)
        out = []
        for i, p in enumerate(parts):
            if i:
                out.append(np.zeros(int(0.3 * self.sr), dtype=np.float32))
            out.append(self.infer(p, lang, style, steps, speed))
        return np.concatenate(out)


def load_style(path):
    j = json.load(open(path))
    a = lambda k: np.array(j[k]["data"], dtype=np.float32).reshape(1, j[k]["dims"][1], j[k]["dims"][2])
    return a("style_ttl"), a("style_dp")


# ---------- наше ----------
def spoken(text):
    """Текст с экрана → то, что надо произнести: без «~», «+», скобок-пометок и т.п."""
    t = text
    t = t.replace("…", " ").replace("~", " ").replace("+", ", ")
    t = re.sub(r"[‘’'\"“”«»]", "", t)
    t = re.sub(r"\(([^)]*)\)", r", \1,", t)
    t = t.replace("p.p.", "past participle").replace("=", ", 즉 ")
    t = re.sub(r"\s+", " ", t)
    t = re.sub(r"\s+([,.!?])", r"\1", t)
    t = re.sub(r",\s*,", ",", t).strip(" ,")
    return t


def audio_id(text):
    h = 0x811c9dc5
    data = text.strip().encode("utf-16-le")
    for i in range(0, len(data), 2):
        h ^= data[i] | (data[i + 1] << 8)
        h = (h * 0x01000193) & 0xffffffff
    return "%08x" % h


def to_mp3(wav, sr, path):
    tmp = path + ".wav"
    sf.write(tmp, wav, sr)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-ac", "1", "-b:a", "48k", path], check=True)
    os.remove(tmp)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model-dir", required=True)
    ap.add_argument("--voice", default="F1")
    ap.add_argument("--lang", default="ko")
    ap.add_argument("--speed", type=float, default=1.0)
    ap.add_argument("--sample")
    ap.add_argument("--out")
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    np.random.seed(7)
    tts = TTS(os.path.join(a.model_dir, "onnx"))
    style = load_style(os.path.join(a.model_dir, "voice_styles", a.voice + ".json"))

    if a.sample:
        t0 = time.time()
        wav = tts.say(spoken(a.sample), a.lang, style, speed=a.speed)
        to_mp3(wav, tts.sr, a.out)
        print("%s: %.1f с синтеза, %.1f с звука → %s" % (a.voice, time.time() - t0, len(wav) / tts.sr, a.out))
        return

    out_dir = os.path.join(ROOT, "docs/english/audio", a.lang)
    os.makedirs(out_dir, exist_ok=True)
    texts = json.loads(subprocess.check_output(["node", os.path.join(ROOT, "tools/audio-texts.js"), a.lang]))
    todo = [(audio_id(t), t) for t in texts]
    todo = [(i, t) for i, t in todo if not os.path.exists(os.path.join(out_dir, i + ".mp3"))]
    if a.limit:
        todo = todo[: a.limit]
    print("фраз всего %d, записать %d" % (len(texts), len(todo)), flush=True)
    t0 = time.time()

    def write_ids():
        ids = sorted(f[:-4] for f in os.listdir(out_dir) if f.endswith(".mp3"))
        js = ("/* Автогенерируемый файл (tools/make-narration.py): какие пояснения озвучены голосом "
              "Supertonic — docs/english/audio/%s/<id>.mp3 */\nwindow.AUDIO_%s = \"%s\";\n" % (a.lang, a.lang.upper(), " ".join(ids)))
        open(os.path.join(ROOT, "docs/english/duo/audio-ids-%s.js" % a.lang), "w").write(js)
        return len(ids)

    for n, (i, t) in enumerate(todo, 1):
        try:
            to_mp3(tts.say(spoken(t), a.lang, style, speed=a.speed), tts.sr, os.path.join(out_dir, i + ".mp3"))
        except Exception as e:   # например, символ вне словаря модели — эту фразу оставим голосу iPhone
            print("пропуск %s: %s (%s)" % (i, t[:40], e), flush=True)
        if n % 100 == 0 or n == len(todo):
            el = time.time() - t0
            print("%d/%d  %.0f с, осталось ~%.0f мин" % (n, len(todo), el, el / n * (len(todo) - n) / 60), flush=True)
            write_ids()
    print("готово: %d файлов в docs/english/audio/%s" % (write_ids(), a.lang))


if __name__ == "__main__":
    main()
