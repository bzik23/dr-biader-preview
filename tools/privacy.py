# run from the repo root: python -X utf8 tools/privacy.py   (rerun after any change to the home header/menu/footer/CSS)
import re,os
H=open('peach-original/index.html',encoding='utf-8').read().replace('\r\n','\n')
base_css=re.search(r"\ncss='''(.*?)'''",open('tools/breast_lift.py',encoding='utf-8').read(),re.S).group(1)
def ab(x):
    x=x.replace('href="botox/','href="../botox/').replace('href="breast-lift/','href="../breast-lift/').replace('href="nose-surgery/','href="../nose-surgery/').replace('href="privacy/"','href="./"')
    x=x.replace('../img/','../../img/').replace('../media/','../../media/')
    return re.sub(r'href="#(?!wa|")([\w-]+)"',r'href="../#\1"',x)
def cut(s,a,b): i=s.index(a); return s[i:s.index(b,i)]
T='מדיניות פרטיות | ד״ר ביאדר בלאל, כירורג פלסטי'; D='איזה מידע נאסף באתר של ד״ר ביאדר בלאל, למה הוא משמש, למי הוא עשוי לעבור ואיך אפשר לעיין בו או לתקן אותו.'
assert len(T)<=60 and len(D)<=120,(len(T),len(D))
k=H.index('</style>',H.index('LAYOUT CONCEPT')); head=re.sub(r'<link rel="preload" as="video"[^>]*>\n','',H[:k])
head=re.sub(r'<meta name="description"[^>]*>\n?','',head)
head=re.sub(r'<title>.*?</title>',lambda m:f'<title>{T}</title>\n<meta name="description" content="{D}">',head)
shell=ab(H[k+8:H.index('<main id="top">')])
foot=ab(cut(H,'  <footer>','<script>\n(function(){\n  "use strict"'))
js=H[H.index('<script>\n(function(){\n  "use strict"'):]
j=js[:js.index('  /* COVERFLOW */')]+'\n})();\n</script>\n'
tail=ab(H[H.index('<button class="a11y-btn"'):])
TEL='<a href="tel:+972503593642" dir="ltr">050-359-3642</a>'; ML='<a href="mailto:Dr.biaderclinic@gmail.com" dir="ltr">Dr.biaderclinic@gmail.com</a>'
def ext(u,t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
S=[
('who','מי אחראי למידע','<p>האתר והמידע שנמסר דרכו הם באחריות המרפאה של ד״ר ביאדר בלאל, מומחה בכירורגיה פלסטית, ברחוב הברזל 11, רמת החייל, תל אביב. בכל שאלה על פרטיות אפשר לפנות אלינו בטלפון '+TEL+' או במייל '+ML+'.</p>'),
('what','איזה מידע נאסף','<p>רק מידע שבחרת למסור לנו, ומעט מידע טכני שנדרש כדי שהאתר יעבוד:</p><ul><li><b>טופס יצירת קשר:</b> שם, טלפון, תחום הפנייה, ומה שנכתב בהודעה.</li><li><b>טלפון, וואטסאפ או מייל:</b> פרטי הקשר שלכם ותוכן הפנייה.</li><li><b>מידע טכני:</b> בכל כניסה לאתר, שירותי האחסון והתוכן החיצוני מקבלים נתונים כמו כתובת IP וסוג הדפדפן.</li></ul>'),
('why','למה המידע משמש','<ul><li>לחזור אליכם ולענות על הפנייה.</li><li>לתאם פגישת ייעוץ.</li><li>לשמור על פעילות תקינה ובטוחה של האתר.</li><li>לעמוד בחובות שחלות עלינו לפי דין.</li></ul><p>השארת פרטים בטופס אינה הרשמה לרשימת דיוור.</p>'),
('choice','מסירת המידע היא מרצון','<p>אין חובה חוקית למסור לנו פרטים דרך האתר. בלי שם וטלפון לא נוכל לחזור אליכם דרך הטופס, ותמיד אפשר להתקשר במקום.</p>'),
('medical','מידע רפואי ותמונות','<p>האתר אינו המקום למסור בו מידע רפואי. מומלץ לא לכתוב בטופס על מחלות, תרופות או טיפולים קודמים, ולא לשלוח תמונות לפני שדיברנו. את הפרטים האלה נכון להעלות בפגישת הייעוץ.</p><p>מידע רפואי שנמסר במסגרת הייעוץ והטיפול כפוף גם לחוק זכויות החולה ולחובת הסודיות הרפואית.</p>'),
('wa','פנייה בוואטסאפ','<p>לחיצה על כפתור הוואטסאפ פותחת שיחה באפליקציה של חברת Meta. מספר הטלפון, שם הפרופיל ותוכן ההודעות עוברים דרך השירות שלה, וחלה עליהם גם '+ext('https://www.whatsapp.com/legal/privacy-policy','מדיניות הפרטיות של וואטסאפ')+'.</p>'),
('third','שירותים של גורמים אחרים','<p>איננו מוכרים מידע אישי. מידע עשוי להגיע לגורמים אלה:</p><ul><li><b>ספקי שירות:</b> אחסון האתר ושירותי הדואר והתקשורת, לצורך הפעלתם.</li><li><b>Google:</b> הגופנים באתר והמפה בתחתית העמוד נטענים מהשרתים של Google, שמקבלת נתונים טכניים וייתכן שתשתמש בעוגיות במסגרת המפה. ראו '+ext('https://policies.google.com/privacy?hl=iw','מדיניות הפרטיות של Google')+'.</li><li><b>רשתות חברתיות וניווט:</b> קישורים לאינסטגרם, לפייסבוק, ליוטיוב ולוויז מובילים לאתרים שפועלים לפי מדיניות משלהם.</li><li><b>רשויות:</b> כאשר הדין מחייב אותנו למסור מידע.</li></ul><p>חלק מהשירותים האלה שומרים מידע בשרתים מחוץ לישראל.</p>'),
('cookies','עוגיות ושמירה בדפדפן','<p>האתר עצמו אינו משתמש בעוגיות פרסום או בכלי מעקב וסטטיסטיקה. הבחירות שלכם בתפריט הנגישות נשמרות בדפדפן שלכם בלבד, כדי שלא יהיה צורך לבחור אותן שוב, ואפשר למחוק אותן דרך הגדרות הדפדפן.</p>'),
('keep','שמירה ואבטחה','<p>פרטי הפנייה נשמרים כל עוד הם נדרשים לטיפול בה או לפי חובה שבדין. אנחנו פועלים להגן על המידע ולהגביל את הגישה אליו למי שזקוק לו לצורך עבודתו. עם זאת, אין מערכת מקוונת שחסינה לחלוטין.</p>'),
('rights','הזכויות שלכם','<p>לפי חוק הגנת הפרטיות אפשר לבקש לעיין במידע שנשמר עליך, ולבקש לתקן או למחוק מידע שאינו נכון, שלם, ברור או מעודכן. כדי לשמור על המידע, ייתכן שנבקש לוודא את זהות הפונה.</p><p>אפשר גם לפנות אל '+ext('https://www.gov.il/he/departments/the_privacy_protection_authority','הרשות להגנת הפרטיות')+'.</p>'),
('minors','פניות בנוגע לילדים','<p>האתר מציג גם טיפולים לילדים. פנייה בנוגע לקטין או לקטינה צריכה להגיע מהורה או מאפוטרופוס.</p>'),
('changes','עדכונים ויצירת קשר','<p>אם נשנה את אופן השימוש במידע, נעדכן את העמוד הזה ואת התאריך שבראשו. לכל שאלה או בקשה: '+TEL+', '+ML+', או במרפאה ברחוב הברזל 11, רמת החייל, תל אביב.</p>'),
]
toc=''.join(f'<li><a href="#p-{i}">{t}</a></li>' for i,t,_ in S)
secs=''.join(f'\n        <section id="p-{i}" aria-labelledby="ph-{i}"><h2 id="ph-{i}">{t}</h2>{b}</section>' for i,t,b in S)
main=f'''<main id="top">
    <section class="pv"><div class="wrap">
      <header class="pv-top">
        <nav class="tp-crumb" aria-label="מיקום באתר"><a href="../">דף הבית</a><span aria-hidden="true">/</span><span aria-current="page">מדיניות פרטיות</span></nav>
        <h1>מדיניות פרטיות</h1>
        <p class="lead">הפרטיות שלכם חשובה לנו, בדיוק כמו בחדר הייעוץ. כאן מוסבר איזה מידע נאסף באתר, למה הוא משמש ומה הזכויות שלכם.</p>
        <p class="pv-date">עדכון אחרון: 26 בדצמבר 2026</p>
      </header>
      <div class="pv-grid">
        <nav class="pv-toc" aria-labelledby="pvToc"><h2 id="pvToc">בעמוד הזה</h2><ul>{toc}</ul></nav>
        <div class="pv-body">{secs}
        </div>
      </div>
    </div></section>
  </main>
'''
css=base_css+'''
/* ===== privacy page ===== */
.pv{padding-block:clamp(120px,11vw,168px) clamp(64px,8vw,110px);background:linear-gradient(var(--surface-2),var(--bg) 460px)}
.pv .wrap{max-width:1180px}
.pv-top{position:static;padding-bottom:clamp(28px,3.4vw,44px);border-bottom:1px solid rgba(194,154,74,.55)}
.pv-top h1{font-size:clamp(2.4rem,4.6vw,3.7rem);line-height:1.12}
.pv-top .lead{margin-top:1rem;max-width:58ch;text-wrap:pretty}.pv-date{margin-top:1rem;color:var(--muted);font-size:1rem}
.pv-grid{display:grid;grid-template-columns:250px minmax(0,1fr);gap:clamp(36px,6vw,92px);align-items:start;margin-top:clamp(30px,3.6vw,50px)}
.pv-toc{position:sticky;top:112px}.pv-toc h2{font-size:1.25rem;margin-bottom:.7rem}
.pv-toc ul{list-style:none;margin:0;padding:0}.pv-toc a{display:block;padding:.42rem 0;font-size:1.02rem;line-height:1.4;color:var(--muted);transition:color .25s}.pv-toc a:hover{color:var(--mauve-deep)}
.pv a:focus-visible{outline:2px solid var(--mauve-deep);outline-offset:3px}
.pv-body{max-width:68ch}.pv-body section{scroll-margin-top:112px}.pv-body section+section{margin-top:2.5rem}
.pv-body h2{font-size:clamp(1.45rem,2vw,1.75rem);line-height:1.25;margin-bottom:.6rem}
.pv-body p,.pv-body li{font-size:1.12rem;line-height:1.72;text-wrap:pretty}.pv-body p+p,.pv-body ul+p{margin-top:.8rem}
.pv-body ul{margin:.5rem 0 0;padding-inline-start:1.2rem}.pv-body li{padding:.2rem 0}.pv-body li::marker{color:#C29A4A}
.pv-body a[dir=ltr]{white-space:nowrap}
.pv-body a{color:var(--mauve-deep);text-decoration:underline;text-underline-offset:4px}
@media (max-width:900px){.pv-grid{grid-template-columns:1fr}.pv-toc{position:static;padding-bottom:1.6rem;border-bottom:1px solid var(--line)}.pv-toc a{padding:.6rem 0}}
@media (min-width:560px) and (max-width:900px){.pv-toc ul{columns:2;column-gap:2rem}}
'''
o=ab(head)+css+'</style>\n'+shell+main+foot+j+tail
os.makedirs('peach-original/privacy',exist_ok=True); open('peach-original/privacy/index.html','w',encoding='utf-8',newline='\n').write(o)
ids=set(re.findall(r'\bid="([^"]+)"',o)); print('dead anchors',[a for a in set(re.findall(r'href="#([\w-]+)"',o)) if a not in ids],'emdash','—' in main)
print('missing',[u for u in set(re.findall(r'(?:src|poster|data-src)="(\.\./[^"]+)"',o)) if not os.path.exists('peach-original/privacy/'+u)])
