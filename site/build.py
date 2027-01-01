#!/usr/bin/env python3
"""Builds the website's pages in docs/ from content.py and app-strings.json. Run: python3 site/build.py
docs/index.html (home, 11 languages) is written by hand; this makes the other pages, home-extra.js and sitemap.xml."""
import sys; sys.dont_write_bytecode = True
import html, json, os, re
from datetime import date
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from content import *
DOCS = os.path.join(HERE, '..', 'docs'); BASE = 'https://aerocam-group.github.io/AeroCam-Releases/'
PLAY = 'https://play.google.com/store/apps/details?id=com.arfamigo.aerocam'
A = json.load(open(os.path.join(HERE, 'app-strings.json'), encoding='utf-8'))
NAMES = {'zh-TW': '繁體中文', 'en': 'English'}
QRT = {'zh-TW': ('用手機掃描，到 Google Play 下載', '下載 AeroCam 的 QR Code'), 'en': ('Scan with your phone to open Google Play', 'QR code to download AeroCam')}
pages = []

def app(l, k): return A[l][k].split('（')[0].split(' (')[0] if k.startswith('guide_tab_') and k != 'guide_tab_camera_ap' else A[l][k]
def tx(l, s):
    # Menu names come from the app; the only HTML allowed in texts is <a href>.
    s = re.sub(r'\[\[(\w+)\]\]', lambda m: A[l][m.group(1)], s)
    return re.sub(r'&lt;(/?a(?: href=&quot;[^&]*&quot;)?)&gt;', lambda m: '<' + m.group(1).replace('&quot;', '"') + '>', html.escape(s))
def plain(l, s): return re.sub(r'<[^>]+>', '', tx(l, s))

def page(l, path, title, desc, nav, body, script=''):
    """path: folder under the language, '' for none, ending in '/'."""
    up = '../' * (1 + path.count('/')); t = UI[l]
    url = lambda x: f'{BASE}{x}/{path}'
    links = [('features', 'features/'), ('cameras', 'cameras/'), ('guides', 'guides/')]
    def item(k, p):
        cur = ' aria-current="page"' if k == nav else ''
        return f'<a href="{up}{l}/{p}"{cur}>{t[k]}</a>'
    nv = ''.join(item(k, p) for k, p in links) + f'<a href="{up}help/?lang={l}">{t["help"]}</a>'
    alts = ''.join(f'<link rel="alternate" hreflang="{x}" href="{url(x)}">\n' for x in NAMES) + f'<link rel="alternate" hreflang="x-default" href="{url("en")}">'
    opts = ''.join(f'<option value="{up}{x}/{path}"{" selected" if x == l else ""}>{n}</option>' for x, n in NAMES.items())
    out = f'''<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | AeroCam</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{BASE}img/hero.jpg">
<meta name="theme-color" content="#111315">
<link rel="canonical" href="{url(l)}">
{alts}
<link rel="icon" type="image/png" href="{up}img/logo.png">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap">
<link rel="stylesheet" href="{up}site.css">
</head>
<body>
<div class="wrap"><header class="site"><a class="logo" href="{up}?lang={l}"><img src="{up}img/logo.png" alt="" width="40" height="40"><b>AeroCam</b></a><a class="mfind" href="{up}{l}/cameras/">{t['find']}</a><button type="button" class="mb" aria-expanded="false" aria-controls="menu">{t['menu']}</button>
<nav id="menu" aria-label="Main">{nv}<a class="dl" href="{PLAY}">{t['download']}</a><label class="lang"><span class="sr">Language</span><select onchange="try{{localStorage.setItem('aerocam.lang',this.options[this.selectedIndex].value.indexOf('zh-TW')>=0?'zh-TW':'en')}}catch(e){{}}location.href=this.value">{opts}</select></label></nav></header></div>
<main class="wrap">
{body}
<section class="getit"><img src="{up}img/play-qr.svg" alt="{QRT[l][1]}" width="148" height="148"><div><p class="muted">{t['free']}</p><p class="small">{QRT[l][0]}</p><a class="btn" href="{PLAY}">{t['get']}</a></div></section>
</main>
<footer class="site"><p class="links"><a href="{up}{l}/snapbridge/">{t['compare']}</a><a href="{up}updates/?lang={l}">{t['updates']}</a><a href="{up}help/?lang={l}#contact">{t['contact']}</a><a href="{up}privacy.html">{t['privacy']}</a><a href="https://github.com/AeroCam-Group/AeroCam-Releases/blob/main/manual/zh-TW/README.md">{t['manual']}</a></p><p>{t['foot']}</p></footer>
<script src="{up}menu.js"></script>
{script}</body>
</html>
'''
    d = os.path.join(DOCS, l, path); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(out); pages.append((l, path))

def crumb(l, path, *parts):
    up = '../' * (1 + path.count('/'))
    return f'<p class="crumb"><a href="{up}?lang={l}">{UI[l]["home"]}</a>' + ''.join(f' / <a href="{up}{l}/{p}">{n}</a>' if p else f' / {n}' for n, p in parts) + '</p>'
def head(title, lead): return f'<div class="head"><h1>{title}</h1><p>{lead}</p></div>'

def blocks(l, bs, up):
    o = []
    for b in bs:
        k = b[0]
        if k == 'p': o.append(f'<p class="muted">{tx(l, b[1])}</p>')
        elif k == 'note': o.append(f'<p class="note">{tx(l, b[1])}</p>')
        elif k == 'h': o.append(f'<h2 style="margin-top:40px">{tx(l, b[1])}</h2>')
        elif k == 'ul': o.append('<ul class="list">' + ''.join(f'<li>{tx(l, x)}</li>' for x in b[1]) + '</ul>')
        elif k == 'ol': o.append('<ol class="steps tight">' + ''.join(f'<li><p>{tx(l, x)}</p></li>' for x in b[1]) + '</ol>')
        elif k == 'img': o.append(f'<img class="phone side" src="{up}img/{b[1]}" alt="{html.escape(b[2])}" width="720" height="1606" loading="lazy">')
        elif k == 'table': o.append('<div class="tw" tabindex="0"><table><thead><tr>' + ''.join(f'<th scope="col">{tx(l, x)}</th>' for x in b[1]) + '</tr></thead><tbody>' + ''.join('<tr>' + f'<th scope="row">{tx(l, r[0])}</th>' + ''.join(f'<td data-h="{html.escape(plain(l, h))}">{tx(l, x)}</td>' for h, x in zip(b[1][1:], r[1:])) + '</tr>' for r in b[2]) + '</tbody></table></div>')
    return '<div class="read stack">' + '\n'.join(o) + '</div>'

def title_of(l, slug):
    if slug in CONN_T[l]: return CONN_T[l][slug]
    return dict(TOPICS)[slug][l][:2]
def card(l, slug, up, tag=''):
    t, d = title_of(l, slug)
    return f'<a class="gcard" href="{up}{l}/guides/{slug}/">' + (f'<i>{tag}</i>' if tag else '') + f'<b>{html.escape(t)}</b><span>{html.escape(d)}</span></a>'
RELATED = {'bluetooth': ['camera-wifi'], 'camera-wifi': ['camera-off', 'raw-or-jpeg'], 'hotspot': ['raw-or-jpeg', 'no-card'], 'same-wifi': ['raw-or-jpeg', 'hotspot'], 'usb': ['backup', 'no-card'], 'ftp': ['choose-connection', 'hotspot'],
 'choose-connection': ['bluetooth', 'camera-wifi'], 'camera-menu-wifi': ['usb', 'raw-or-jpeg'], 'raw-or-jpeg': ['hotspot', 'backup'], 'camera-off': ['camera-wifi', 'backup'], 'no-card': ['usb', 'hotspot'], 'styles': ['raw-or-jpeg', 'share'], 'backup': ['usb', 'raw-or-jpeg'], 'panorama-and-shake': ['hotspot', 'usb'], 'share': ['hotspot', 'raw-or-jpeg']}
def related(l, slug, up): return f'<section class="sec"><h2>{UI[l]["related"]}</h2><div class="cards">' + ''.join(card(l, s, up) for s in RELATED[slug]) + '</div></section>'

def size(f):  # webp width and height, so pictures keep their place while loading
    b = open(f, 'rb').read(40)
    if b[12:16] == b'VP8 ': return int.from_bytes(b[26:28], 'little') & 0x3fff, int.from_bytes(b[28:30], 'little') & 0x3fff
    if b[12:16] == b'VP8L': n = int.from_bytes(b[21:25], 'little'); return (n & 0x3fff) + 1, (n >> 14 & 0x3fff) + 1
    return int.from_bytes(b[24:27], 'little') + 1, int.from_bytes(b[27:30], 'little') + 1

for l in NAMES:
    t = UI[l]
    for slug, tab, steps, checks in CONN:
        p = f'guides/{slug}/'; up = '../../../'; ti, de = CONN_T[l][slug]; li = ''
        for s in steps:
            im = ''
            for f in s[1:]:
                f = ('guide_zh_' if l == 'zh-TW' else 'guide_') + f + '.webp'; w, h = size(os.path.join(DOCS, 'img/guide', f))
                im += f'<a href="{up}img/guide/{f}"><img src="{up}img/guide/{f}" alt="" width="{w}" height="{h}" loading="lazy"></a>'
            li += f'<li><p>{html.escape(A[l][s[0]])}</p>' + (f'<div class="shots">{im}</div>' if im else '') + '</li>\n'
        nx = ''
        if slug in AFTER[l]:
            a, b, g = AFTER[l][slug]
            nx = f'<section class="sec read stack"><h2>{a}</h2><p class="muted">{tx(l, b)}</p>' + (f'<p><a class="btn" href="{up}{l}/guides/{g}/">{html.escape(CONN_T[l][g][0])}</a></p>' if g else '') + '</section>'
        if slug == 'usb': nx = f'<p class="note read">{USB_OLD[l]}</p>'
        body = crumb(l, p, (t['guides'], 'guides/'), (html.escape(app(l, tab)), '')) + head(html.escape(ti), html.escape(de)) + f'<section class="sec read"><ol class="steps">{li}</ol></section>{nx}<section class="sec read"><h2>{html.escape(A[l]["guide_checks_title"])}</h2><ul class="list">' + ''.join(f'<li>{html.escape(A[l][c])}</li>' for c in checks) + '</ul></section>' + related(l, slug, up)
        page(l, p, ti, de, 'guides', body)
    for slug, tt in TOPICS:
        p = f'guides/{slug}/'; up = '../../../'; ti, de, bs = tt[l]
        page(l, p, ti, de, 'guides', crumb(l, p, (t['guides'], 'guides/'), (ti, '')) + head(ti, de) + blocks(l, bs, up) + related(l, slug, up))
    up = '../../'
    FIND = f'<script src="{up}home-extra.js"></script>\n<script src="{up}finder.js"></script>\n<script>AeroCamFinder(document.getElementById("finder"),"{l}","{up}")</script>\n'
    page(l, 'guides/', t['guidesTitle'], t['guideDesc'], 'guides', crumb(l, 'guides/', (t['guides'], '')) + head(t['guidesTitle'], t['guidesLead']) + '<div class="finder slim" id="finder"></div>' +
         ''.join(f'<section class="sec"><h2>{n}</h2><div class="cards">' + ''.join(card(l, g, up, str(i + 1) if k == 0 else '') for i, g in enumerate(gs)) + '</div></section>' for k, (n, gs) in enumerate(GROUPS[l])), FIND)
    ti, lead, fs = FEATURES[l]
    body = crumb(l, 'features/', (t['features'], '')) + head(ti, lead) + '<div class="jump" style="margin-bottom:36px">' + ''.join(f'<a class="chip" href="#{f[0]}">{f[1]}</a>' for f in fs) + '</div>'
    for i, n, d, pts, img, gs in fs:
        pic = f'<img class="phone" src="{up}img/{img}" alt="{n}" width="720" height="1606" loading="lazy">' if img else ''
        body += f'<section class="feat{"" if img else " one"}" id="{i}"><div><h2>{n}</h2><p class="muted">{d}</p><ul class="list">' + ''.join(f'<li>{x}</li>' for x in pts) + '</ul><p class="more">' + ''.join(f'<a href="{up}{l}/guides/{g}/">{html.escape(title_of(l, g)[0])}</a>' for g in gs) + f'</p></div>{pic}</section>'
    page(l, 'features/', ti, plain(l, '。'.join(f[1] for f in fs) if l == 'zh-TW' else ', '.join(f[1] for f in fs)), 'features', body)
    ti, lead, bs = COMPARE[l]
    page(l, 'snapbridge/', ti, lead, 'compare', crumb(l, 'snapbridge/', (t['compare'], '')) + head(ti, lead) + blocks(l, bs, up))
    c = CAM_T[l]
    colon = '：' if l == 'zh-TW' else ': '
    body = crumb(l, 'cameras/', (t['cameras'], '')) + head(c['title'], c['lead']) + f'<div class="finder slim" id="finder"></div><p class="small read" id="all" style="margin-top:36px">{c["honest"]} <a href="{up}help/?lang={l}#contact">{c["contactBtn"]}</a></p>'
    for g, ms in CAMS:
        n, way, others, rem, gd = c['g'][g][:5]
        body += f'<section class="sec"><h2>{n}</h2><p>{" · ".join(m + (" ✓" if m in TESTED else "") for m in ms.split())}</p><p class="small" style="margin-top:8px">{c["way"]}<a href="{up}{l}/guides/{gd}/">{way}</a><br>{c["others"]}{colon}{others}<br>{c["remote"]}{colon}{rem}</p></section>'
    body += f'<section class="sec"><h2>{c["other"]}</h2><p class="muted read">{c["otherT"]}</p><p class="muted read" style="margin-top:12px">{tx(l, c["check"])}</p></section>'
    page(l, 'cameras/', c['title'], c['lead'], 'cameras', body, FIND)

# What the home page needs: the camera finder's data, the guide cards and the new sections' texts.
X = {'models': [[m, g, m in TESTED, m in NEXT] for g, ms in CAMS for m in ms.split()]}
X['others'] = OTHERS
X['news'] = json.load(open(os.path.join(HERE, 'whats-new.json'), encoding='utf-8'))
for l in NAMES:
    c = CAM_T[l]
    X[l] = {'cam': {k: c[k] for k in ('label', 'search', 'which', 'none', 'tested', 'untested', 'way', 'open', 'all', 'unsure', 'ask', 'kinds', 'next', 'mean', 'notthese', 'iphone', 'otherTitle', 'otherTested', 'otherSome', 'otherOnly', 'otherSteps', 'otherHelp')},
            'g': {g: {'way': v[1], 'guide': v[4], 'steps': v[5], 'answer': v[6] if len(v) > 6 else ''} for g, v in c['g'].items()},
            't': {**HOME_T[l], **{k: UI[l][k] for k in ('features', 'cameras', 'guides', 'help', 'menu', 'find', 'updates', 'compare')}}}
open(os.path.join(DOCS, 'home-extra.js'), 'w', encoding='utf-8').write('// Made by site/build.py\nwindow.AEROCAM_X = ' + json.dumps(X, ensure_ascii=False, separators=(',', ':')) + ';\n')
open(os.path.join(DOCS, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{BASE}{u}</loc></url>\n' for u in ['', 'help/', 'updates/', 'privacy.html'] + [f'{l}/{p}' for l, p in pages]) + '</urlset>\n')
print(len(pages), 'pages')
