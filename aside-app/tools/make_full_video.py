"""옆자리 AI 전체 강의 영상(1920x1080) 렌더러.

usage: python3 make_full_video.py <app_dir> <panel_dir> <font_dir> <work_dir> [segment ids...]
  app_dir   : aside-app (content/lessons.json, content/fullvideo.json)
  panel_dir : 고해상도 그림 L01-1.png … X-4.png, F-1.png …
  work_dir  : full_audio.py 결과(nXX.wav, timing.json)가 있는 폴더. 구간 영상 vXX.mp4와 최종 full.mp4를 여기에 쓴다.
구간 번호를 주면 그 구간만 렌더(미리보기용), 없으면 전부 렌더 후 합친다.
"""
import json, os, subprocess, sys, math
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1920, 1080, 24
CREAM, INK, MUTED = (251, 244, 234), (34, 28, 26), (125, 112, 104)
CORAL, CORAL_S, MINT, MINT_S, GOLD, GOLD_S, WHITE = (255, 122, 89), (255, 227, 217), (47, 195, 168), (214, 245, 238), (242, 184, 75), (252, 235, 198), (255, 255, 255)
LEAD, TAIL, FADE = 0.5, 0.75, 0.3
IMG = 740; IX, IY = 100, 112         # 그림 카드
RX, RW = 960, 880                     # 오른쪽 정보 영역

app, panel_dir, font_dir, work = sys.argv[1:5]
only = [int(x) for x in sys.argv[5:]]
D = json.load(open(os.path.join(app, 'content/lessons.json'), encoding='utf-8'))
S = json.load(open(os.path.join(app, 'content/fullvideo.json'), encoding='utf-8'))
T = json.load(open(os.path.join(work, 'timing.json')))
LES = {l['id']: l for l in D['lessons']}
DUR = [LEAD + t['dur'] + (TAIL + 0.4 if s['kind'] == 'part' else TAIL) for s, t in zip(S, T)]
START = [sum(DUR[:i]) for i in range(len(DUR))]
TOTAL = sum(DUR)

_fc = {}
def F(w, size):
    k = (w, size)
    if k not in _fc: _fc[k] = ImageFont.truetype(os.path.join(font_dir, f'Pretendard-{w}.otf'), size)
    return _fc[k]

def ease(t):
    t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)

def wrap(text, f, maxw, d=ImageDraw.Draw(Image.new('L', (1, 1)))):
    lines, cur = [], ''
    for w in text.split(' '):
        test = (cur + ' ' + w).strip()
        if d.textlength(test, font=f) <= maxw: cur = test
        else:
            if cur: lines.append(cur)
            cur = w
            while d.textlength(cur, font=f) > maxw:      # 아주 긴 단어
                cut = len(cur) - 1
                while d.textlength(cur[:cut], font=f) > maxw: cut -= 1
                lines.append(cur[:cut]); cur = cur[cut:]
    if cur: lines.append(cur)
    return lines

def ellipsis(text, f, maxw, d=ImageDraw.Draw(Image.new('L', (1, 1)))):
    if d.textlength(text, font=f) <= maxw: return text
    while text and d.textlength(text + '…', font=f) > maxw: text = text[:-1]
    return text + '…'

def rmask(size, r):
    m = Image.new('L', size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), r, fill=255); return m

def shadow(base, box, r, off=14, blur=22, alpha=60):
    x0, y0, x1, y1 = box
    sh = Image.new('L', (x1 - x0 + 4 * blur, y1 - y0 + 4 * blur), 0)
    ImageDraw.Draw(sh).rounded_rectangle((2 * blur, 2 * blur, 2 * blur + x1 - x0, 2 * blur + y1 - y0), r, fill=alpha)
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    base.paste((120, 80, 60), (x0 - 2 * blur, y0 - 2 * blur + off), sh)

def background(seed):
    rng = np.random.default_rng(seed)
    bg = Image.new('RGB', (W, H), CREAM)
    blobs = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); d = ImageDraw.Draw(blobs)
    for col in (CORAL, MINT, GOLD):
        x, y, r = rng.integers(0, W // 4), rng.integers(0, H // 4), rng.integers(60, 120)
        d.ellipse((x - r, y - r, x + r, y + r), fill=col + (38,))
    blobs = blobs.filter(ImageFilter.GaussianBlur(40)).resize((W, H), Image.BILINEAR)
    bg.paste(blobs, (0, 0), blobs)
    return bg

def topbar(img, addr):
    d = ImageDraw.Draw(img)
    for i, c in enumerate((CORAL, GOLD, MINT)):
        d.ellipse((40 + i * 30, 30, 58 + i * 30, 48), fill=c)
    d.rounded_rectangle((150, 20, 1100, 58), 19, fill=WHITE)
    d.text((176, 39), addr, font=F('SemiBold', 22), fill=MUTED, anchor='lm')
    d.text((W - 48, 39), '옆자리 AI · 전체 강의', font=F('Bold', 22), fill=MUTED, anchor='rm')

def chip(d, x, y, text, fg, bg, size=24, w='Bold'):
    f = F(w, size); tw = d.textlength(text, font=f); h = size + 22
    d.rounded_rectangle((x, y, x + tw + 36, y + h), h // 2, fill=bg)
    d.text((x + 18, y + h / 2), text, font=f, fill=fg, anchor='lm')
    return x + tw + 36

def load_panel(name):
    p = os.path.join(panel_dir, name + '.png')
    if not os.path.exists(p): p = os.path.join(panel_dir, name + '.jpg')
    im = Image.open(p).convert('RGB'); s = min(im.size)
    im = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2))
    return im.resize((1100, 1100), Image.LANCZOS)

def kenburns(im, t, mode):
    z = [1.0, 1.12][mode % 2] + ([0.12, -0.12][mode % 2]) * ease(t)
    cw = 1100 / z * 0.92
    span = 1100 - cw
    px, qx = [(0.2, 0.75), (0.8, 0.3), (0.5, 0.5), (0.3, 0.65)][mode % 4]
    py, qy = [(0.4, 0.5), (0.5, 0.35), (0.3, 0.6), (0.55, 0.45)][mode % 4]
    e = ease(t)
    x = span * (px + (qx - px) * e); y = span * (py + (qy - py) * e)
    return im.crop((int(x), int(y), int(x + cw), int(y + cw))).resize((IMG, IMG), Image.BILINEAR)

MASK = rmask((IMG, IMG), 40)

# ---------- 오른쪽 정보 영역 ----------
def right_lesson(base, l):
    d = ImageDraw.Draw(base); y = 128
    x = chip(d, RX, y, f'TAB {l["id"]:02d} · {l["tab"]}', WHITE, CORAL, 26)
    chip(d, x + 12, y, l['plan'], (30, 142, 122), MINT_S, 24)
    if l.get('isNew'): chip(d, RX, y + 60, '안 써 본 기능', (150, 95, 10), GOLD_S, 22); y += 56
    y += 78
    for ln in wrap(l['title'], F('ExtraBold', 58), RW)[:2]:
        d.text((RX, y), ln, font=F('ExtraBold', 58), fill=INK); y += 72
    for ln in wrap(l['sub'], F('Medium', 28), RW)[:2]:
        d.text((RX, y + 4), ln, font=F('Medium', 28), fill=MUTED); y += 40
    return y + 30

def step_layer(i, st, state):
    """state: 0 = 지난 단계, 1 = 지금 단계"""
    sub = st.get('key') or st.get('path') or st.get('d') or ''
    h = 92 if sub else 64
    im = Image.new('RGBA', (RW, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if state == 1: d.rounded_rectangle((0, 0, RW - 1, h - 1), 22, fill=WHITE + (255,))
    col = CORAL if state == 1 else MINT
    d.ellipse((16, 14, 56, 54), fill=col)
    d.text((36, 34), str(i + 1) if state == 1 else '✓', font=F('Bold', 24), fill=WHITE, anchor='mm')
    d.text((74, 34), ellipsis(st['t'], F('Bold', 31), RW - 96), font=F('Bold', 31), fill=INK, anchor='lm')
    if sub:
        f = F('SemiBold', 22); txt = ellipsis(sub, f, RW - 120)
        tw = d.textlength(txt, font=f)
        d.rounded_rectangle((74, 58, 74 + tw + 24, 86), 10, fill=(CORAL_S if state == 1 else (238, 230, 220)) + (255,))
        d.text((86, 72), txt, font=f, fill=(150, 70, 45) if state == 1 else MUTED, anchor='lm')
    return im

def checklist_layer(text, desc, on):
    im = Image.new('RGBA', (RW, 70), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 4, 46, 50), 12, fill=MINT if on else (230, 222, 212))
    if on: d.text((23, 27), '✓', font=F('Bold', 28), fill=WHITE, anchor='mm')
    d.text((64, 16), text, font=F('Bold', 29), fill=INK, anchor='lm')
    d.text((64, 50), ellipsis(desc, F('Medium', 21), RW - 80), font=F('Medium', 21), fill=MUTED, anchor='lm')
    return im

# ---------- 자막 ----------
def subtitle_img(text):
    f = F('Bold', 38); lines = wrap(text, f, 1560)[:3]
    tw = max(ImageDraw.Draw(Image.new('L', (1, 1))).textlength(l, font=f) for l in lines)
    w, h = int(tw) + 80, 52 * len(lines) + 34
    im = Image.new('RGBA', (w + 60, h + 60), (0, 0, 0, 0))
    sh = Image.new('L', im.size, 0); ImageDraw.Draw(sh).rounded_rectangle((30, 38, 30 + w, 38 + h), 28, fill=70)
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    im.paste((60, 40, 30, 255), (0, 0), sh)
    d = ImageDraw.Draw(im); d.rounded_rectangle((30, 30, 30 + w, 30 + h), 28, fill=(34, 28, 26, 236))
    for i, l in enumerate(lines):
        d.text((30 + w / 2, 30 + 17 + 26 + i * 52), l, font=f, fill=WHITE, anchor='mm')
    return im

def alpha_mul(im, a):
    if a >= 0.999: return im
    r, g, b, al = im.split(); return Image.merge('RGBA', (r, g, b, al.point(lambda v: int(v * a))))

# ---------- 구간 렌더 ----------
def render(k):
    s, tm = S[k], T[k]; dur = DUR[k]; n = int(round(dur * FPS))
    kind = s['kind']
    bg = background(k * 7 + 3)
    addr = {'intro': 'aside://옆자리/전체-강의', 'part': f'aside://part/{s.get("part", 0)}', 'summary': 'aside://cheat-sheet',
            'outro': 'aside://done'}.get(kind) or f'aside://lesson/{s.get("lesson", 0):02d} · {LES[s.get("lesson", 1)]["tab"]}'
    topbar(bg, addr)
    shadow(bg, (IX, IY, IX + IMG, IY + IMG), 40)
    panels = [load_panel(p) for p in s['imgs']]
    # 오른쪽 정적 영역과 단계 레이어
    layers, ys = [], []
    d = ImageDraw.Draw(bg)
    if kind == 'lesson':
        l = LES[s['lesson']]; y = right_lesson(bg, l)
        steps = l['steps'][:5]
        for i, st in enumerate(steps):
            a, b = step_layer(i, st, 0), step_layer(i, st, 1)
            layers.append((a, b)); ys.append(y); y += a.height + 8
        appear = [LEAD + tm['dur'] * (0.10 + 0.78 * i / len(steps)) for i in range(len(steps))]
    elif kind == 'summary':
        chip(d, RX, 128, 'CHEAT SHEET', WHITE, CORAL, 26)
        d.text((RX, 206), '오늘 해 둘 추천 설정 8가지', font=F('ExtraBold', 54), fill=INK)
        y = 300
        for it in D['setup']:
            layers.append((checklist_layer(it['t'], it['d'] + f' · TAB {it["l"]:02d}', False), checklist_layer(it['t'], it['d'] + f' · TAB {it["l"]:02d}', True)))
            ys.append(y); y += 72
        appear = [LEAD + tm['dur'] * (0.08 + 0.72 * i / 8) for i in range(8)]
    elif kind == 'part':
        p = D['parts'][s['part'] - 1]
        chip(d, RX, 200, f'PART {p["id"]}', WHITE, CORAL, 30)
        y = 280
        for ln in wrap(p['name'], F('Black', 76), RW):
            d.text((RX, y), ln, font=F('Black', 76), fill=INK); y += 92
        for ln in wrap(p['desc'], F('Medium', 30), RW):
            d.text((RX, y + 6), ln, font=F('Medium', 30), fill=MUTED); y += 44
        y += 34
        for l in [x for x in D['lessons'] if x['part'] == p['id']]:
            d.rounded_rectangle((RX, y, RX + RW, y + 64), 20, fill=WHITE)
            d.text((RX + 24, y + 32), f'TAB {l["id"]:02d}', font=F('Bold', 24), fill=CORAL, anchor='lm')
            d.text((RX + 130, y + 32), ellipsis(l['title'], F('Bold', 28), RW - 160), font=F('Bold', 28), fill=INK, anchor='lm'); y += 76
        appear = []
    elif kind == 'intro':
        chip(d, RX, 150, 'Aside × Claude × ChatGPT', WHITE, CORAL, 28)
        d.text((RX, 232), '옆자리 AI', font=F('Black', 104), fill=INK)
        d.text((RX, 372), '12개 탭 전체 강의 · 약 11분', font=F('Bold', 38), fill=MUTED)
        y = 470
        for p in D['parts']:
            d.rounded_rectangle((RX, y, RX + RW, y + 100), 24, fill=WHITE)
            d.text((RX + 28, y + 34), f'{p["id"]}부  {p["name"]}', font=F('ExtraBold', 32), fill=INK, anchor='lm')
            d.text((RX + 28, y + 72), ellipsis(p['desc'], F('Medium', 23), RW - 60), font=F('Medium', 23), fill=MUTED, anchor='lm'); y += 116
        d.text((RX, y + 24), f'정보 확인일 {D["checked"]} · Aside 2.0 기준', font=F('SemiBold', 24), fill=MUTED)
        appear = []
    else:  # outro
        chip(d, RX, 190, 'COMPLETE', WHITE, MINT, 28)
        d.text((RX, 270), '수고하셨습니다!', font=F('Black', 88), fill=INK)
        d.text((RX, 392), '이제 Aside가 진짜 옆자리 동료입니다', font=F('Bold', 36), fill=MUTED)
        y = 480
        for a, b in [('퀴즈 12문제로 복습', '앱 아래 탭 › 퀴즈'), ('치트시트를 열어 두고 따라 하기', '추천 설정 8가지 · 단축키 · 요금제'), ('오프라인 저장', '치트시트 › 영상 12편 모두 저장')]:
            d.rounded_rectangle((RX, y, RX + RW, y + 96), 24, fill=WHITE)
            d.text((RX + 28, y + 34), a, font=F('ExtraBold', 30), fill=INK, anchor='lm')
            d.text((RX + 28, y + 70), b, font=F('Medium', 23), fill=MUTED, anchor='lm'); y += 112
        d.text((RX, y + 20), 'thomlee76.github.io/Claude-/claude/aside', font=F('SemiBold', 26), fill=CORAL)
        appear = []
    # 자막 시간표
    starts = [LEAD] + [LEAD + b for b in tm['bounds']]
    ends = [LEAD + b for b in tm['bounds']] + [LEAD + tm['dur'] + 0.25]
    subs = [subtitle_img(t) for t in s['show']]
    nP = len(panels); seg_len = tm['dur'] / nP
    still = [float(x) for x in os.environ.get('STILL', '').split(',') if x]
    out = os.path.join(work, f'v{k:02d}.mp4')
    if still: n = len(still)
    else: enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-preset', 'medium', '-crf', '24', '-pix_fmt', 'yuv420p', '-threads', '1', out], stdin=subprocess.PIPE)
    for fi in range(n):
        t = still[fi] if still else fi / FPS
        fr = bg.copy()
        # 그림: 패널 교체 + 교차 페이드
        tt = max(0.0, t - LEAD)
        pi = min(nP - 1, int(tt / seg_len)) if nP > 1 else 0
        local = (t if pi == 0 else tt - pi * seg_len) / (seg_len + (LEAD if pi == 0 else 0) + (TAIL if pi == nP - 1 else 0))
        cur = kenburns(panels[pi], local, k + pi)
        if pi > 0 and tt - pi * seg_len < 0.7:
            prev = kenburns(panels[pi - 1], 1.0, k + pi - 1)
            cur = Image.blend(prev, cur, ease((tt - pi * seg_len) / 0.7))
        fr.paste(cur, (IX, IY), MASK)
        # 단계/체크리스트
        if layers:
            active = max([i for i, a in enumerate(appear) if t >= a], default=-1)
            for i, a in enumerate(appear):
                if t < a: continue
                lay = layers[i][1 if (i == active or kind == 'summary') else 0]
                al = ease((t - a) / 0.35)
                fr.paste(lay, (RX + int(24 * (1 - al)), ys[i]), alpha_mul(lay, al).split()[3])
        # 자막
        for i, (a, b) in enumerate(zip(starts, ends)):
            if a <= t < b:
                al = min(ease((t - a) / 0.2), ease((b - t) / 0.15) if b - t < 0.15 else 1)
                im = subs[i]
                fr.paste(im, ((W - im.width) // 2, H - 40 - im.height), alpha_mul(im, al).split()[3])
                break
        # 진행 막대
        dd = ImageDraw.Draw(fr)
        g = (START[k] + t) / TOTAL
        dd.rectangle((0, H - 10, W, H), fill=(234, 224, 212)); dd.rectangle((0, H - 10, int(W * g), H), fill=CORAL)
        # 구간 시작·끝 페이드
        fa = min(1.0, t / FADE, (dur - t) / FADE)
        if fa < 1: fr = Image.blend(Image.new('RGB', (W, H), CREAM), fr, max(0.0, fa))
        if still: fr.save(os.path.join(work, f'still-{k:02d}-{fi}.png')); continue
        enc.stdin.write(fr.tobytes())
    if not still: enc.stdin.close(); enc.wait()
    return k

def bgm(total, sr=48000):
    """잔잔한 패드 화음(직접 합성)."""
    t = np.arange(int(total * sr)) / sr
    prog = [[261.63, 329.63, 392.0, 493.88], [220.0, 261.63, 329.63, 392.0], [174.61, 220.0, 261.63, 329.63], [196.0, 246.94, 293.66, 392.0]]
    bar = 4.0; y = np.zeros_like(t)
    for ci in range(int(total / bar) + 1):
        a, b = int(ci * bar * sr), int(min(total, (ci + 1) * bar + 1.0) * sr)
        if a >= len(t): break
        tt = t[a:b] - ci * bar
        env = np.minimum(1, tt / 1.2) * np.clip((bar + 1.0 - tt) / 1.6, 0, 1)
        for fq in prog[ci % 4]:
            for det in (-0.6, 0.6):
                y[a:b] += env * np.sin(2 * np.pi * (fq / 2 + det) * tt) * 0.5
        y[a:b] += env * 0.35 * np.sin(2 * np.pi * prog[ci % 4][0] / 4 * tt)
    y /= np.max(np.abs(y)) + 1e-9
    fade = np.minimum(1, np.minimum(t / 2, (total - t) / 3))
    return (y * fade * 0.09).astype(np.float32)

if __name__ == '__main__':
    ids = only or list(range(len(S)))
    with Pool(4) as pool:
        for k in pool.imap_unordered(render, ids): print('segment', k, 'done', flush=True)
    if only: sys.exit(0)
    # 오디오: 구간마다 LEAD + 나레이션 + 나머지 무음
    sr = 48000; voice = np.zeros(int(TOTAL * sr) + sr, np.float32)
    for k in range(len(S)):
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(work, f'n{k:02d}.wav'), '-f', 'f32le', '-ac', '1', '-ar', str(sr), '-'], capture_output=True, check=True).stdout
        v = np.frombuffer(raw, np.float32); a = int((START[k] + LEAD) * sr); voice[a:a + len(v)] += v
    voice = voice[:int(TOTAL * sr)]
    voice = voice / (np.max(np.abs(voice)) + 1e-9) * 0.89 + bgm(TOTAL)
    open(os.path.join(work, 'mix.f32'), 'wb').write(np.clip(voice, -1, 1).astype(np.float32).tobytes())
    with open(os.path.join(work, 'list.txt'), 'w') as f:
        for k in range(len(S)): f.write(f"file 'v{k:02d}.mp4'\n")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', os.path.join(work, 'list.txt'),
                    '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', os.path.join(work, 'mix.f32'),
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k', '-ac', '2', '-shortest', '-movflags', '+faststart', os.path.join(work, 'full.mp4')], check=True)
    print('total', round(TOTAL, 1), 's')
