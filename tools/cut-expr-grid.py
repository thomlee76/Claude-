#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Режет сетку 2×2 из Recraft на картинки уроков 기초표현.

    python3 tools/cut-expr-grid.py brief/expr-grids/grid-01.img 1 2 3 4

Порядок: левый верхний, правый верхний, левый нижний, правый нижний.
Ищет светлые «канавки» между панелями (если есть), срезает их и пишет
docs/duo/img/e-001.jpg … (JPEG, ширина ≤ 960). Пропорции панели сохраняются:
Recraft иногда отдаёт сетку квадратом — кадрирует уже CSS (object-fit).
"""
from PIL import Image
import numpy as np, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'docs/duo/img')


def split_at(profile, lo, hi):
    """Позиция разделителя: самая светлая полоса около середины, иначе середина."""
    seg = profile[lo:hi]
    i = int(np.argmax(seg))
    return lo + i if seg[i] > 235 else (lo + hi) // 2


def trim(tile):
    """Срезает светлые полосы-канавки по краям панели."""
    a = np.asarray(tile.convert('L')).astype(int)
    t, b, l, r = 0, a.shape[0], 0, a.shape[1]
    while t < b - 1 and a[t].mean() > 235: t += 1
    while b > t + 1 and a[b - 1].mean() > 235: b -= 1
    while l < r - 1 and a[:, l].mean() > 235: l += 1
    while r > l + 1 and a[:, r - 1].mean() > 235: r -= 1
    return tile.crop((l, t, r, b))


def to32(tile):
    w, h = tile.size
    if w > 960:
        tile = tile.resize((960, round(h * 960 / w)), Image.LANCZOS)
    return tile


def main(path, days):
    im = Image.open(path).convert('RGB')
    W, H = im.size
    g = np.asarray(im.convert('L')).astype(int)
    x = split_at(g.mean(axis=0), int(W * .45), int(W * .55))
    y = split_at(g.mean(axis=1), int(H * .45), int(H * .55))
    boxes = [(0, 0, x, y), (x, 0, W, y), (0, y, x, H), (x, y, W, H)]
    os.makedirs(OUT, exist_ok=True)
    for d, box in zip(days, boxes):
        tile = to32(trim(im.crop(box)))
        name = os.path.join(OUT, 'e-%03d.jpg' % d)
        tile.save(name, quality=86, optimize=True, progressive=True)
        print(name, tile.size)


if __name__ == '__main__':
    main(sys.argv[1], [int(a) for a in sys.argv[2:6]])
