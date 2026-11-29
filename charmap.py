#!/usr/bin/env python3
"""charmap.py — character map preview (charmap.png) for Sauna Dings."""
import json
from PIL import Image, ImageDraw, ImageFont
m = json.load(open('mapping.json'))
ding = ImageFont.truetype('SaunaDings.ttf', 72)
lab = ImageFont.truetype('../../_fonts/Inter-Regular.ttf', 18) if __import__('os').path.exists('../../_fonts/Inter-Regular.ttf') else ImageFont.load_default()
key = ImageFont.truetype('../../_fonts/Inter-Regular.ttf', 22) if __import__('os').path.exists('../../_fonts/Inter-Regular.ttf') else ImageFont.load_default()
cols, cw, ch = 6, 210, 170
W, H = cols * cw + 60, 6 * ch + 150
im = Image.new('RGB', (W, H), '#f6f1e8'); d = ImageDraw.Draw(im)
title = ImageFont.truetype('../../_fonts/Inter-Regular.ttf', 40) if __import__('os').path.exists('../../_fonts/Inter-Regular.ttf') else ImageFont.load_default()
d.text((30, 28), 'Sauna Dings — type a–z and 0–9', fill='#1f1a14', font=title)
d.text((30, 82), '36 sauna and banya pictograms. Free, CC BY 4.0. By DIVELUX.', fill='#5b5148', font=lab)
for i, (k, n) in enumerate(m):
    x, y = 30 + (i % cols) * cw, 130 + (i // cols) * ch
    d.rounded_rectangle((x, y, x + cw - 14, y + ch - 14), 6, fill='#fffdf8', outline='#d9cfc1')
    d.text((x + 10, y + 8), k, fill='#f0762e', font=key)
    d.text((x + (cw - 14) // 2, y + 70), k, fill='#1f1a14', font=ding, anchor='mm')
    d.text((x + (cw - 14) // 2, y + ch - 34), n.replace('-', ' '), fill='#5b5148', font=lab, anchor='mm')
im.save('charmap.png'); print(im.size)
