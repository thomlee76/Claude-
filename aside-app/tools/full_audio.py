"""구간별 나레이션 → 쉼을 줄인 wav + 문장 타이밍 json.
usage: python3 full_audio.py <fullvideo.json> <out_dir> <tempo> seg00.wav seg01.wav ..."""
import json, subprocess, sys, os
import numpy as np
SR = 32000
spec, out, tempo, mp3s = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4:]
S = json.load(open(spec, encoding='utf-8'))

def load(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()

def silences(x, thr_db=-38, min_s=0.32):
    hop = SR // 100
    n = len(x) // hop
    rms = np.sqrt(np.mean(x[:n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
    quiet = 20 * np.log10(rms) < thr_db
    out, i = [], 0
    while i < n:
        if quiet[i]:
            j = i
            while j < n and quiet[j]: j += 1
            if (j - i) / 100 >= min_s: out.append((i * hop, j * hop))
            i = j
        else: i += 1
    return out

segs = [load(p) for p in mp3s]   # 구간마다 파일 하나
assert len(segs) == len(S), (len(segs), len(S))

timing = []
for k, (seg, s) in enumerate(zip(segs, S)):
    sil = silences(seg)
    # 앞뒤 무음 제거
    lo = sil[0][1] if sil and sil[0][0] == 0 else 0
    hi = sil[-1][0] if sil and sil[-1][1] >= len(seg) - SR // 100 else len(seg)
    pieces, marks, pos, cur = [], [], 0, lo
    for a, b in sil:
        if a <= lo or b >= hi: continue
        d = (b - a) / SR
        nd = d if d <= 0.45 else min(0.85, 0.45 + (d - 0.45) * 0.35)
        pieces.append(seg[cur:a]); pos += a - cur
        keep = int(nd * SR); h = keep // 2
        pieces.append(np.concatenate([seg[a:a + h], seg[b - (keep - h):b]])) if keep < b - a else pieces.append(seg[a:b])
        marks.append(((pos + keep / 2) / SR, d)); pos += min(keep, b - a); cur = b
    pieces.append(seg[cur:hi]); pos += hi - cur
    y = np.concatenate(pieces)
    wav = os.path.join(out, f'n{k:02d}.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f'atempo={tempo}', '-ar', '48000', wav],
                   input=y.astype(np.float32).tobytes(), check=True)
    dur = len(y) / SR / tempo
    marks = [(t / tempo, d) for t, d in marks]
    # 문장 경계: 글자 수 비율로 예상 위치를 잡고 가장 가까운 긴 쉼에 맞춘다
    L = [len(t) for t in s['say']]; tot = sum(L); bounds = []; acc = 0
    for i in range(len(L) - 1):
        acc += L[i]; exp = dur * acc / tot
        cand = [m for m in marks if m[1] >= 0.55 and (not bounds or m[0] > bounds[-1] + 0.8)]
        best = min(cand, key=lambda m: abs(m[0] - exp)) if cand else (exp, 0)
        bounds.append(best[0] if abs(best[0] - exp) < dur * 0.15 else exp)
    timing.append({'dur': round(dur, 3), 'bounds': [round(b, 3) for b in bounds]})
json.dump(timing, open(os.path.join(out, 'timing.json'), 'w'), indent=1)
print('total speech', round(sum(t['dur'] for t in timing), 1), 's')
for k, t in enumerate(timing): print(k, t['dur'], t['bounds'])
