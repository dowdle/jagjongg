#!/usr/bin/env python3
"""docs/jagjongg-manual.html (made by mkdocs.py) -> two pages on each side of letter paper, in the order for folding, with cutting marks."""
import re, subprocess
from pathlib import Path
HERE = Path(__file__).resolve().parent
NAME = 'jagjongg-manual-print-and-fold'
s = (HERE / 'jagjongg-manual.html').read_text()
pages = re.findall(r'<section.*?</section>', s, re.S)
n = len(pages)
assert n % 4 == 0
css = s[s.index('<style>') + 7:s.index('</style>')].replace('size:4.75in 6.75in', 'size:11in 8.5in').replace('page-break-after:always;', '')
css += '''.sheet{width:11in;height:8.5in;position:relative;overflow:hidden;break-after:page}.sheet:last-child{break-after:auto}
.half{position:absolute;top:.875in;width:4.75in;height:6.75in}.half.hl{left:.75in}.half.hr{left:5.5in}.cut{position:absolute;background:#888}'''
marks = ''.join(f'<i class="cut" style="left:{x}in;top:{y}in;width:.6pt;height:.25in"></i>' for x in (.75, 5.5, 10.25) for y in (.54, 7.71))
marks += ''.join(f'<i class="cut" style="left:{x}in;top:{y}in;width:.25in;height:.6pt"></i>' for x in (.41, 10.34) for y in (.875, 7.625))
body = ''
for i in range(n // 4):
    for left, right in ((n - 2 * i, 1 + 2 * i), (2 + 2 * i, n - 1 - 2 * i)):
        body += f'<div class="sheet">{marks}<div class="half hl">{pages[left-1]}</div><div class="half hr">{pages[right-1]}</div></div>'
(HERE / f'{NAME}.html').write_text(f'<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>JagJongg: Game Manual, to print and fold</title><style>{css}</style><body>{body}</body></html>')
subprocess.run(['google-chrome', '--headless', '--disable-gpu', '--no-pdf-header-footer', f'--print-to-pdf={HERE.parent}/release/{NAME}.pdf',
                f'file://{HERE}/{NAME}.html'], check=True, capture_output=True, timeout=100)
