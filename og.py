#!/usr/bin/env python3
"""og.py — social preview og-image.png (1200x630) for the Sauna Dings page."""
from PIL import Image, ImageDraw, ImageFont
F = '../../_fonts/'
im = Image.new('RGB', (1200, 630), '#f6f1e8'); d = ImageDraw.Draw(im)
d.text((70, 60), 'Sauna Dings', fill='#1f1a14', font=ImageFont.truetype(F + 'BricolageGrotesque-Bold.ttf', 96))
d.text((72, 180), 'A free dingbat font: 36 sauna pictograms on a-z and 0-9', fill='#5b5148', font=ImageFont.truetype(F + 'Inter-Regular.ttf', 34))
ding = ImageFont.truetype('SaunaDings.ttf', 120)
for i, row in enumerate(['abcdefhi', 'jkostx45']):
    for j, k in enumerate(row):
        d.text((120 + j * 137, 330 + i * 150), k, fill='#1f1a14', font=ding, anchor='mm')
d.rectangle((70, 590, 200, 596), fill='#f0762e')
d.text((1130, 580), 'CC BY 4.0 · DIVELUX', fill='#5b5148', font=ImageFont.truetype(F + 'Inter-SemiBold.ttf', 26), anchor='rs')
im.save('og-image.png'); print(im.size)
