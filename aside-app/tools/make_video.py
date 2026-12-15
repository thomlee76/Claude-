"""Render one lesson video (MP4, 720x960) from four cropped panels.

usage: python3 make_video.py <lessons.json> <panel_dir> <font_dir> <out_dir> [lesson ids...]
Panels are expected as <panel_dir>/L01-1.png ... L01-4.png.
"""
import json, math, subprocess, sys, os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 720, 960, 24
CORAL, MINT, GOLD, INK, CREAM = (255, 122, 89), (60, 207, 180), (242, 184, 75), (34, 28, 26), (251, 244, 234)
INTRO, SCENE, OUTRO, XF = 3.0, 5.2, 2.6, 0.45

lessons_path, panel_dir, font_dir, out_dir = sys.argv[1:5]
only = set(int(x) for x in sys.argv[5:])
data = json.load(open(lessons_path, encoding='utf-8'))

def font(weight, size):
    return ImageFont.truetype(os.path.join(font_dir, f'Pretendard-{weight}.otf'), size)

F_TITLE, F_SUB, F_CAP, F_CHIP, F_ADDR, F_BIG = font('ExtraBold', 54), font('Medium', 28), font('Bold', 40), font('Bold', 24), font('SemiBold', 22), font('Black', 64)

def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)

def wrap(draw, text, f, maxw):
    words, lines, cur = text.split(' '), [], ''
    for w in words:
        test = (cur + ' ' + w).strip()
        if draw.textlength(test, font=f) <= maxw:
            cur = test
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def kenburns(img, t, mode):
    """Return a WxH crop of img following a slow zoom/pan path, t in 0..1."""
    iw, ih = img.size
    base = max(W / iw, H / ih)
    z0, z1 = (1.0, 1.13) if mode % 2 == 0 else (1.13, 1.0)
    z = base * (z0 + (z1 - z0) * ease(t))
    cw, ch = W / z, H / z
    span_x = iw - cw
    px = [0.2, 0.8, 0.5, 0.35][mode % 4]
    qx = [0.65, 0.3, 0.5, 0.6][mode % 4]
    cx = span_x * (px + (qx - px) * ease(t))
    cy = (ih - ch) * 0.45
    return img.crop((int(cx), int(cy), int(cx + cw), int(cy + ch))).resize((W, H), Image.BICUBIC)

def gradient_bottom(h0):
    g = Image.new('L', (1, H), 0)
    for y in range(H):
        g.putpixel((0, y), int(235 * ease((y - h0) / (H - h0))) if y > h0 else 0)
    return g.resize((W, H))

GRAD = gradient_bottom(520)
GRAD_TOP = Image.linear_gradient('L').rotate(180).resize((W, 170)).point(lambda v: int(v * 0.55))

def bokeh_layer(seed, t):
    rnd = random.Random(seed)
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for i in range(16):
        c = [CORAL, MINT, GOLD][i % 3]
        x = rnd.uniform(0, W) + math.sin(t * 1.3 + i) * 18
        y = (rnd.uniform(0, H) - t * rnd.uniform(25, 60)) % H
        r = rnd.uniform(3, 9)
        a = int(90 + 70 * math.sin(t * 2 + i))
        d.ellipse((x - r, y - r, x + r, y + r), fill=c + (max(0, a),))
    return layer.filter(ImageFilter.GaussianBlur(1.2))

def addr_bar(frame, text, shown_chars, alpha=255):
    d = ImageDraw.Draw(frame, 'RGBA')
    x0, y0, x1, y1 = 40, 34, W - 40, 82
    d.rounded_rectangle((x0, y0, x1, y1), 24, fill=(255, 255, 255, int(alpha * 0.86)))
    for i, c in enumerate([CORAL, GOLD, MINT]):
        d.ellipse((x0 + 20 + i * 20, y0 + 18, x0 + 32 + i * 20, y0 + 30), fill=c + (alpha,))
    d.text((x0 + 92, y0 + 11), text[:shown_chars], font=F_ADDR, fill=INK + (alpha,))
    if shown_chars < len(text) or int(shown_chars * 3) % 2 == 0:
        tw = d.textlength(text[:shown_chars], font=F_ADDR)
        d.rectangle((x0 + 94 + tw, y0 + 13, x0 + 96 + tw, y0 + 37), fill=CORAL + (alpha,))

def scene_frame(panel, idx, t_local, dur, lesson, caption):
    t = t_local / dur
    fr = kenburns(panel, t, idx).convert('RGBA')
    fr.alpha_composite(bokeh_layer(lesson['id'] * 10 + idx, t_local))
    dark = Image.new('RGBA', (W, H), (20, 14, 12, 255))
    fr = Image.composite(dark, fr, GRAD)
    fr.paste((20, 14, 12), (0, 0, W, 170), GRAD_TOP)
    addr_bar(fr, f"aside://lesson/{lesson['id']:02d}", 99)
    d = ImageDraw.Draw(fr, 'RGBA')
    color = CORAL if idx % 2 == 0 else MINT
    chip = f"{idx + 1} / 4"
    a = ease(t_local / 0.5)
    d.rounded_rectangle((48, 690, 48 + 92, 728), 19, fill=color + (int(255 * a),))
    d.text((48 + 46, 709), chip, font=F_CHIP, fill=(255, 255, 255, int(255 * a)), anchor='mm')
    lines = wrap(d, caption, F_CAP, W - 96)
    total = sum(len(l) for l in lines)
    shown = int(total * ease((t_local - 0.25) / 1.4))
    y = 748
    for l in lines:
        part = l[:max(0, shown)]
        shown -= len(l)
        d.text((48, y), part, font=F_CAP, fill=(255, 255, 255, 255))
        y += 54
    # progress bar
    d.rounded_rectangle((48, H - 44, W - 48, H - 38), 3, fill=(255, 255, 255, 60))
    d.rounded_rectangle((48, H - 44, 48 + (W - 96) * min(1, t), H - 38), 3, fill=color + (230,))
    return fr.convert('RGB')

def intro_frame(panel, t_local, lesson):
    t = t_local / INTRO
    bg = kenburns(panel, t * 0.3, 0).filter(ImageFilter.GaussianBlur(14)).convert('RGBA')
    bg.alpha_composite(Image.new('RGBA', (W, H), (24, 16, 14, 150)))
    bg.alpha_composite(bokeh_layer(lesson['id'], t_local))
    addr = f"aside://lesson/{lesson['id']:02d}"
    addr_bar(bg, addr, int(len(addr) * ease(t_local / 1.1)))
    d = ImageDraw.Draw(bg, 'RGBA')
    a = int(255 * ease((t_local - 0.5) / 0.6))
    rise = int(30 * (1 - ease((t_local - 0.5) / 0.7)))
    tag = f"TAB {lesson['id']:02d}  ·  {lesson['tab']}"
    tw = d.textlength(tag, font=F_CHIP)
    d.rounded_rectangle((48, 360 + rise, 48 + tw + 36, 400 + rise), 20, fill=CORAL + (a,))
    d.text((66, 380 + rise), tag, font=F_CHIP, fill=(255, 255, 255, a), anchor='lm')
    y = 430 + rise
    for l in wrap(d, lesson['title'], F_TITLE, W - 96):
        d.text((48, y), l, font=F_TITLE, fill=(255, 255, 255, a)); y += 66
    a2 = int(255 * ease((t_local - 1.0) / 0.6))
    y += 10
    for l in wrap(d, lesson['sub'], F_SUB, W - 96):
        d.text((48, y), l, font=F_SUB, fill=(255, 236, 220, a2)); y += 40
    # two sprite dots
    for i, c in enumerate([CORAL, MINT]):
        bx = 70 + i * 46 + math.sin(t_local * 3 + i) * 4
        by = 290 + math.cos(t_local * 3 + i) * 6
        d.ellipse((bx - 16, by - 16, bx + 16, by + 16), fill=c + (a,))
        d.ellipse((bx - 6, by - 5, bx - 1, by), fill=(255, 255, 255, a)); d.ellipse((bx + 2, by - 5, bx + 7, by), fill=(255, 255, 255, a))
    return bg.convert('RGB')

def outro_frame(panel, t_local, lesson):
    t = t_local / OUTRO
    fr = kenburns(panel, 1.0, 3).convert('RGBA')
    fr.alpha_composite(Image.new('RGBA', (W, H), (24, 16, 14, int(170 * ease(t * 2)))))
    d = ImageDraw.Draw(fr, 'RGBA')
    a = int(255 * ease((t_local - 0.2) / 0.6))
    s = 0.6 + 0.4 * ease((t_local - 0.2) / 0.5)
    r = int(70 * s)
    cx, cy = W // 2, 400
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=MINT + (a,))
    d.line([(cx - 30 * s, cy + 2 * s), (cx - 8 * s, cy + 24 * s), (cx + 34 * s, cy - 22 * s)], fill=(255, 255, 255, a), width=int(12 * s), joint='curve')
    d.text((cx, 520), "직접 해 보고 탭을 고정하세요", font=F_CAP, fill=(255, 255, 255, a), anchor='mm')
    d.text((cx, 576), "옆자리 AI · Aside × Claude × ChatGPT", font=F_SUB, fill=(255, 230, 210, a), anchor='mm')
    return fr.convert('RGB')

def render(lesson):
    n = lesson['id']
    panels = []
    for i in range(1, 5):
        p = Image.open(os.path.join(panel_dir, f'L{n:02d}-{i}.png')).convert('RGB')
        p.thumbnail((1300, 1300), Image.LANCZOS)
        panels.append(p)
    segs = [('intro', INTRO, None)] + [('scene', SCENE, i) for i in range(4)] + [('outro', OUTRO, None)]
    total = sum(s[1] for s in segs) - XF * (len(segs) - 1)
    starts, acc = [], 0.0
    for s in segs:
        starts.append(acc); acc += s[1] - XF
    out = os.path.join(out_dir, f'L{n:02d}.mp4')
    proc = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                             '-c:v', 'libx264', '-preset', 'slow', '-crf', '27', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    def seg_frame(k, tl):
        kind, dur, idx = segs[k]
        if kind == 'intro': return intro_frame(panels[0], tl, lesson)
        if kind == 'outro': return outro_frame(panels[3], tl, lesson)
        return scene_frame(panels[idx], idx, tl, dur, lesson, lesson['captions'][idx])
    nframes = int(total * FPS)
    poster = None
    for f in range(nframes):
        t = f / FPS
        active = [k for k in range(len(segs)) if starts[k] <= t < starts[k] + segs[k][1]]
        k = active[-1]
        img = seg_frame(k, t - starts[k])
        if len(active) > 1 and t - starts[k] < XF:
            prev = seg_frame(active[0], t - starts[active[0]])
            img = Image.blend(prev, img, ease((t - starts[k]) / XF))
        if f == int(2.4 * FPS): poster = img
        proc.stdin.write(img.tobytes())
    proc.stdin.close(); proc.wait()
    poster.save(os.path.join(out_dir, f'L{n:02d}.jpg'), quality=78)
    print(out, f'{total:.1f}s', os.path.getsize(out) // 1024, 'KB', flush=True)

os.makedirs(out_dir, exist_ok=True)
for L in data['lessons']:
    if not only or L['id'] in only:
        render(L)
