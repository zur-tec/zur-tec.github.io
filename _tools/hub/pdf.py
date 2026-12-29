# יוצר את קובצי ה-PDF מהדפים (דורש שרת מקומי: python3 -m http.server 8765 מתיקיית האתר, וגופני Noto ב-_pdftmp/f)
import os,subprocess
ff=''
for w in (200,300,400,500):
    ff+=f"@font-face{{font-family:'Noto Sans Hebrew';font-weight:{w};src:url('/_pdftmp/f/noto-sans-hebrew-hebrew-{w}-normal.woff2');unicode-range:U+0590-05FF,U+FB1D-FB4F}}\n"
    ff+=f"@font-face{{font-family:'Noto Sans Hebrew';font-weight:{w};src:url('/_pdftmp/f/noto-sans-hebrew-latin-{w}-normal.woff2');unicode-range:U+0000-00FF,U+2000-206F,U+20AA,U+2190-21FF}}\n"
    ff+=f"@font-face{{font-family:'Noto Sans';font-weight:{w};src:url('/_pdftmp/f/noto-sans-hebrew-latin-{w}-normal.woff2')}}\n"
jobs=[('מרכז-הידע/שאלות-שמפילות-מוכרים','knockout-questions-he.pdf'),('en/knowledge/knockout-questions','knockout-questions-en.pdf'),('מרכז-הידע/שש-שאלות-לפני-שקונים-מצבר','six-questions-he.pdf'),('מרכז-הידע/פאנלים-או-עוד-מצבר','panels-or-batteries-he.pdf'),('en/knowledge/six-questions','six-questions-en.pdf'),('en/knowledge/panels-or-batteries','panels-or-batteries-en.pdf')]
import sys; sys.path.insert(0,'_tools/hub'); import more_he as MHE, more_en as MEN
for h,e in zip(MHE.ARTICLES, MEN.ARTICLES):
    jobs += [('מרכז-הידע/'+h['slug'], h['pdf']), ('en/knowledge/'+e['slug'], e['pdf'])]
only = sys.argv[1:]
if only: jobs = [j for j in jobs if any(o in j[1] for o in only)]
for src,pdf in jobs:
    h=open(src+'/index.html',encoding='utf-8').read().replace('</head>','<style>'+ff+'</style></head>')
    tmp='_pdftmp/'+pdf.replace('.pdf','.html'); open(tmp,'w',encoding='utf-8').write(h)
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer','--virtual-time-budget=5000','--print-to-pdf=assets/hub/'+pdf,'http://localhost:8765/'+tmp],capture_output=True)
    print(pdf, subprocess.run(['pdfinfo','assets/hub/'+pdf],capture_output=True,text=True).stdout.split('Pages:')[1].split()[0])
