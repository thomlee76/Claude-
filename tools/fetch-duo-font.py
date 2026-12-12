#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Скачивает подмножество Black Han Sans для docs/english/duo/ (заголовки стиля A).

Берёт все корейские слоги из строк интерфейса (docs/english/duo/app.js), оглавления
빨모쌤 (content/expr/toc.json: переводы выражений и главы) и названий глав
기본 동사 (content/days.json). Запускать после изменения этих файлов.
Пишет docs/english/duo/fonts/BlackHanSans-subset.woff2 и docs/english/duo/fonts/bhs.css.
"""
import os, re, ssl, urllib.request, urllib.parse, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, 'docs/english/duo/app.js'), encoding='utf-8').read()
src += open(os.path.join(ROOT, 'content/expr/toc.json'), encoding='utf-8').read()
src += json.dumps(json.load(open(os.path.join(ROOT, 'content/days.json'), encoding='utf-8'))['chapters'], ensure_ascii=False)
chars = ''.join(sorted(set(re.findall(r'[가-힣]', src)))) + '0123456789~.,!?()·/%-'
print('слогов:', len(chars) - 21)

ctx = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt") if os.path.exists("/root/.ccr/ca-bundle.crt") else ssl.create_default_context()
proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
hs = [urllib.request.HTTPSHandler(context=ctx)]
if proxy:
    hs.insert(0, urllib.request.ProxyHandler({"https": proxy, "http": proxy}))
op = urllib.request.build_opener(*hs)
op.addheaders = [("User-Agent", "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36")]
css = op.open("https://fonts.googleapis.com/css2?family=Black+Han+Sans&display=swap&text=" + urllib.parse.quote(chars), timeout=60).read().decode()
url = re.search(r"url\((https://[^)]+)\)", css).group(1)
out = os.path.join(ROOT, 'docs/english/duo/fonts')
os.makedirs(out, exist_ok=True)
data = op.open(url, timeout=60).read()
open(os.path.join(out, 'BlackHanSans-subset.woff2'), 'wb').write(data)
open(os.path.join(out, 'bhs.css'), 'w', encoding='utf-8').write(
    "/* Black Han Sans — подмножество для заголовков (tools/fetch-duo-font.py) */\n"
    "@font-face{font-family:'Black Han Sans';font-style:normal;font-weight:400;font-display:swap;"
    "src:url(BlackHanSans-subset.woff2) format('woff2')}\n")
print('docs/english/duo/fonts/BlackHanSans-subset.woff2 — %d КБ' % (len(data) // 1024))
