#!/usr/bin/env python3
"""build.py — Sauna Dings: the 36 DIVELUX sauna icons as a dingbat font you can type (a-z and 0-9; A-Z = same as a-z).
Source glyphs: ../sauna-icon-font/fonts/sauna-icons.ttf (Private Use Area). Output: SaunaDings.ttf, charmap.png, readme.txt."""
import json, string
from fontTools.ttLib import TTFont
src = TTFont('../sauna-icon-font/fonts/sauna-icons.ttf')
cps = json.load(open('../sauna-icon-font/codepoints.json'))
names = list(cps.keys())
assert len(names) == 36, len(names)
keys = list(string.ascii_lowercase) + list(string.digits)
cmap = {32: 'space'}
mapping = []
for k, n in zip(keys, names):
    cmap[ord(k)] = n
    if k.isalpha(): cmap[ord(k.upper())] = n
    mapping.append((k, n))
for t in src['cmap'].tables:
    t.cmap = dict(cmap)
nm = src['name']
VER = 'Version 1.000'
rec = {0: 'Copyright 2026 DIVELUX (diveluxsaunahat.com). Licensed under CC BY 4.0.', 1: 'Sauna Dings', 2: 'Regular',
       3: 'DIVELUX: Sauna Dings: 2026', 4: 'Sauna Dings', 5: VER, 6: 'SaunaDings-Regular', 8: 'DIVELUX', 9: 'DIVELUX',
       10: '36 sauna and banya pictograms. Type a-z and 0-9.', 11: 'https://diveluxsaunahat.com', 12: 'https://diveluxsaunahat.com',
       13: 'Creative Commons Attribution 4.0 International (CC BY 4.0). Free for personal and commercial use with credit: "Sauna Dings by DIVELUX".',
       14: 'https://creativecommons.org/licenses/by/4.0/'}
nm.names = []
for i, v in rec.items():
    nm.setName(v, i, 3, 1, 0x409); nm.setName(v, i, 1, 0, 0)
os2 = src['OS/2']
os2.usFirstCharIndex = 32; os2.usLastCharIndex = max(cmap)
os2.achVendID = 'DVLX'
src['post'].formatType = 2.0
src.save('SaunaDings.ttf')
json.dump(mapping, open('mapping.json', 'w'), indent=0)
print('ok', len(cmap))
