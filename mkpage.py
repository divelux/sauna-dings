#!/usr/bin/env python3
"""mkpage.py — builds index.html (the Sauna Dings web page for GitHub Pages) from mapping.json."""
import json, html
m = json.load(open('mapping.json'))
name = {k: n.replace('-', ' ') for k, n in m}
cells = '\n'.join(f'<li><span class="g" aria-hidden="true">{k}</span><kbd>{k}</kbd><span class="n">{html.escape(name[k])}</span></li>' for k, _ in m)
rows = ['1234567890', 'qwertyuiop', 'asdfghjkl', 'zxcvbnm']
kb = '\n'.join('<div class="row">' + ''.join(
    f'<span class="key" title="{k} = {html.escape(name[k])}"><span class="g" aria-hidden="true">{k}</span><span class="kl">{k.upper() if k.isalpha() else k}</span></span>'
    for k in r) + '</div>' for r in rows)
page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sauna Dings - free sauna dingbat font (36 pictograms, CC BY 4.0)</title>
<meta name="description" content="Sauna Dings is a free dingbat font with 36 sauna and banya pictograms on a-z and 0-9: sauna hat, stove, ladle, birch whisk, steam, cold plunge and more. CC BY 4.0.">
<link rel="canonical" href="https://divelux.github.io/sauna-dings/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="DIVELUX">
<meta property="og:title" content="Sauna Dings - free sauna dingbat font">
<meta property="og:description" content="36 sauna and banya pictograms you can type. Free for personal and commercial use, CC BY 4.0.">
<meta property="og:url" content="https://divelux.github.io/sauna-dings/">
<meta property="og:image" content="https://divelux.github.io/sauna-dings/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="preload" href="SaunaDings.woff2" as="font" type="font/woff2" crossorigin>
<style>
@font-face{{font-family:"Sauna Dings";src:url(SaunaDings.woff2) format("woff2"),url(SaunaDings.ttf) format("truetype");font-display:block}}
:root{{--bg:#f6f1e8;--surface:#fffdf8;--ink:#1f1a14;--muted:#5b5148;--line:#ddd2c3;--accent:#f0762e}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Inter,system-ui,-apple-system,"Segoe UI",Arial,sans-serif}}
main,footer{{max-width:1080px;margin:0 auto;padding:0 20px}}
main{{padding-top:44px}}
h1{{font:700 clamp(2.2rem,5vw,3.2rem)/1.05 "Bricolage Grotesque",Inter,system-ui,sans-serif;margin:0 0 10px;letter-spacing:-.01em}}
h2{{font:700 1.35rem/1.25 "Bricolage Grotesque",Inter,system-ui,sans-serif;margin:44px 0 12px}}
.lede{{color:var(--muted);margin:0 0 22px;max-width:62ch}}
.actions{{display:flex;flex-wrap:wrap;gap:12px;align-items:center}}
.btn{{display:inline-flex;align-items:center;padding:12px 20px;min-height:44px;border-radius:6px;border:1px solid var(--ink);color:var(--ink);text-decoration:none;font-weight:600}}
.btn.primary{{background:var(--accent);border-color:var(--accent);color:#1d140c}}
a:focus-visible,.btn:focus-visible,textarea:focus-visible{{outline:3px solid #2b6f9f;outline-offset:2px}}
.meta{{color:var(--muted);font-size:.95rem}}
.g{{font-family:"Sauna Dings";font-weight:400;line-height:1}}
ul.glyphs{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}}
ul.glyphs li{{position:relative;background:var(--surface);border:1px solid var(--line);border-radius:6px;padding:18px 10px 12px;text-align:center;min-width:0}}
ul.glyphs .g{{display:block;font-size:56px;margin:4px 0 10px}}
ul.glyphs kbd{{position:absolute;top:8px;left:10px;font:600 .95rem/1 ui-monospace,Menlo,Consolas,monospace;color:#a8470f}}
ul.glyphs .n{{display:block;font-size:.9rem;color:var(--muted);overflow-wrap:anywhere}}
.kb{{background:#2a231c;border-radius:6px;padding:14px;display:grid;gap:8px;overflow-x:auto}}
.kb .row{{display:flex;gap:8px;justify-content:center;min-width:0}}
.kb .row:nth-child(3){{padding-left:2%}}.kb .row:nth-child(4){{padding-left:6%}}
.key{{flex:0 0 min(72px,calc((100% - 9*var(--kg,8px))/10));min-width:0;aspect-ratio:1/1;background:#f6f1e8;border-radius:6px;display:flex;flex-direction:column;align-items:center;justify-content:center;position:relative;box-shadow:0 2px 0 #b9ab98}}
.key .g{{font-size:clamp(16px,4.2vw,36px)}}
.key .kl{{position:absolute;top:3px;left:6px;font:600 clamp(9px,1.6vw,12px)/1 ui-monospace,Menlo,monospace;color:var(--muted)}}
label{{font-weight:600;display:block;margin-bottom:6px}}
textarea{{width:100%;min-height:96px;font:44px/1.25 "Sauna Dings";color:var(--ink);background:var(--surface);border:1px solid var(--line);border-radius:6px;padding:12px;resize:vertical}}
.cols{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:32px}}
@media (max-width:760px){{.cols{{grid-template-columns:1fr}}ul.glyphs{{grid-template-columns:repeat(auto-fill,minmax(104px,1fr))}}ul.glyphs .g{{font-size:44px}}}}
code{{font-size:.92em;background:var(--surface);border:1px solid var(--line);border-radius:4px;padding:1px 5px}}
ul.plain{{padding-left:1.1em;margin:0}}ul.plain li::marker{{color:var(--accent)}}
footer{{margin-top:56px;padding-top:18px;padding-bottom:40px;border-top:1px solid var(--line);color:var(--muted);font-size:.95rem}}
footer a{{color:var(--ink)}}
@media (max-width:520px){{.kb{{padding:10px;gap:6px}}.kb .row{{gap:5px;--kg:5px}}.key .g{{font-size:15px;margin-top:9px}}.key .kl{{font-size:8px;top:2px;left:4px}}}}
@media (prefers-reduced-motion:reduce){{*{{transition:none!important;animation:none!important}}}}
</style>
</head>
<body>
<main>
<h1>Sauna Dings</h1>
<p class="lede">A free dingbat font with 36 sauna and banya pictograms. Type a-z and 0-9 and you get a sauna hat, stove, bucket and ladle, birch whisk, steam, cold plunge, robe, slippers and more. Capital letters give the same pictograms as small ones.</p>
<div class="actions">
<a class="btn primary" href="SaunaDings.zip" download>Download ZIP (TTF, 130 KB)</a>
<a class="btn" href="https://github.com/divelux/sauna-dings">Source on GitHub</a>
</div>
<p class="meta">Version 1.000 · TrueType · 36 glyphs · License CC BY 4.0 · by DIVELUX</p>

<h2>All 36 glyphs</h2>
<ul class="glyphs">
{cells}
</ul>

<h2>Keyboard layout</h2>
<p class="meta">Each key prints the pictogram shown on it (US QWERTY).</p>
<div class="kb" role="img" aria-label="Keyboard map: every letter and digit key types one sauna pictogram">
{kb}
</div>

<h2>Try it</h2>
<label for="try">Type here to preview the font</label>
<textarea id="try" spellcheck="false" autocomplete="off">sauna 2026</textarea>

<div class="cols">
<section>
<h2>How to use it</h2>
<ul class="plain">
<li>Unzip and install <code>SaunaDings.ttf</code> (double-click it on Mac or Windows).</li>
<li>Pick "Sauna Dings" in Word, Pages, LibreOffice, Figma, Affinity or Photoshop.</li>
<li>Good for sauna menus, spa signs, session schedules, labels and invitations.</li>
<li>The ZIP also has <code>charmap.png</code> with every key and its picture.</li>
</ul>
</section>
<section>
<h2>License</h2>
<p>Sauna Dings is licensed under <a href="https://creativecommons.org/licenses/by/4.0/">Creative Commons Attribution 4.0 International (CC BY 4.0)</a>. You may use it in personal and commercial work, change it and share it. Please give credit: <strong>"Sauna Dings by DIVELUX"</strong>.</p>
</section>
</div>
</main>
<footer>
<p>Made by DIVELUX, a small family brand in Irvine, California, that makes handmade wool sauna hats. More free sauna tools, printables and data: <a href="https://diveluxsaunahat.com/pages/sauna-tools">diveluxsaunahat.com/pages/sauna-tools</a>.</p>
</footer>
</body>
</html>
'''
open('index.html', 'w').write(page); print('ok', len(page))
