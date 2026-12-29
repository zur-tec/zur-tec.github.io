# -*- coding: utf-8 -*-
"""בונה את דפי מרכז הידע (עברית ואנגלית) מתוך content_he.py ו-content_en.py.
הרצה: python3 _tools/hub/build.py
DRAFT=True: הדפים נסתרים (noindex, פס "טיוטה לאישור", לא בתפריט ולא ב-sitemap).
"""
import os, sys, re
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import content_he as HE, content_en as EN, more_he as MHE, more_en as MEN

DRAFT = False   # 29.12.2026: אבשי אישר לפרסם לציבור גם את 11 המאמרים החדשים – כל מרכז הידע פתוח
# 29.12.2026: אבשי אישר לפתוח לציבור את הדף הראשי ואת שלושת המאמרים. שאר הדפים נסתרים עד אישור.
# לפתוח עוד מאמר: להוסיף כאן את שמו בעברית ובאנגלית, להריץ build.py, promote.py ולעדכן את sitemap.xml
PUBLIC = {'', 'שאלות-שמפילות-מוכרים', 'שש-שאלות-לפני-שקונים-מצבר', 'פאנלים-או-עוד-מצבר',
          'knockout-questions', 'six-questions', 'panels-or-batteries'}
def is_draft(url):
    slug = url.replace('/מרכז-הידע/', '').replace('/en/knowledge/', '').strip('/')
    return DRAFT and slug not in PUBLIC
GA = '''<script async src="https://www.googletagmanager.com/gtag/js?id=G-KL8H0EVW8V"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-KL8H0EVW8V');</script>'''

L = {
 'he': dict(lang='he', dir='rtl', base='/מרכז-הידע/', site='צור מערכות', fonts='family=Noto+Sans+Hebrew:wght@200;300;400;500',
   extra_css='', draft='טיוטה לאישור אבשי ומרדכי. הדף לא מופיע בתפריט ולא בגוגל.',
   pdf='הורדה כקובץ PDF', back='כל מרכז הידע', share='מותר להעביר בשלמותו, עם ציון המקור',
   contact_btn='מכאן לצוות שלנו', contact='/צור-קשר/', bsd='בס"ד',
   header='''<header class="top"><div class="wrap">
<a class="brand" href="/"><img src="/assets/symbol.svg" alt=""><span>צור</span></a>
<nav class="nav" aria-label="ניווט ראשי"><a href="/מצברים/">מצברים</a><a href="/מערכות-סולאריות/">מערכות סולאריות</a><a href="/מחשבון/">מחשבון</a><a href="/עונים-כהלכה/">עונים כהלכה</a><a href="/אודות/">אודות</a><a href="/צור-קשר/">צור קשר</a></nav>
<a class="lang" href="{other}" hreflang="en" lang="en">EN</a>
<a class="phone" href="tel:026447181">02.644.71.81</a>
<details class="menu"><summary>תפריט</summary><div class="menu-list"><a href="/">דף הבית</a><a href="/מצברים/">מצברים</a><a href="/מערכות-סולאריות/">מערכות סולאריות</a><a href="/מחשבון/">מחשבון</a><a href="/עונים-כהלכה/">עונים כהלכה</a><a href="/אודות/">אודות</a><a href="/צור-קשר/">צור קשר</a><a href="tel:026447181" style="direction:ltr;text-align:right;color:#E6C992">02.644.71.81</a></div></details>
</div></header>''',
   footer='''<footer class="foot"><div class="wrap">
<a href="/"><img src="/assets/logo.svg" alt="צור מערכות חשמל מתקדמות"></a>
<div class="info">צור מערכות חשמל מתקדמות בע״מ<br>מדבר סיני 67, ירושלים<br>לקוח של צור ונתקלת בבעיה? 02.644.71.81, הקש 9</div>
<div class="info" style="direction:ltr;text-align:left"><a class="tel" href="tel:026447181">02.644.71.81</a><br><a href="mailto:office@zur-tec.com">office@zur-tec.com</a></div>
</div></footer>'''),
 'en': dict(lang='en', dir='ltr', base='/en/knowledge/', site='Tzur Systems', fonts='family=Noto+Sans:wght@200;300;400;500&family=Noto+Sans+Hebrew:wght@200;300;400;500',
   extra_css='<link rel="stylesheet" href="/assets/en.css?v=4">', draft='Draft for approval. This page is not in the menu or on Google.',
   pdf='Download as PDF', back='All of the Knowledge Center', share='You may share it in full, crediting the source',
   contact_btn='Talk to our team', contact='/en/contact/', bsd='בס"ד',
   header='''<header class="top"><div class="wrap">
<a class="brand" href="/en/"><img src="/assets/symbol.svg" alt=""><span>Tzur</span></a>
<nav class="nav" aria-label="Main navigation"><a href="/en/batteries/">Batteries</a><a href="/en/solar/">Solar Systems</a><a href="/en/calculator/">Calculator</a><a href="/en/faq/">Q&A</a><a href="/en/about/">About</a><a href="/en/contact/">Contact</a></nav>
<a class="lang" href="{other}" hreflang="he">עברית</a>
<a class="phone" href="tel:026447181">02.644.71.81</a>
<details class="menu"><summary>Menu</summary><div class="menu-list"><a href="/en/">Home</a><a href="/en/batteries/">Batteries</a><a href="/en/solar/">Solar Systems</a><a href="/en/calculator/">Calculator</a><a href="/en/faq/">Q&A</a><a href="/en/about/">About</a><a href="/en/contact/">Contact</a><a href="tel:026447181" style="color:#E6C992">02.644.71.81</a></div></details>
</div></header>''',
   footer='''<footer class="foot"><div class="wrap">
<a href="/en/"><img src="/assets/logo.svg" alt="Tzur Advanced Electrical Systems"></a>
<div class="info">Tzur Advanced Electrical Systems Ltd.<br>67 Midbar Sinai St., Jerusalem<br>Already a Tzur customer? For technical support, call 02.644.71.81 and press 9.</div>
<div class="info" style="direction:ltr;text-align:left"><a class="tel" href="tel:026447181">02.644.71.81</a><br><a href="mailto:office@zur-tec.com">office@zur-tec.com</a></div>
</div></footer>'''),
}

def head(lg, title, desc, url):
    l = L[lg]
    robots = '<meta name="robots" content="noindex,nofollow">\n' if is_draft(url) else ''
    return f'''<!doctype html>
<html lang="{l['lang']}" dir="{l['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{robots}<title>{title} | {l['site']}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://zur-tec.com/assets/img/hero.webp">
<link rel="canonical" href="https://zur-tec.com{url}">
<meta name="theme-color" content="#060709">
<link rel="icon" href="/favicon.ico">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{l['fonts']}&display=swap">
<link rel="stylesheet" href="/assets/zur.css?v=1">
<link rel="stylesheet" href="/assets/extra.css?v=2">
{l['extra_css']}
<link rel="stylesheet" href="/assets/hub.css?v=5">
{GA}
</head>
<body>
'''

def shell(lg, url, other, title, desc, main):
    l = L[lg]
    draft = f'<div class="hub-draft">{l["draft"]}</div>\n' if is_draft(url) else ''
    printhead = '<div class="print-only wm" aria-hidden="true"><img src="/assets/hub/watermark.png" alt=""></div>' + f'<div class="print-only print-head"><img src="/assets/hub/logo-print.png" alt="צור מערכות"><span>{l["bsd"]}</span></div>'
    hdr = l['header'].format(other=other)
    if not is_draft(url):  # אחרי האישור: מרכז הידע גם בתפריט של דפי המרכז
        hdr = hdr.replace('<a href="/עונים-כהלכה/">עונים כהלכה</a>', '<a href="/עונים-כהלכה/">עונים כהלכה</a><a href="/מרכז-הידע/">מרכז הידע</a>').replace('<a href="/en/faq/">Q&A</a>', '<a href="/en/faq/">Q&A</a><a href="/en/knowledge/">Knowledge</a>')
    return (head(lg, title, desc, url) + draft + hdr +
            f'\n<main>\n{printhead}\n{main}\n</main>\n' + l['footer'] +
            '\n<script src="/assets/motion.js?v=1"></script>\n</body>\n</html>\n')

RW = {'he': ('המשך קריאה', 'כל המאמרים', 'לקריאה ←'), 'en': ('Keep reading', 'All articles', 'Read →')}
def related(lg, A):
    pool = (HE.KNOCK, HE.SIX, HE.PANELS) + tuple(MHE.ARTICLES) if lg == 'he' else (EN.KNOCK, EN.SIX, EN.PANELS) + tuple(MEN.ARTICLES)
    if DRAFT and A['slug'] in PUBLIC: pool = tuple(x for x in pool if x['slug'] in PUBLIC)   # דף פתוח לא מפנה לדף נסתר
    slugs = [x['slug'] for x in pool]
    i = slugs.index(A['slug'])
    picks = [pool[(i + k) % len(pool)] for k in range(1, min(4, len(pool)))]
    l = L[lg]; h, allx, go = RW[lg]
    cards = ''.join(f'<a class="hub-card" href="{l["base"]}{x["slug"]}/"><span class="t">{x["label"].split(" · ")[0]}</span><h3>{x["title"]}</h3><span class="go">{go}</span></a>' for x in picks)
    return f'<div class="hub-related no-print"><h2><span class="k">{h}</span><a href="{l["base"]}">{allx}</a></h2><div class="hub-cards">{cards}</div></div>'

def article(lg, A, other):
    l = L[lg]
    url = l['base'] + A['slug'] + '/'
    main = f'''<section class="page-head hub-wrap"><p class="label">{A['label']}</p>
<h1 class="hero-title" style="font-size:clamp(44px,6.5vw,88px);margin-top:14px">{A['h1']}</h1>
<p class="lead" style="margin-top:20px">{A['lead']}</p>
<div class="hub-meta no-print"><a href="/assets/hub/{A['pdf']}" download>{l['pdf']}</a><a href="{l['base']}">{l['back']}</a><span>{l['share']}</span></div></section>
<section class="hub-wrap hub-body">
{A['body']}
{related(lg, A)}
<div class="hub-cta"><h2>{A['cta_h']}</h2><p>{A['cta_p']}</p>
<div class="btns" style="justify-content:center"><a class="btn btn-p" href="{l['contact']}">{l['contact_btn']}</a><a class="btn" href="mailto:office@zur-tec.com">office@zur-tec.com</a><a class="btn" href="tel:026447181" style="direction:ltr">02.644.71.81</a></div>
<p class="print-only" style="margin:8px 0 0;direction:ltr">office@zur-tec.com · 02.644.71.81 · zur-tec.com</p></div>
<p class="hub-fine">{A['fine']}</p>
</section>'''
    return url, shell(lg, url, other, A['title'], A['desc'], main)

def index(lg, I, other):
    l = L[lg]
    url = l['base']
    cards = ''
    for t, h, p, href, go in I['cards']:
        href = href if href.startswith('/') else l['base'] + href + '/'
        cards += f'<a class="hub-card rv" href="{href}"><span class="t">{t}</span><h3>{h}</h3><p>{p}</p><span class="go">{go} ←</span></a>' if lg == 'he' else f'<a class="hub-card rv" href="{href}"><span class="t">{t}</span><h3>{h}</h3><p>{p}</p><span class="go">{go} →</span></a>'
    arrow = '←' if lg == 'he' else '→'
    more = ''.join(f'<a class="hub-card rv" href="{l["base"]}{slug}/"><span class="t">{t}</span><h3>{h}</h3><p>{p}</p><span class="go">{I["go"]} {arrow}</span></a>' for t, h, p, slug in I['more'] if slug in PUBLIC or not DRAFT)
    more_sec = f'<section class="sec wrap" style="margin-top:40px"><p class="label">{I["more_label"]}</p><h2 class="h2" style="margin-top:10px">{I["more_h"]}</h2><div class="hub-cards">{more}</div></section>' if more else ''
    main = f'''<section class="page-head wrap"><p class="label">{I['label']}</p>
<h1 class="hero-title" style="font-size:clamp(48px,7vw,96px);margin-top:14px">{I['h1']}</h1>
<p class="lead" style="margin-top:20px;max-width:720px">{I['lead']}</p></section>
<section class="sec wrap"><div class="hub-cards">{cards}</div></section>
{more_sec}'''
    return url, shell(lg, url, other, I['title'], I['desc'], main)

def write(url, html):
    path = os.path.join(ROOT, url.strip('/'), 'index.html')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(html)
    print('wrote', url)

HE.INDEX.update(more=MHE.CARDS, more_label='מאמרי יסוד', more_h='להבין לעומק, נושא אחד בכל פעם.', go='לקריאה')
EN.INDEX.update(more=MEN.CARDS, more_label='Foundation articles', more_h='Go deeper, one topic at a time.', go='Read')
pairs = [(HE.INDEX, EN.INDEX, index), (HE.KNOCK, EN.KNOCK, article), (HE.SIX, EN.SIX, article), (HE.PANELS, EN.PANELS, article)] + [(h, e, article) for h, e in zip(MHE.ARTICLES, MEN.ARTICLES)]
for he, en, fn in pairs:
    he_url = L['he']['base'] + (he['slug'] + '/' if fn is article else '')
    en_url = L['en']['base'] + (en['slug'] + '/' if fn is article else '')
    write(*fn('he', he, en_url))
    write(*fn('en', en, he_url))
