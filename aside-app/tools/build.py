"""Build data.js from content/lessons.json and subset the Korean font to the glyphs used."""
import json, os, subprocess, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = json.load(open(os.path.join(root, 'content/lessons.json'), encoding='utf-8'))
# video sizes for the offline-download progress bar
data['vbytes'] = {l['id']: os.path.getsize(os.path.join(root, 'video/L%02d.mp4' % l['id'])) for l in data['lessons']}
full = os.path.join(root, 'video/full.mp4')
if os.path.exists(full):
    sec = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', full], capture_output=True, text=True).stdout)
    data['full'] = {'min': round(sec / 60), 'sec': round(sec), 'mb': round(os.path.getsize(full) / 1048576), 'bytes': os.path.getsize(full)}
open(os.path.join(root, 'data.js'), 'w', encoding='utf-8').write('window.ASIDE_DATA = ' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
if len(sys.argv) > 1:
    src = sys.argv[1]  # PretendardVariable.woff2
    text = open(os.path.join(root, 'index.html'), encoding='utf-8').read() + json.dumps(data, ensure_ascii=False)
    chars = set(text) | set(chr(c) for c in range(0x20, 0x7f)) | set('·…“”‘’—–→←✓✕‹›★')
    with open('/tmp/claude-0/s/860945000311/scratchpad/chars.txt', 'w', encoding='utf-8') as f:
        f.write(''.join(sorted(chars)))
    subprocess.run(['pyftsubset', src, '--text-file=/tmp/claude-0/s/860945000311/scratchpad/chars.txt', '--flavor=woff2',
                    '--layout-features=*', '--output-file=' + os.path.join(root, 'fonts/pretendard-sub.woff2')], check=True)
# service worker: app shell precache list (videos are saved on demand into a separate cache)
shell = ['./', 'index.html', 'data.js', 'manifest.webmanifest', 'fonts/pretendard-sub.woff2',
         'icons/icon-192.png', 'icons/icon-512.png', 'icons/apple-touch-icon.png']
shell += ['img/' + f for f in sorted(os.listdir(os.path.join(root, 'img'))) if f.endswith('.webp')]
shell += ['video/' + f for f in sorted(os.listdir(os.path.join(root, 'video'))) if f.endswith('.jpg')]
tpl = open(os.path.join(root, 'tools/sw.tpl.js'), encoding='utf-8').read()
open(os.path.join(root, 'sw.js'), 'w', encoding='utf-8').write(tpl.replace('__SHELL__', json.dumps(shell)))
print('ok')
