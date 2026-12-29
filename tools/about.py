# run from the repo root: python -X utf8 tools/about.py   (rerun after any change to the home header/menu/footer/CSS)
# shares the parts of the treatment pages; importing them also rebuilds those pages
import re,os,json
import treatments as X
from links import rel,meta
SL='about'; KEEP=('path','taipei','clinic')
def ab(x): return rel(x,SL,KEEP)
T='אודות ד״ר ביאדר בלאל | מומחה בכירורגיה פלסטית'; D='ד״ר ביאדר בלאל: לימודי רפואה בירושלים, התמחות בשיבא, תת-התמחות בטאיפיי ומרפאה פרטית ברמת החייל בתל אביב.'
assert len(T)<=60 and len(D)<=120,(len(T),len(D))
PATH=[('ירושלים','לימודי רפואה','בוגר בית הספר לרפואה של האוניברסיטה העברית והדסה.'),
('תל השומר','סטאז׳ והתמחות','את הסטאז׳ בשיבא סיים בהצטיינות, ונשאר שם להתמחות בכירורגיה פלסטית, אסתטית ומשחזרת.'),
('טאיפיי','תת-התמחות','שנה ב-<span dir="ltr">Taipei Medical University Hospital</span>: כירורגיה קרניופציאלית, שפה וחך שסועים ומומים מולדים.'),
('כפר סבא ותל&nbsp;אביב','היום','מוביל את תחום השפה והחך השסוע במחלקה לכירורגיה פלסטית בבית החולים מאיר, ומקבל מטופלים.ות במרפאה הפרטית ברמת החייל.')]
LIST=[('היכרות','מי אתם, מה מפריע לכם ומה הייתם רוצים לשנות.'),('הקשבה','זמן לכל שאלה, והסבר ברור על האפשרויות, גם כשהתשובה היא לחכות.'),('תכנון מדויק','תוכנית אישית, שמכבדת את הרצונות, את הקצב ואת מה שמיוחד בכם.')]
main=f'''<main id="top">
    <section class="tp-hero nh ab-hero"><div class="wrap tp-hgrid">
      <div class="tp-copy">
        <nav class="tp-crumb" aria-label="מיקום באתר"><a href="../">דף הבית</a><span aria-hidden="true">/</span><span aria-current="page">אודות הרופא</span></nav>
        <h1>ד״ר ביאדר בלאל</h1>
        <p class="tp-sub">מומחה בכירורגיה פלסטית, משחזרת וקרניופציאלית</p>
        <p class="tp-lead">ידע כירורגי עמוק, לצד ראייה אסתטית רגישה. ד״ר ביאדר עובד בדיוק ובהקשבה, ומחפש את התוצאה שתיראה טבעית ותרגיש&nbsp;שלכם.</p>
      </div>
      {X.film('hero-clinic','ד״ר ביאדר מדבר במרפאה, לצד הלוגו שלו. סרטון ללא קול',True,False,900,900).replace('hero-clinic.webp','about-doctor.webp').replace('nh-film','nh-film ab-film')}
    </div></section>

    <section class="ab-q"><div class="wrap"><figure><blockquote>“המטרה שלי: להקים בית מקצועי, מדויק ורגיש, שמכבד את האדם, רצונותיו, את התחום ואת תהליך השינוי.”</blockquote><figcaption>ד״ר ביאדר בלאל</figcaption></figure></div></section>

    <section class="section ab-path" id="path"><div class="wrap"><h2>הדרך עד לכאן</h2>
      <ol>{''.join(f'<li><h3>{a}</h3><b>{b}</b><p>{c}</p></li>' for a,b,c in PATH)}</ol></div></section>

    <section class="section ab-tp" id="taipei"><div class="wrap">
      <div class="ab-wide"><img src="../../img/lift-or.webp" width="1400" height="933" alt="ד״ר ביאדר מרוכז בזמן ניתוח" loading="lazy" decoding="async"></div>
      <div class="ab-two"><h2>שנה אחת, מאות&nbsp;ילדים</h2>
        <div><p>בטאיפיי ניתח ד״ר ביאדר מאות ילדים, וליווה את המשפחות שלהם בתהליכים עדינים ומורכבים. בתיקון של שפה, חך או עצמות הפנים, התפקוד והמראה הולכים תמיד יחד.</p>
        <p>את הראייה הזו הוא מביא לכל ניתוח ולכל טיפול אסתטי: קודם להבין את המבנה, ורק אז לגעת בו, בעדינות.</p>
        <nav class="ab-l" aria-label="לקריאה נוספת"><a href="../cleft-lip-palate/">שפה וחך שסועים</a><a href="../congenital/">מומים מולדים</a></nav></div></div>
    </div></section>

    <section class="section np ab-cl" id="clinic"><div class="wrap np-grid">
      <div class="np-fig"><img src="../../img/clinic-lounge.jpg" width="1400" height="2100" alt="ד״ר ביאדר בשיחה עם מטופלת בפינת הישיבה של המרפאה" loading="lazy" decoding="async"></div>
      <div><h2>במרפאה, הכול מתחיל בהקשבה</h2><p class="lead">לפני שמדברים על ניתוח או על טיפול, מכירים.</p>
        <ol class="np-list">{''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in LIST)}</ol>
        <p class="ab-lang">אפשר להיפגש בעברית, באנגלית או בערבית.</p></div></div></section>

    {X.rep(X.CONTACT,'פגישת ייעוץ היא הצעד הראשון. נכיר, נבין מה חשוב לכם, ונבנה יחד את התהליך הנכון.','לפגישת ייעוץ אישית אפשר לפנות אלינו בכל דרך שנוחה לכם. נשמח להכיר ולהכווין.')}
  </main>

'''
css='''
/* ===== about page ===== */
.ab-film .ff-s{display:none!important}.ab-film video{object-position:61% 50%}
.ab-hero .tp-sub{max-width:22ch}
.ab-q{background:var(--surface)}.ab-q figure{margin:0 auto;padding-block:clamp(48px,6vw,84px);max-width:900px;text-align:center}
.ab-q blockquote{margin:0;font-family:var(--font-display);font-weight:500;font-size:clamp(1.5rem,3vw,2.4rem);line-height:1.4;text-wrap:balance}
.ab-q figcaption{margin-top:1.2rem;font-size:1.05rem;color:var(--muted)}
.ab-path{overflow-x:clip}
.ab-path ol{position:relative;isolation:isolate;list-style:none;margin:clamp(32px,4vw,56px) 0 0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:clamp(22px,3vw,48px)}
.ab-path ol::before{content:"";position:absolute;z-index:-1;inset-inline:0;top:-2px;height:24px;background:radial-gradient(closest-side,#FFF3DC 0,#F6B163 16%,rgba(240,150,84,.5) 42%,rgba(240,150,84,0) 100%) calc(100% + 240px) 50%/240px 24px no-repeat,linear-gradient(rgba(194,154,74,.6),rgba(194,154,74,.6)) 0 50%/100% 2px no-repeat;animation:npLight 4.2s cubic-bezier(.45,.1,.55,.9) infinite}
.ab-path li{position:relative;padding-top:46px}
.ab-path li::before{content:"";position:absolute;top:0;right:0;width:20px;height:20px;border:1px solid #C29A4A;border-radius:50%;background:radial-gradient(circle,#C29A4A 0 4px,#fff 4.6px)}
.ab-path h3{font-size:clamp(1.6rem,2.3vw,2.1rem);line-height:1.15}
.ab-path b{display:block;margin-top:.5rem;font-size:1.06rem;color:var(--mauve-deep)}
.ab-path p{margin-top:.35rem;color:var(--muted);font-size:1.06rem;line-height:1.65;text-wrap:pretty}
html.a11y-still .ab-path ol::before{animation:none!important}
.ab-tp{padding-top:0}.ab-wide{aspect-ratio:2/1;border-radius:14px;overflow:hidden}.ab-wide img{display:block;width:100%;height:100%;object-fit:cover;object-position:50% 0}
.ab-two{display:grid;grid-template-columns:.8fr 1.2fr;gap:clamp(24px,5vw,80px);margin-top:clamp(28px,3.6vw,48px)}
.ab-two p{max-width:58ch;font-size:1.15rem;line-height:1.75;color:var(--muted);text-wrap:pretty}.ab-two p+p{margin-top:.9rem}
.ab-l{display:flex;flex-wrap:wrap;gap:.3rem 1.8rem;margin-top:1rem}.ab-l a{display:inline-flex;align-items:center;min-height:44px;font-weight:600;color:var(--mauve-deep);text-decoration:underline;text-decoration-color:#C29A4A;text-underline-offset:6px}
.ab-cl{background:linear-gradient(var(--surface-2),var(--mauve-soft))}.ab-cl .np-fig img{display:block;width:100%;height:100%;object-fit:cover;object-position:50% 88%}
.ab-lang{margin-top:1.3rem;font-size:1.06rem;color:var(--ink)}
.ab-cl+#contact{padding-top:clamp(64px,9vw,120px)!important}
@media (max-width:980px){
  .ab-path ol{grid-template-columns:1fr;gap:2.2rem;max-width:560px}
  .ab-path ol::before{inset-inline:auto 0;right:-2px;left:auto;top:10px;bottom:0;width:24px;height:auto;background:radial-gradient(closest-side,#FFF3DC 0,#F6B163 16%,rgba(240,150,84,.5) 42%,rgba(240,150,84,0) 100%) 50% -200px/24px 200px no-repeat,linear-gradient(rgba(194,154,74,.6),rgba(194,154,74,.6)) 50% 0/2px 100% no-repeat;animation-name:npLightV}
  .ab-path li{padding:0 44px 0 0}.ab-path li::before{top:8px}
  .ab-two{grid-template-columns:1fr;gap:1rem}
}
@media (max-width:620px){.ab-wide{aspect-ratio:4/3}}
@media (prefers-reduced-motion:reduce){.ab-path ol::before{animation:none!important}}
'''
ld={"@context":"https://schema.org","@type":"ProfilePage","name":T,"description":D,"inLanguage":"he","mainEntity":{"@type":"Person","name":"ד״ר ביאדר בלאל","alternateName":"Dr. Biader Bilal","jobTitle":"מומחה בכירורגיה פלסטית","alumniOf":[{"@type":"CollegeOrUniversity","name":"האוניברסיטה העברית בירושלים"}],"knowsLanguage":["he","en","ar"],"sameAs":["https://www.instagram.com/dr.biader","https://www.facebook.com/dr.biader","https://www.youtube.com/@DoctorBiader"]}}
j=X.rep(X.JS0,'היי, הגעתי מהאתר ואשמח לתאם פגישת ייעוץ','היי, הגעתי מעמוד האודות באתר ואשמח לתאם פגישת ייעוץ')
o=ab(meta(X.HEAD,T,D,SL))+X.CSS+css+'</style>\n<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>\n'+ab(X.SHELL)+main+ab(X.FOOT)+j+ab(X.TAIL)
d='peach-original/'+SL; os.makedirs(d,exist_ok=True); open(d+'/index.html','w',encoding='utf-8',newline='\n').write(o)
print('ABOUT words',len(re.sub(r'<[^>]+>','',main).split()),'missing',[u for u in set(re.findall(r'(?:src|poster|href)="(\.\./[^"#]*)["#]',o)) if not os.path.exists(os.path.join(d,u))],'dead',[a for a in set(re.findall(r'href="#([\w-]+)"',o)) if a!='wa' and f'id="{a}"' not in o],'emdash','—' in main)
