import re, os, sys
sys.path.insert(0, __import__('os').path.dirname(__file__))
from tr import T
R = __import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__), '..', '..'))
PAGES = {'/': '/en/', '/מצברים/': '/en/batteries/', '/מערכות-סולאריות/': '/en/solar/', '/מחשבון/': '/en/calculator/',
         '/עונים-כהלכה/': '/en/faq/', '/אודות/': '/en/about/', '/צור-קשר/': '/en/contact/', '/תודה/': '/en/thanks/'}
SHORT = {k: v for k, v in T.items() if len(k) <= 6}
LONG = sorted([k for k in T if len(k) > 6], key=len, reverse=True)

def translate(h):
    # links
    for he, en in sorted(PAGES.items(), key=lambda x: -len(x[0])):
        if he == '/': continue
        h = h.replace('href="' + he, 'href="' + en).replace("'" + he, "'" + en)
    h = h.replace('href="/"', 'href="/en/"')
    JS = [("b+' '+(b>1?'מצברי':'מצבר')+' ליתיום 15.3 קוט״ש<br>'", "b+' lithium '+(b>1?'batteries':'battery')+' (15.3 kWh)<br>'"),
          ("'ממיר '+inv+' קילוואט':'ממיר מעל 20 קילוואט – נבנה לכם פתרון מיוחד'", "inv+' kW inverter':'Inverter above 20 kW – we will design a custom solution'"),
          ("'בדקתי במחשבון באתר: צריכה בשבת כ-'+need.toFixed(1)+' קוט״ש, הספק שיא כ-'+Math.round(peak)+' וואט. מכשירים: '+list.join(', ')+'. אשמח להצעה מותאמת.'",
           "'I used the calculator on your site: Shabbat consumption about '+need.toFixed(1)+' kWh, peak power about '+Math.round(peak)+' W. Appliances: '+list.join(', ')+'. I would like a tailored quote.'"),
          ("' <small>קוט״ש</small>'", "' <small>kWh</small>'"), ("' <small>וואט</small>'", "' <small>W</small>'")]
    for a, b in JS: h = h.replace(a, b)
    OPT = [('בחרו (לא חובה)','Select (optional)'),('חיפוש בגוגל','Google search'),("ChatGPT או צ'אט אחר",'ChatGPT or another AI chat'),
           ('מודעה בעיתון','Newspaper ad'),('המלצה של חבר או משפחה','Recommendation from friends or family'),('לקוח קיים של צור','Existing Tzur customer'),('אחר','Other'),
           ('דחוף לי, אשמח לקדימות בטיפול','It\'s urgent. Please prioritize my request'),('בחודש הקרוב','Within the next month'),('בחודשים הקרובים','In the coming months'),('רק מבררים בינתיים','Just exploring for now')]
    for he_, en_ in OPT:
        if he_.startswith('בחרו'): h = h.replace('<option value="">'+he_+'</option>', '<option value="">'+en_+'</option>')
        else: h = h.replace('<option>'+he_+'</option>', '<option value="'+he_+'">'+en_+'</option>')
    h = h.replace('איך שמעתם עלינו?', 'How did you hear about us?')
    h = h.replace('מתי תרצו שהמערכת תהיה אצלכם?', 'When would you like your system?')
    h = h.replace('מועד האספקה הסופי נקבע לפי המלאי, ויימסר לכם בשיחה.', "The final delivery date depends on stock. We'll confirm it when we call.")
    h = h.replace('קיבלנו את הפרטים, וסימנו שדחוף לכם. אתם מקבלים קדימות, ויועץ יחזור אליכם בהקדם האפשרי.', "We\\'ve received your details and marked your request as urgent. You have priority, and an advisor will call you as soon as possible.")
    h = h.replace("d.get('source'));return", "d.get('source'));d.set('message',(d.get('message')||'')+'\\n\\nשפת האתר: אנגלית');return")
    PROTECT = ["איך שמעו עלינו: ", "שפת האתר: אנגלית"] + [x for x,_ in OPT[1:]]
    h = re.sub(r'מזגן (\d(?:\.\d+)?) (?:כח סוס|כ״ס)', r'Air conditioner \1 HP', h)
    for k in LONG: h = h.replace(k, T[k])
    for k, v in SHORT.items():
        h = h.replace('>' + k + '<', '>' + v + '<').replace('"' + k + '"', '"' + v + '"')
        h = h.replace('> ' + k + '<', '> ' + v + '<').replace('<small>' + k, '<small>' + v)
        h = h.replace("'" + k + "'", "'" + v + "'").replace("' " + k + "'", "' " + v + "'")
    # direction / lang
    h = h.replace('<html lang="he" dir="rtl">', '<html lang="en" dir="ltr">')
    h = h.replace('direction:ltr;text-align:right;color:#E6C992', 'color:#E6C992')
    h = h.replace('dir="ltr" style="text-align:right"', 'dir="ltr"')
    h = h.replace("toLocaleString('he-IL')", "toLocaleString('en-US')")
    h = h.replace('</head>', '<link rel="stylesheet" href="/assets/en.css?v=4">\n</head>', 1)
    h = h.replace('family=Noto+Sans+Hebrew:wght@200;300;400;500', 'family=Noto+Sans:wght@200;300;400;500&family=Noto+Sans+Hebrew:wght@200;300;400;500')
    return h

def switch(h, other, label):
    a = f'<a class="lang" href="{other}" hreflang="{"he" if label=="עברית" else "en"}">{label}</a>'
    return h.replace('<a class="phone"', a + '\n<a class="phone"', 1)

for he, en in PAGES.items():
    src = R + he + 'index.html'
    h = open(src, encoding='utf-8').read()
    out = switch(translate(h), he, 'עברית')
    alt = f'<link rel="alternate" hreflang="he" href="https://zur-tec.com{he}">\n<link rel="alternate" hreflang="en" href="https://zur-tec.com{en}">\n'
    out = out.replace('</head>', alt + '</head>', 1)
    d = R + en; os.makedirs(d, exist_ok=True)
    open(d + 'index.html', 'w', encoding='utf-8').write(out)
    left = sorted(set(re.findall(r'[֐-׿][֐-׿"׳״\'\- ]*', re.sub(r'<script.*?</script>', lambda m: m.group(0), out, flags=re.S))))
    left = [x for x in left if x.strip() not in ('עברית',)]
    if left: print(en, left[:40])
