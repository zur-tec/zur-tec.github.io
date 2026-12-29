# -*- coding: utf-8 -*-
"""מוסיף הפניות למרכז הידע בכל האתר: קישור בתפריט, קישור בכותרת התחתונה, ופס "להבין לעומק" בדפים המרכזיים.
להריץ רק אחרי ששני השותפים אישרו את מרכז הידע ו-DRAFT=False ב-build.py:
    python3 _tools/hub/promote.py          (מבצע)
    python3 _tools/hub/promote.py --dry    (רק מראה מה ישתנה)
להריץ שוב אחרי כל בנייה מחדש של האתר האנגלי (_tools/en/build.py), כי היא דורסת את הדפים. ההרצה בטוחה לחזרה: מה שכבר הוכנס לא נכנס פעמיים.
"""
import os, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import more_he as MHE, more_en as MEN, content_he as HE, content_en as EN
DRY = '--dry' in sys.argv
# אותה רשימה כמו PUBLIC ב-build.py: מפנים רק לדפים פתוחים. כשפותחים הכול: PUBLIC = None
PUBLIC = {'שאלות-שמפילות-מוכרים', 'שש-שאלות-לפני-שקונים-מצבר', 'פאנלים-או-עוד-מצבר', 'knockout-questions', 'six-questions', 'panels-or-batteries'}
def pick(pool, slugs):
    if PUBLIC is None: return slugs
    a = [s for s in slugs if s in PUBLIC]
    return (a + [x['slug'] for x in pool if x['slug'] in PUBLIC and x['slug'] not in a])[:3]
MARK = '<!--hub-->'

def by(pool, slug):
    return next(x for x in pool if x['slug'] == slug)

HP = (HE.KNOCK, HE.SIX, HE.PANELS) + tuple(MHE.ARTICLES)
EP = (EN.KNOCK, EN.SIX, EN.PANELS) + tuple(MEN.ARTICLES)
# דף -> המאמרים שמופיעים בו (לפי הסדר)
HE_PAGES = {
 'index.html': ['שאלות-שמפילות-מוכרים', 'שש-שאלות-לפני-שקונים-מצבר', 'כמה-מצברים-צריך-לשבת'],
 'מצברים/index.html': ['עומק-פריקה', 'סוגי-מצברים', 'כמה-שנים-מחזיק-מצבר'],
 'מערכות-סולאריות/index.html': ['פאנלים-או-עוד-מצבר', 'אוף-גריד-או-היברידי', 'חשמל-AC-ו-DC'],
 'מחשבון/index.html': ['כמה-מצברים-צריך-לשבת', 'מה-זה-ממיר', 'מילון-מושגים'],
 'חשמל-כשר-לשבת/index.html': ['מה-זה-מערכת-אגירה', 'מצברים-מול-גנרטור', 'שש-שאלות-לפני-שקונים-מצבר'],
 'עונים-כהלכה/index.html': ['מילון-מושגים', 'שאלות-שמפילות-מוכרים', 'איפה-מתקינים-מערכת'],
 'אודות/index.html': ['שאלות-שמפילות-מוכרים', 'מצברים-מול-גנרטור', 'מה-זה-מערכת-אגירה'],
 'סרטוני-הדרכה/index.html': ['אוף-גריד-או-היברידי', 'איפה-מתקינים-מערכת', 'מה-זה-ממיר'],
}
EN_PAGES = {
 'en/index.html': ['knockout-questions', 'six-questions', 'sizing'],
 'en/batteries/index.html': ['depth-of-discharge', 'battery-types', 'battery-life'],
 'en/solar/index.html': ['panels-or-batteries', 'off-grid-or-hybrid', 'ac-and-dc'],
 'en/calculator/index.html': ['sizing', 'inverter', 'glossary'],
 'en/faq/index.html': ['glossary', 'knockout-questions', 'placement'],
 'en/about/index.html': ['knockout-questions', 'batteries-vs-generator', 'home-storage'],
}

def strip(lg, slugs):
    pool, base = (HP, '/מרכז-הידע/') if lg == 'he' else (EP, '/en/knowledge/')
    k, h, allx, go = (('מרכז הידע', 'להבין לעומק, לפני שמחליטים.', 'לכל מרכז הידע ←', 'לקריאה ←') if lg == 'he'
                      else ('Knowledge Center', 'Understand it before you decide.', 'All of the Knowledge Center →', 'Read →'))
    cards = ''.join(f'<a class="hub-card rv" href="{base}{x["slug"]}/"><span class="t">{x["label"].split(" · ")[0]}</span><h3>{x["title"]}</h3><span class="go">{go}</span></a>'
                    for x in (by(pool, s) for s in pick(pool, slugs)))
    return (f'{MARK}<link rel="stylesheet" href="/assets/hub.css?v=5"><section class="sec wrap hub-promo"><p class="label">{k}</p>'
            f'<h2 class="h2" style="margin-top:10px">{h}</h2><div class="hub-cards" style="grid-template-columns:repeat(3,minmax(0,1fr))">{cards}</div>'
            f'<p style="margin-top:22px"><a href="{base}" style="color:#E6C992">{allx}</a></p></section>\n')

NAV = [('<a href="/עונים-כהלכה/">עונים כהלכה</a>', '<a href="/עונים-כהלכה/">עונים כהלכה</a><a href="/מרכז-הידע/">מרכז הידע</a>'),
       ('<a href="/en/faq/">Q&A</a>', '<a href="/en/faq/">Q&A</a><a href="/en/knowledge/">Knowledge</a>'),
       ('<a href="/en/faq/">Q&amp;A</a>', '<a href="/en/faq/">Q&amp;A</a><a href="/en/knowledge/">Knowledge</a>')]
FOOT = [('<a href="mailto:office@zur-tec.com">office@zur-tec.com</a></div>', '<a href="mailto:office@zur-tec.com">office@zur-tec.com</a><br><a href="/מרכז-הידע/">מרכז הידע של צור</a></div>', 'he'),
        ('<a href="mailto:office@zur-tec.com">office@zur-tec.com</a></div>', '<a href="mailto:office@zur-tec.com">office@zur-tec.com</a><br><a href="/en/knowledge/">Tzur Knowledge Center</a></div>', 'en')]

changed = 0
for path in sorted(glob.glob(os.path.join(ROOT, '**', 'index.html'), recursive=True)):
    rel = os.path.relpath(path, ROOT)
    if rel.startswith('_') or rel.startswith('מרכז-הידע') or rel.startswith('en/knowledge'):
        continue  # דפי המרכז עצמם נבנים ב-build.py
    s = o = open(path, encoding='utf-8').read()
    lg = 'en' if rel.startswith('en/') else 'he'
    if '/מרכז-הידע/">מרכז הידע</a>' not in s and '/en/knowledge/">Knowledge</a>' not in s:
        for a, b in NAV:
            s = s.replace(a, b)
    for a, b, l in FOOT:
        if l == lg and 'מרכז הידע של צור</a>' not in s and 'Tzur Knowledge Center</a>' not in s:
            s = s.replace(a, b, 1)
    pages = HE_PAGES if lg == 'he' else EN_PAGES
    if rel in pages and MARK not in s:
        s = s.replace('<footer class="foot">', strip(lg, pages[rel]) + '<footer class="foot">', 1)
    if s != o:
        changed += 1
        print(('ישתנה: ' if DRY else 'עודכן: ') + rel, '(+פס)' if MARK in s and MARK not in o else '')
        if not DRY:
            open(path, 'w', encoding='utf-8').write(s)
print('סה"כ', changed, 'דפים')
