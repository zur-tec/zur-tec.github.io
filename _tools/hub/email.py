# -*- coding: utf-8 -*-
"""מייצר גרסת מייל (HTML עם עיצוב בתוך השורות) לכל מאמר, לשליחה ללקוח בגוף המייל.
פלט: _tools/hub/email/<name>.html  (הלוגו מצורף במייל כתמונה בשורה: cid:att0)"""
import os, sys, re
from bs4 import BeautifulSoup
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import content_he as HE, content_en as EN, more_he as MHE, more_en as MEN

GOLD = '#8A6238'; INK = '#111214'; SOFT = '#3A3C41'; LINE = '#E2E2DF'
FONT = "Arial,'Noto Sans Hebrew',sans-serif"

def convert(body, rtl):
    al = 'right' if rtl else 'left'
    s = BeautifulSoup(body, 'html.parser')
    for t in s.select('ol.hub-k'):
        rows=''
        for i, li in enumerate(t.find_all('li', recursive=False), 1):
            h=li.find('h3').decode_contents(); why=li.select_one('p.hub-why'); fl=li.select_one('p.hub-flag')
            wb=why.find('b').extract().decode_contents(); fb=fl.find('b').extract().decode_contents()
            rows += (f'<div style="border-top:1px solid {LINE};padding:16px 0"><div style="font-size:12px;color:{GOLD}">{i:02d}</div>'
                     f'<div style="font-size:19px;color:{INK};margin:4px 0 10px;line-height:1.35">{h}</div>'
                     f'<div style="font-size:12px;color:{GOLD}">{wb}</div><div style="font-size:15px;color:{SOFT};line-height:1.65;margin:2px 0 10px">{why.decode_contents()}</div>'
                     f'<div style="border-{"right" if rtl else "left"}:3px solid #B03A36;padding:4px 12px"><div style="font-size:12px;color:#B03A36">{fb}</div><div style="font-size:14px;color:{INK}">{fl.decode_contents()}</div></div></div>')
        t.replace_with(BeautifulSoup(rows, 'html.parser'))
    for t in s.select('div.hub-score'):
        cells=''.join(f'<td width="33%" style="vertical-align:top;padding:12px;border:1px solid {LINE}"><div style="font-size:22px;color:{INK}">{d.find("b").decode_contents()}</div><div style="font-size:13px;color:{SOFT}">{d.find("span").decode_contents()}</div></td>' for d in t.find_all('div', recursive=False))
        t.replace_with(BeautifulSoup(f'<table role="presentation" width="100%" cellpadding="0" cellspacing="6" style="margin:10px 0"><tr>{cells}</tr></table>', 'html.parser'))
    for t in s.select('span.k'):
        t.attrs = {'style': f'display:block;font-size:12px;letter-spacing:1px;color:{GOLD};font-weight:normal;margin-bottom:4px'}
    for t in s.find_all('h2'):
        t.attrs = {'style': f'font-size:22px;font-weight:normal;color:{INK};margin:30px 0 10px;line-height:1.3'}
    for t in s.select('p.hub-short'):
        t.attrs = {'style': f'font-size:19px;color:{INK};border-top:1px solid #E6C992;border-bottom:1px solid {LINE};padding:14px 0;margin:18px 0;line-height:1.45'}
    for t in s.select('p.hub-note'):
        t.attrs = {'style': f'font-size:13px;color:{SOFT};background:#F6F6F4;padding:12px 14px;margin:12px 0;line-height:1.6'}
    for t in s.select('ol.hub-qs, ol.hub-steps'):
        rows = ''
        for i, li in enumerate(t.find_all('li', recursive=False), 1):
            inner = li.find('div').decode_contents()
            rows += f'<tr><td style="width:34px;vertical-align:top;font-size:24px;color:{GOLD};padding:10px 0;border-top:1px solid {LINE}">{i}</td><td style="vertical-align:top;padding:10px 0;border-top:1px solid {LINE};font-size:15px;line-height:1.6;color:{SOFT}">{inner}</td></tr>'
        t.replace_with(BeautifulSoup(f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-collapse:collapse;margin:8px 0">{rows}</table>', 'html.parser'))
    for grid in s.select('div.hub-stats, div.hub-items, div.hub-vs'):
        kids = grid.find_all('div', recursive=False)
        rows = ''
        for i in range(0, len(kids), 2):
            cells = ''
            for k in kids[i:i+2]:
                cls = k.get('class') or []
                if 'hub-stat' in cls:
                    b = k.find('b').decode_contents(); sp = k.find('span').decode_contents()
                    color = '#2F6B4F' if 'g' in cls else INK
                    inner = f'<div style="font-size:28px;color:{color};line-height:1.1">{b}</div><div style="font-size:13px;color:{SOFT};margin-top:4px">{sp}</div>'
                elif grid.get('class') == ['hub-vs']:
                    parts = k.find_all('div', recursive=False)
                    inner = (f'<div style="font-size:12px;color:{GOLD}">{parts[0].decode_contents()}</div>'
                             f'<div style="font-size:26px;color:{INK};margin:4px 0">{parts[1].decode_contents()}</div>'
                             f'<div style="font-size:13px;color:{SOFT}">{parts[2].decode_contents()}</div>'
                             f'<div style="font-size:13px;color:{SOFT};border-top:1px solid {LINE};margin-top:8px;padding-top:8px;line-height:1.5">{parts[3].decode_contents()}</div>')
                    inner = f'<div style="background:#F6F6F4;padding:14px;border:1px solid {"#C9A876" if "on" in cls else LINE}">{inner}</div>'
                else:
                    h = k.find('h3'); p = k.find('p')
                    inner = f'<div style="font-size:15px;font-weight:bold;color:{INK};margin-bottom:4px">{h.decode_contents()}</div><div style="font-size:14px;color:{SOFT};line-height:1.55">{p.decode_contents()}</div>'
                cells += f'<td width="50%" style="vertical-align:top;padding:10px 6px;border-top:1px solid {LINE}">{inner}</td>'
            if len(kids[i:i+2]) == 1:
                cells += '<td width="50%"></td>'
            rows += f'<tr>{cells}</tr>'
        grid.replace_with(BeautifulSoup(f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-collapse:collapse;margin:10px 0">{rows}</table>', 'html.parser'))
    for wrap in s.select('div.tablewrap'):
        wrap.unwrap()
    for t in s.select('table.hub-table'):
        t.attrs = {'width': '100%', 'cellpadding': '0', 'cellspacing': '0', 'style': 'border-collapse:collapse;margin:10px 0;font-size:14px'}
        for th in t.find_all('th'):
            th.attrs = {'style': f'text-align:{al};padding:8px 6px;border-bottom:2px solid {GOLD};color:{INK}'}
        for tr in t.find_all('tr'):
            for j, td in enumerate(tr.find_all('td')):
                td.attrs = {'style': f'padding:8px 6px;border-bottom:1px solid {LINE};vertical-align:top;color:{SOFT if j == 0 else INK}' + (f';border-inline-start:1px solid {LINE};height:22px' if j and not td.text.strip() else '')}
    for t in s.find_all('h3'):
        if not t.get('style'):
            t.attrs = {'style': f'font-size:16px;color:{INK};margin:0 0 4px'}
    for t in s.find_all('p'):
        if not t.get('style'):
            t.attrs = {'style': f'font-size:15px;line-height:1.65;color:{SOFT};margin:0 0 12px'}
    for t in s.find_all('strong'):
        t.attrs = {'style': f'color:{INK}'}
    for t in s.select('span.m'):
        t.attrs = {'style': 'direction:ltr;unicode-bidi:isolate;white-space:nowrap'}
    for t in s.find_all('b'):
        if not t.get('style'):
            t.attrs = {'style': f'color:{GOLD};font-weight:normal'}
    return str(s)

def mail(A, lg, page_url):
    rtl = lg == 'he'
    d = 'rtl' if rtl else 'ltr'; al = 'right' if rtl else 'left'
    h1 = re.sub('<br>', ' ', A['h1'])
    greet = 'שלום,' if rtl else 'Hello,'
    intro = ('כמו שדיברנו, הנה המידע. אפשר לקרוא כאן במייל, או בדף באתר:' if rtl else 'As discussed, here is the information. You can read it right here, or on our website:')
    web = 'לקריאה באתר' if rtl else 'Read on our website'
    ask = ('שאלה? פשוט השיבו למייל הזה, או התקשרו 02-644-7181.' if rtl else 'Questions? Just reply to this email, or call 02-644-7181.')
    body = convert(A['body'], rtl)
    return f'''<div dir="{d}" style="direction:{d};text-align:{al};font-family:{FONT};color:{INK};max-width:640px">
<p style="font-size:15px;color:{INK};margin:0 0 8px">{greet}</p>
<p style="font-size:15px;color:{SOFT};margin:0 0 18px">{intro} <a href="{page_url}" style="color:{GOLD}">{web}</a></p>
<div style="border-top:1px solid #E6C992;padding-top:16px">
<div style="font-size:11px;color:{SOFT};margin-bottom:6px">בס"ד</div>
<img src="cid:att0" alt="צור מערכות" width="150" style="display:block;width:150px;height:auto;margin-bottom:14px">
<div style="font-size:12px;letter-spacing:1px;color:{GOLD}">{A['label']}</div>
<h1 style="font-size:28px;font-weight:normal;color:{INK};margin:6px 0 8px;line-height:1.2">{h1}</h1>
<p style="font-size:16px;color:{SOFT};margin:0 0 6px;line-height:1.6">{A['lead']}</p>
{body}
<div style="border:1px solid #C9A876;padding:16px;margin:26px 0 12px;text-align:center">
<div style="font-size:20px;color:{INK}">{A['cta_h']}</div>
<div style="font-size:14px;color:{SOFT};margin:6px 0">{A['cta_p']}</div>
<div style="font-size:14px;direction:ltr"><a href="mailto:office@zur-tec.com" style="color:{GOLD}">office@zur-tec.com</a> · <a href="tel:026447181" style="color:{GOLD}">02-644-7181</a> · <a href="https://zur-tec.com" style="color:{GOLD}">zur-tec.com</a></div></div>
<p style="font-size:12px;color:#6B6E74;line-height:1.6;margin:10px 0 0">{A['fine']}</p>
</div>
<p style="font-size:15px;color:{SOFT};margin:18px 0 0">{ask}</p>
</div>'''

out = os.path.join(HERE, 'email'); os.makedirs(out, exist_ok=True)
for A, lg, url, name in [
    (HE.KNOCK, 'he', 'https://zur-tec.com/מרכז-הידע/שאלות-שמפילות-מוכרים/', 'knockout-questions-he'),
    (EN.KNOCK, 'en', 'https://zur-tec.com/en/knowledge/knockout-questions/', 'knockout-questions-en'),
    (HE.SIX, 'he', 'https://zur-tec.com/מרכז-הידע/שש-שאלות-לפני-שקונים-מצבר/', 'six-questions-he'),
    (HE.PANELS, 'he', 'https://zur-tec.com/מרכז-הידע/פאנלים-או-עוד-מצבר/', 'panels-or-batteries-he'),
    (EN.SIX, 'en', 'https://zur-tec.com/en/knowledge/six-questions/', 'six-questions-en'),
    (EN.PANELS, 'en', 'https://zur-tec.com/en/knowledge/panels-or-batteries/', 'panels-or-batteries-en')] + \
    [x for h, e in zip(MHE.ARTICLES, MEN.ARTICLES) for x in ((h, 'he', 'https://zur-tec.com/מרכז-הידע/' + h['slug'] + '/', h['pdf'][:-4]), (e, 'en', 'https://zur-tec.com/en/knowledge/' + e['slug'] + '/', e['pdf'][:-4]))]:
    open(os.path.join(out, name + '.html'), 'w', encoding='utf-8').write(mail(A, lg, url))
    print(name)
