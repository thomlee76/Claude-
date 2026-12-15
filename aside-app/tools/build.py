"""Build data.js from content/lessons.json and subset the Korean font to the glyphs used."""
import json, os, subprocess, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = json.load(open(os.path.join(root, 'content/lessons.json'), encoding='utf-8'))
open(os.path.join(root, 'data.js'), 'w', encoding='utf-8').write('window.ASIDE_DATA = ' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
if len(sys.argv) > 1:
    src = sys.argv[1]  # PretendardVariable.woff2
    text = open(os.path.join(root, 'index.html'), encoding='utf-8').read() + json.dumps(data, ensure_ascii=False)
    chars = set(text) | set(chr(c) for c in range(0x20, 0x7f)) | set('·…“”‘’—–→←✓✕‹›★')
    with open('/tmp/claude-0/s/860945000311/scratchpad/chars.txt', 'w', encoding='utf-8') as f:
        f.write(''.join(sorted(chars)))
    subprocess.run(['pyftsubset', src, '--text-file=/tmp/claude-0/s/860945000311/scratchpad/chars.txt', '--flavor=woff2',
                    '--layout-features=*', '--output-file=' + os.path.join(root, 'fonts/pretendard-sub.woff2')], check=True)
print('ok')
