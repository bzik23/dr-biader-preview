from links import rel,meta
import re,json,os,sys
from PIL import Image
# run from the repo root: python -X utf8 tools/breast_lift.py [scratch dir with source photos]
S=sys.argv[1] if len(sys.argv)>1 else None
if S: i=Image.open(S+'/comp/breast.jpg').convert('RGB'); i=i.crop((420,0,1420,1333)).resize((900,1200),Image.LANCZOS); i.save('img/lift-hero.webp',quality=86,method=6)
H=open('peach-original/index.html',encoding='utf-8').read().replace('\r\n','\n')
# link the home page to the new treatment page
a='<a href="#t-breast">הרמת חזה</a>'
if a in H:
    assert H.count(a)==1; H=H.replace(a,'<a href="breast-lift/">הרמת חזה</a>'); open('peach-original/index.html','w',encoding='utf-8',newline='\n' ).write(H)
home=H.replace('href="breast-lift/"','href="./"')
def ab(x): return rel(x,'breast-lift',())
k=home.index('</style>',home.index('LAYOUT CONCEPT')); head=home[:k]
head=re.sub(r'<link rel="preload" as="video"[^>]*>\n','',head)
T='ניתוח הרמת חזה | ד״ר ביאדר בלאל, כירורג פלסטי'; D='ניתוח הרמת חזה אצל ד״ר ביאדר בלאל, מומחה בכירורגיה פלסטית בתל אביב: עם שתל או בלי, צלקות, החלמה ומחיר.'
assert len(T)<=60 and len(D)<=120,(len(T),len(D))
head=meta(head,T,D,'breast-lift')
j=home.index('<main id="top">'); shell=ab(home[k+8:j])
contact=home[home.index('<section class="section" id="contact"'):]; contact=contact[:contact.index('</section>')+10]
contact=contact.replace('<h2>נתחיל בשיחה</h2>','<h2>נתחיל בשיחה</h2>').replace('פגישת ייעוץ היא הצעד הראשון. נכיר, נבין מה חשוב לכם, ונבנה יחד את התהליך הנכון.','בפגישת הייעוץ נבדוק מה מתאים לכם, נענה על כל שאלה, ותצאו עם תמונה ברורה.').replace('מה תרצו לשתף','מה חשוב לכם לשתף').replace('<option>ניתוח אף</option>','<option selected>הרמת חזה</option><option>ניתוח אף</option>')
foot=ab(home[home.index('  <footer>'):home.index('<script>\n(function(){\n  "use strict"')])
js=home[home.index('<script>\n(function(){\n  "use strict"'):]
js1=js[:js.index('  /* COVERFLOW */')]+js[js.index('  /* films play inside'):js.index('  /* HERO: keep blurred')]+'})();\n</script>\n'
js1=js1.replace('שנחזור אליכם','שנחזור אליכם')
js1=js1.replace('היי, הגעתי מהאתר ואשמח לתאם פגישת ייעוץ','היי, הגעתי מעמוד הרמת חזה באתר ואשמח לתאם פגישת ייעוץ')
tail=ab(home[home.index('<button class="a11y-btn"'):])

faq=[('האם הרמת חזה מחייבת שתל?','לא. כשיש מספיק רקמת חזה, אפשר להרים ולעצב אותה בלי שתל. שתל מוסיף נפח, אבל הוא לא מה שמרים את החזה. ההחלטה מתקבלת יחד, אחרי בדיקה.'),
('אילו צלקות נשארות אחרי הרמת חזה?','בכל ניתוח הרמה נשארות צלקות. מיקומן תלוי במידת הצניחה, והן מתוכננות כך שיהיו מוצנעות ככל האפשר. בחודשים הראשונים הן אדומות ובולטות יותר, ובהמשך הן בדרך כלל מתבהרות. אופי ההצטלקות שונה מאדם לאדם.'),
('אפשר להיניק אחרי הניתוח?','לעיתים קרובות כן, אבל אי אפשר להבטיח. הניתוח עלול לפגוע בחלק מצינוריות החלב. אם מתוכנן היריון בקרוב, לרוב כדאי להמתין עם הניתוח.'),
('כמה זמן התוצאה נשמרת?','לאורך שנים, אבל הגוף ממשיך להשתנות. היריון, שינויי משקל וגיל משפיעים גם אחרי ניתוח. משקל יציב וחזייה תומכת עוזרים לשמור על התוצאה.'),
('מה הסיכונים בניתוח?','כמו בכל ניתוח, ייתכנו דימום, זיהום, ריפוי איטי של החתכים, שינוי בתחושה בפטמה, אסימטריה או צורך בתיקון. כשמשלבים שתל נוספים גם סיכונים הקשורים אליו. בפגישה עוברים על הכול בפתיחות, לפני שמחליטים.'),
('כמה עולה ניתוח הרמת חזה?','המחיר נקבע לפי סוג הניתוח, השימוש בשתל, משך הניתוח והמקום שבו הוא מתבצע. אחרי הבדיקה תקבלו הצעה מסודרת.'),
('ומה לגבי גברים?','אצל גברים, חזה בולט או רפוי מטופל לרוב בניתוח אחר, גניקומסטיה. גם כאן מתחילים בבדיקה ובשיחה דיסקרטית.')]
CTL=re.search(r"\nCTL='(.*?)'\n",open('tools/nose_surgery.py',encoding='utf-8').read()).group(1)
base='<path d="M22 14C10 78 44 116 80 116s70-38 58-102" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/><circle cx="80" cy="66" r="4" fill="currentColor" opacity=".45"/>'
g='fill="none" stroke="#B98A34" stroke-width="2.6" stroke-dasharray="5 4" stroke-linecap="round"'
svg=lambda x:f'<svg viewBox="0 0 160 128" aria-hidden="true">{base}{x}</svg>'
c=f'<circle cx="80" cy="66" r="17" {g}/>'; l=f'<path d="M80 85V114" {g}/>'; f=f'<path d="M40 97Q80 135 120 97" {g}/>'
cuts=[('סביב העטרה','לצניחה קלה, במקרים מתאימים.',svg(c)),('סביב העטרה וקו אנכי','לצניחה קלה עד בינונית.',svg(c+l)),('בתוספת קו בקפל התחתון','לצניחה משמעותית או לעודף עור גדול.',svg(c+l+f))]
steps=[('consult.jpg','62% 72%','פגישת ייעוץ','מקשיבים למה שמפריע לכם, בודקים ומתאמים ציפיות.','ד״ר ביאדר בפגישת ייעוץ במרפאה'),
('clinic-office.jpg','62% 52%','תכנון אישי','בוחרים יחד שיטה, מיקום חתכים, ושתל רק אם צריך.','ד״ר ביאדר בחדר הייעוץ שלו'),
('or-surgeon.jpg','60% 18%','הניתוח','בהרדמה כללית, בדרך כלל כשעתיים.','ד״ר ביאדר בחדר הניתוח'),
('portrait.jpg','50% 12%','ליווי והחלמה','ביקורות מסודרות והנחיות ברורות עד ההחלמה.','ד״ר ביאדר מטפל במרפאה')]
wa='<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'+re.search(r'data-wa aria-label="שיחה בוואטסאפ">\s*<svg[^>]*>(.*?)</svg>',home,re.S).group(1)+'</svg>'
def prof(front,nip,lab):
    return (f'<svg viewBox="0 0 240 320" role="img" aria-label="{lab}"><path d="{front} L250 330 L250 -10 Z" fill="#F9DDCD"/>'
     f'<path d="{front}" fill="none" stroke="#B25E3C" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>{nip}'
     '<path d="M26 205H214" fill="none" stroke="#94691F" stroke-width="1.6" stroke-dasharray="5 5"/></svg>')
before=prof('M164 -10 C158 40 152 72 140 100 C124 138 88 168 80 208 C74 240 100 252 120 242 C134 235 142 222 146 205 C151 245 143 280 148 330','<path d="M79 215 C71 220 73 230 83 230" fill="#EBB59B" stroke="#B25E3C" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>','איור פרופיל לפני הרמת חזה: הפטמה נמוכה מקו הקפל')
after=prof('M164 -10 C158 38 152 62 138 84 C120 112 82 130 74 162 C68 194 104 218 146 205 C151 245 143 280 148 330','<path d="M76 153 C66 153 65 164 73 168" fill="#EBB59B" stroke="#B25E3C" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>','איור פרופיל אחרי הרמת חזה: הפטמה גבוהה מקו הקפל')
main=f'''<main id="top">
    <section class="tp-hero"><div class="wrap tp-hgrid">
      <div class="tp-copy">
        <nav class="tp-crumb" aria-label="מיקום באתר"><a href="../">דף הבית</a><span aria-hidden="true">/</span><a href="../#t-breast">ניתוחי חזה</a><span aria-hidden="true">/</span><span aria-current="page">הרמת חזה</span></nav>
        <h1>הרמת חזה</h1>
        <p class="tp-sub">חזה מורם ומעוצב, במראה טבעי שמתאים בדיוק לגוף שלכם.</p>
        <p class="tp-lead">היריון, הנקה, ירידה במשקל או פשוט השנים משנים את החזה. ניתוח הרמת חזה מסיר עודפי עור, מעצב מחדש את הרקמה וממקם את הפטמה גבוה יותר.</p>
        <p class="tp-sign"><b>ד״ר ביאדר בלאל</b> מומחה בכירורגיה פלסטית · דירוג 5.0 לפי 222 חוות דעת</p>
      </div>
      <div class="tp-pic"><img src="../../img/lift-hero.webp" width="900" height="1200" alt="אישה בגוזייה לבנה, תמונה להמחשה של ניתוח הרמת חזה" fetchpriority="high"></div>
    </div></section>

    <section class="tp-facts" aria-label="הניתוח בקצרה"><div class="wrap"><dl>
      <div><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M12 7v5l3.2 2"/></svg><dt>משך הניתוח</dt><dd>כשעתיים</dd></div><div><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19.5 14.2A8 8 0 1 1 9.800 4.500a6.400 6.400 0 0 0 9.700 9.700z"/></svg><dt>הרדמה</dt><dd>כללית</dd></div><div><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 10h11v4.500a4.500 4.500 0 0 1-4.500 4.500h-2A4.500 4.500 0 0 1 5 14.500z"/><path d="M16 11.200h1.300a2.300 2.300 0 0 1 0 4.600H16M8.500 4.500c-.8 1 .8 1.700 0 2.800M12.500 4.500c-.8 1 .8 1.700 0 2.800"/></svg><dt>חזרה לשגרה קלה</dt><dd>כשבוע</dd></div><div><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8.500 12h7M6.500 7.500v9M17.500 7.500v9M4 9.500v5M20 9.500v5"/><path d="M8.500 7.500v9M15.500 7.500v9"/></svg><dt>פעילות גופנית</dt><dd>אחרי כחודש</dd></div>
    </dl><p>הזמנים משוערים ומשתנים מאדם לאדם.</p></div></section>

    <section class="section tp-fit"><div class="wrap tp-two">
      <div><h2>למי מתאים ניתוח הרמת חזה?</h2><p class="lead">לא כל שינוי בחזה מצריך ניתוח. אלה הסימנים שכדאי לבדוק יחד.</p></div>
      <div class="tp-lists"><div><h3>כדאי לשקול ניתוח אם</h3><ul class="yes"><li>החזה צנח או איבד מהצורה שלו</li><li>הפטמה פונה כלפי מטה</li><li>יש עודף עור אחרי היריון, הנקה או ירידה במשקל</li><li>המשקל יציב ומצב הבריאות טוב</li></ul></div>
      <div><h3>עדיף להמתין אם</h3><ul class="no"><li>מתוכנן היריון בקרוב</li><li>ההנקה הסתיימה רק לאחרונה</li><li>תהליך ירידה במשקל עדיין נמשך</li><li>קשה כרגע להפסיק לעשן לקראת הניתוח</li></ul></div></div>
    </div></section>

    <section class="section tp-opt"><div class="wrap">
      <div class="sec-head center"><h2>הרמת חזה עם שתל או בלי?</h2><p class="lead">זו השאלה הנפוצה ביותר. התשובה תלויה בכמות הרקמה הקיימת ובמראה שחשוב לכם.</p></div>
      <div class="tp-o3"><article><h3>הרמה ללא שתל</h3><p>כשיש מספיק נפח והחזה רק צנח. מעצבים את הרקמה הקיימת, והמראה נשאר טבעי. הגודל עשוי לקטון מעט.</p></article>
      <article><h3>הרמה עם שתל</h3><p>כשהחזה גם צנח וגם התרוקן. ההרמה מחזירה צורה, והשתל מוסיף מלאות, במידה שמתאימה למבנה הגוף.</p></article>
      <article><h3>הוצאת שתלים והרמה</h3><p>למי שעברו הגדלה ורוצים.ות להיפרד מהשתלים. מוציאים אותם ומעצבים מחדש את החזה באותו ניתוח, כשהדבר מתאים.</p></article></div>
      <div class="tp-cuts"><div class="tp-cuth"><h3>איפה יעברו החתכים?</h3><p>ככל שהצניחה קלה יותר, אפשר להסתפק בחתך קטן יותר. בפגישה נראה לכם בדיוק מה מתאים.</p></div>{"".join(f'<figure>{s}<figcaption><b>{h}</b>{t}</figcaption></figure>' for h,t,s in cuts)}</div>
    </div></section>

    <section class="section tv" id="film"><div class="wrap tp-bagrid"><div><h2>ד״ר ביאדר מסביר: הרמה, שתל או שניהם</h2><p class="lead">בסרטון קצר, ד״ר ביאדר מתאר שלושה מצבים ואת הניתוח שמתאים לכל אחד.</p>
      <ul><li><b>החזה צנח, והנפח מספיק.</b> הרמה לבדה יכולה לתת תוצאה יפה.</li><li><b>החזה צנח והתרוקן.</b> משלבים הרמה עם שתל.</li><li><b>החזה קטן ולא צנח.</b> כאן מדובר ב<a class="tp-link" style="margin:0;padding:0" href="../breast-augmentation/">הגדלת חזה</a>.</li></ul></div>
      <div class="ff"><video playsinline preload="none" poster="../../media/dr-breast.webp" width="720" height="960" aria-label="ד״ר ביאדר מסביר מתי מתאימה הרמת חזה ומתי משלבים שתל"><source src="../../media/dr-breast.mp4" type="video/mp4"><track kind="captions" srclang="he" label="עברית" src="../../media/dr-breast.vtt" default></video>{CTL}</div></div></section>

    <section class="section tp-ba" id="before-after"><div class="wrap tp-bagrid">
      <div><h2>לפני ואחרי הרמת חזה</h2><p class="lead">בהרמה החזה והפטמה עולים אל מעל קו הקפל התחתון, והחלק התחתון מתהדק. הנפח נשאר כמעט אותו דבר, אבל הצורה משתנה.</p>
      <p class="tp-bat">כל גוף שונה, וגם התוצאה. בפגישת הייעוץ אפשר לבקש לראות דוגמאות, ולהבין מה ריאלי לצפות במקרה שלכם.</p><a class="tp-link" href="#contact">לתיאום פגישת ייעוץ</a></div>
      <div class="tp-pair"><figure><div class="tp-ov">{before}</div><figcaption>לפני</figcaption></figure><figure><div class="tp-ov">{after}</div><figcaption>אחרי</figcaption></figure><p><i aria-hidden="true"></i>קו הקפל התחתון. איור להמחשה בלבד.</p></div>
    </div></section>

    <section class="section tp-way"><div class="wrap">
      <div class="sec-head center"><h2>איך זה עובד, צעד אחר צעד</h2></div>
      <ol class="tp-steps">{"".join(f'<li><div class="wl-pic"><img src="../../img/{a}" style="object-position:{p}" alt="{alt}" loading="lazy" decoding="async"></div><div><h3>{h}</h3><p>{t}</p></div></li>' for a,p,h,t,alt in steps)}</ol>
      <div class="tp-rec"><h3>ההחלמה מהרמת חזה</h3><dl><div><dt>בימים הראשונים</dt><dd>מנוחה, הליכה קלה וחזייה תומכת. אי הנוחות נשלטת בדרך כלל במשככי כאבים.</dd></div><div><dt>אחרי כשבוע</dt><dd>רוב האנשים חוזרים לעבודה משרדית ולפעילות קלה.</dd></div><div><dt>אחרי כחודש</dt><dd>חזרה הדרגתית לספורט, באישור הרופא.</dd></div><div><dt>עד שנה</dt><dd>הנפיחות יורדת, הצורה מתייצבת והצלקות ממשיכות להתבהר.</dd></div></dl></div>
    </div></section>

    <section class="tp-doc"><div class="wrap tp-dgrid">
      <div class="tp-dimg"><img src="../../img/lift-or.webp" width="1400" height="933" alt="ד״ר ביאדר בלאל בזמן ניתוח" loading="lazy" decoding="async"></div>
      <div><blockquote>“אין טיפול אחד שמתאים לכולם.”</blockquote><p>ד״ר ביאדר בלאל הוא מומחה בכירורגיה פלסטית, עם למעלה מ-13 שנות ניסיון ותת-התמחות בכירורגיה קרניופציאלית. לפני שמדברים על ניתוח, הוא רוצה להבין אתכם: מה מפריע, מה חשוב לשמור, ועם מה יהיה לכם נוח.</p><a class="tp-link" href="../about/">עוד על ד״ר ביאדר</a></div>
    </div></section>

    <section class="section tp-faq"><div class="wrap tp-two"><div><h2>שאלות נפוצות על הרמת חזה</h2><p class="lead">לא מצאת תשובה? <a href="#wa" data-wa>אפשר לכתוב לנו בוואטסאפ</a>.</p></div>
      <div>{"".join(f'<details{" open" if n==0 else ""}><summary>{q}</summary><p>{x}</p></details>' for n,(q,x) in enumerate(faq))}</div></div></section>

    {contact}
    <p class="wrap tp-note">המידע בעמוד הוא כללי ואינו תחליף לייעוץ רפואי אישי. התמונות להמחשה.</p>
  </main>

'''
css='''
/* ===== treatment page ===== */
.tp-hero{padding:clamp(20px,3vw,44px) 0 clamp(44px,5vw,72px)}
.tp-hgrid{display:grid;grid-template-columns:1.15fr .85fr;gap:clamp(32px,6vw,96px);align-items:center}
.tp-crumb{display:flex;flex-wrap:wrap;gap:.5rem;font-size:.92rem;color:var(--muted);margin-bottom:1.6rem}.tp-crumb a{color:var(--mauve-deep)}.tp-crumb a:hover{text-decoration:underline}
.tp-copy h1{font-size:clamp(2.9rem,6.4vw,5.2rem);line-height:1;margin:0 0 1rem}
.tp-sub{font-family:var(--font-display);font-size:clamp(1.3rem,2.1vw,1.75rem);line-height:1.35;color:var(--mauve-deep);font-weight:500;max-width:24ch;text-wrap:balance}
.tp-lead{margin-top:1.1rem;font-size:1.13rem;line-height:1.7;color:var(--muted);max-width:52ch;text-wrap:pretty}
.tp-cta{display:flex;flex-wrap:wrap;align-items:center;gap:1rem 1.6rem;margin:1.9rem 0 1.7rem}
.tp-cta .btn{min-height:52px;font-size:1.05rem}
.tp-wa{display:inline-flex;align-items:center;gap:.5rem;min-height:44px;font-weight:600;color:var(--olive-deep)}.tp-wa:hover{text-decoration:underline;text-underline-offset:5px}
.tp-sign{margin-top:1.7rem;font-size:.98rem;color:var(--muted)}.tp-sign b{color:var(--ink);font-family:var(--font-display);font-size:1.08rem;margin-inline-end:.4rem}
.tp-pic{position:relative;width:min(100%,410px);aspect-ratio:3/4;margin-inline:auto;border-radius:50%;outline:1px solid #C29A4A;outline-offset:12px}
.tp-pic img{width:100%;height:100%;object-fit:cover;border-radius:50%;filter:grayscale(.22) sepia(.14) saturate(1.05)}
.tp-facts{padding:14px 0 clamp(10px,2vw,26px)}
.tp-facts dl{display:grid;grid-template-columns:repeat(4,1fr);margin:0 9px;padding:1.7rem .6rem;border-radius:99px;background:#fff;outline:1px solid #C29A4A;outline-offset:9px;box-shadow:0 34px 50px -38px rgba(var(--shadow-rgb),.4)}
.tp-facts dl div{position:relative;display:grid;grid-template-columns:auto auto;justify-content:center;align-items:center;column-gap:1rem;padding:0 .8rem}
.tp-facts dl div+div::before{content:"";position:absolute;right:0;top:12%;bottom:12%;width:1px;background:linear-gradient(transparent,#C29A4A,transparent)}
.tp-facts svg{grid-row:1/3;width:54px;height:54px;padding:13px;border-radius:50%;background:var(--mauve-soft);fill:none;stroke:#94691F;stroke-width:1.4;stroke-linecap:round;stroke-linejoin:round}
.tp-facts dt{align-self:end;font-size:1rem;line-height:1.3;color:var(--muted)}
.tp-facts dd{align-self:start;margin:0;font-family:var(--font-display);font-weight:700;font-size:1.55rem;line-height:1.25;color:var(--mauve-deep);white-space:nowrap}
.tp-facts p{text-align:center;font-size:.92rem;color:var(--muted);margin-top:1.7rem}
.tp-two{display:grid;grid-template-columns:.8fr 1.2fr;gap:clamp(28px,5vw,80px);align-items:start}
main .section h2{font-size:var(--fs-h2);line-height:1.15;text-wrap:balance}
.tp-two .lead,.tp-opt .lead{margin-top:.8rem;text-wrap:pretty}.tp-faq .lead a{color:var(--mauve-deep);text-decoration:underline;text-underline-offset:4px}
.tp-lists{display:grid;grid-template-columns:1fr 1fr;gap:clamp(24px,3.5vw,52px)}
.tp-lists h3,.tp-o3 h3,.tp-cuts h3,.tp-rec h3,.tp-steps h3{font-size:1.4rem;line-height:1.25}
.tp-lists ul{list-style:none;margin:.9rem 0 0;padding:0}
.tp-lists li{position:relative;padding:.75rem 1.9rem .75rem 0;border-top:1px solid var(--line);font-size:1.06rem;line-height:1.5}
.tp-lists li::before{content:"";position:absolute;right:2px;top:1.12rem;width:9px;height:9px;border-radius:50%}
.yes li::before{background:var(--olive)}.no li::before{border:1.5px solid var(--mauve)}
.tp-opt{background:linear-gradient(var(--surface-2),var(--mauve-soft))}
.tp-o3{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(24px,3.4vw,52px)}
.tp-o3 article{border-top:2px solid #C29A4A;padding-top:1.2rem}.tp-o3 p,.tp-cuts p,.tp-steps p{margin-top:.5rem;color:var(--muted);font-size:1.06rem;line-height:1.65;text-wrap:pretty}
.tp-cuts{display:grid;grid-template-columns:1.25fr repeat(3,1fr);gap:1.6rem;align-items:center;margin-top:clamp(40px,5vw,64px);padding:clamp(22px,3vw,38px);background:var(--surface);border-radius:14px}
.tp-cuts figure{margin:0;text-align:center}.tp-cuts svg{width:150px;max-width:100%;color:var(--mauve-deep)}
.tp-cuts figcaption{font-size:.98rem;line-height:1.45;color:var(--muted)}.tp-cuts figcaption b{display:block;color:var(--ink)}
.tp-steps{position:relative;isolation:isolate;list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:clamp(18px,2.6vw,38px);text-align:center}
.tp-ba{background:var(--surface);padding-top:0}
.tp-bagrid{display:grid;grid-template-columns:.9fr 1.1fr;gap:clamp(32px,5vw,80px);align-items:center}
.tp-ba .lead{margin-top:.9rem;text-wrap:pretty}.tp-bat{margin-top:.9rem;color:var(--muted);font-size:1.06rem;line-height:1.7;max-width:50ch;text-wrap:pretty}
.tp-pair{display:grid;grid-template-columns:1fr 1fr;gap:1.6rem clamp(30px,4vw,60px);max-width:540px;width:100%;margin-inline:auto}
.tp-pair figure{margin:0;text-align:center}
.tp-ov{aspect-ratio:3/4;margin:10px;border-radius:50%;overflow:hidden;background:var(--bg);outline:1px solid #C29A4A;outline-offset:9px}
.tp-ov svg,.tp-ov img{display:block;width:100%;height:100%;object-fit:cover}
.tp-pair figcaption{margin-top:1.5rem;font-family:var(--font-display);font-weight:700;font-size:1.35rem}
.tp-pair figure:nth-child(2) figcaption{color:var(--mauve-deep)}
.tp-pair p{grid-column:1/-1;display:flex;justify-content:center;align-items:center;gap:.6rem;font-size:.92rem;color:var(--muted)}
.tp-pair i{width:30px;border-top:2px dashed #94691F}
.tp-way{overflow-x:clip}
/* straight gold line, a soft light travels along it in the direction of the steps */
.tp-steps::before{content:"";position:absolute;z-index:-1;left:12%;right:12%;top:83px;height:24px;background:radial-gradient(closest-side,#FFF3DC 0,#F6B163 16%,rgba(240,150,84,.5) 42%,rgba(240,150,84,0) 100%) calc(100% + 240px) 50%/240px 24px no-repeat,linear-gradient(rgba(194,154,74,.6),rgba(194,154,74,.6)) 0 50%/100% 2px no-repeat;animation:npLight 4.2s cubic-bezier(.45,.1,.55,.9) infinite}
@keyframes npLight{from{background-position:calc(100% + 240px) 50%,0 50%}to{background-position:-240px 50%,0 50%}}
@keyframes npLightV{from{background-position:50% -200px,50% 0}to{background-position:50% calc(100% + 200px),50% 0}}
@media (prefers-reduced-motion:reduce){.tp-steps::before{animation:none!important}}
.tp-steps .wl-pic{width:190px;height:190px}
.tp-rec{margin-top:clamp(48px,6vw,80px)}
.tp-rec dl{display:grid;grid-template-columns:repeat(4,1fr);gap:1.6rem;margin:1.2rem 0 0;border-top:1px solid #C29A4A}
.tp-rec dl div{position:relative;padding-top:1.3rem}.tp-rec dl div::before{content:"";position:absolute;top:-5px;right:0;width:9px;height:9px;border-radius:50%;background:#C29A4A}
.tp-rec dt{font-weight:700;font-size:1.08rem}.tp-rec dd{margin:.3rem 0 0;color:var(--muted);line-height:1.6;font-size:1.02rem}
.tp-doc{background:var(--surface)}
.tp-dgrid{display:grid;grid-template-columns:1fr 1fr;gap:clamp(28px,5vw,80px);align-items:center;padding-block:clamp(40px,5vw,72px)}
.tp-dimg{aspect-ratio:3/2;border-radius:14px;overflow:hidden}.tp-dimg img{width:100%;height:100%;object-fit:cover}
.tp-doc blockquote{margin:0 0 1rem;font-family:var(--font-display);font-weight:700;font-size:clamp(1.6rem,2.8vw,2.3rem);line-height:1.25;text-wrap:balance}
.tp-doc p{color:var(--muted);font-size:1.1rem;line-height:1.7;max-width:52ch}
.tp-link{display:inline-block;margin-top:1.1rem;padding:.4rem 0;color:var(--mauve-deep);font-weight:600;border-bottom:1px solid currentColor}
.tp-faq details{border-bottom:1px solid var(--line)}
.tp-faq summary{display:flex;justify-content:space-between;align-items:center;gap:1rem;min-height:60px;padding:.7rem 0;cursor:pointer;list-style:none;font-weight:600;font-size:1.14rem}
.tp-faq summary::-webkit-details-marker{display:none}
.tp-faq summary::after{content:"";flex:none;width:9px;height:9px;margin-inline-end:4px;border:solid #C29A4A;border-width:0 2px 2px 0;transform:rotate(45deg);transition:transform .25s}
.tp-faq details[open] summary::after{transform:rotate(225deg)}
.tp-faq details p{padding:0 0 1.2rem 2rem;color:var(--muted);font-size:1.06rem;line-height:1.7;max-width:62ch}
.tp-note{font-size:.88rem;color:var(--muted);padding-block:0 2.4rem;text-align:center}
#contact{scroll-margin-top:90px}#contact h2{margin:.4rem 0 .9rem}
@media (max-width:1180px) and (min-width:981px){.tp-facts svg{width:44px;height:44px;padding:10px}.tp-facts dl div{column-gap:.7rem;padding:0 .4rem}.tp-facts dd{font-size:1.35rem}}
@media (max-width:980px){
  .tp-facts dl{grid-template-columns:1fr 1fr;row-gap:1.8rem;border-radius:44px;padding:1.7rem .5rem;margin-inline:9px}
  .tp-facts dl div:nth-child(3)::before{display:none}
  .tp-facts dl div{justify-content:start;padding-inline-start:22%}
  .tp-hgrid,.tp-two,.tp-dgrid,.tp-bagrid{grid-template-columns:1fr}
  .tp-pic{width:min(48vw,300px);order:-1;margin-top:14px}
  .tp-o3{grid-template-columns:1fr;gap:1.6rem}
  .tp-cuts{grid-template-columns:repeat(3,1fr)}.tp-cuth{grid-column:1/-1}
  .tp-steps{grid-template-columns:1fr;gap:1.6rem;text-align:start;max-width:560px;margin-inline:auto}
  .tp-steps li{display:grid;grid-template-columns:128px 1fr;gap:1.1rem;align-items:center}
  .tp-steps .wl-pic{width:128px;height:128px}
  .tp-steps::before{bottom:64px;left:auto;top:64px;height:auto;right:52px;width:24px;background:radial-gradient(closest-side,#FFF3DC 0,#F6B163 16%,rgba(240,150,84,.5) 42%,rgba(240,150,84,0) 100%) 50% -200px/24px 200px no-repeat,linear-gradient(rgba(194,154,74,.6),rgba(194,154,74,.6)) 50% 0/2px 100% no-repeat;animation-name:npLightV}
  .tp-steps{gap:2.6rem}
  .tp-rec dl{grid-template-columns:1fr 1fr;border-top:0}.tp-rec dl div{border-top:1px solid #C29A4A}
}
@media (max-width:620px){
  .tp-facts dl div{grid-template-columns:1fr;justify-content:stretch;justify-items:center;text-align:center;padding:0 .3rem}.tp-facts svg{grid-row:auto;margin-bottom:.55rem}.tp-facts dd{font-size:1.4rem}
  .tp-lists,.tp-cuts,.tp-rec dl{grid-template-columns:1fr}
  .tp-cuts figure{display:grid;grid-template-columns:104px 1fr;gap:1rem;align-items:center;text-align:start}
  .tp-cta .btn{width:100%;justify-content:center}.tp-cta{justify-content:center}
}
'''
FCSS='''
/* the doctor's film */
.tv{background:var(--surface)}.tv .ff{width:min(100%,340px);aspect-ratio:3/4;margin:12px auto 44px}
.tv ul{list-style:none;margin:1.3rem 0 0;padding:0}.tv li{padding:.8rem 0;border-top:1px solid var(--line);font-size:1.06rem;line-height:1.55;color:var(--muted)}.tv li b{color:var(--ink)}.tv .lead{margin-top:.9rem}
.ff video::cue{font:600 1rem/1.4 var(--font-body);color:#fff;background:rgba(43,28,20,.72)}
@media (max-width:980px){.tv .ff{width:min(72vw,320px)}}
'''
ld=[{"@context":"https://schema.org","@type":"MedicalProcedure","name":"ניתוח הרמת חזה","alternateName":"Mastopexy","procedureType":"https://schema.org/SurgicalProcedure","bodyLocation":"חזה","description":D},
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":x}} for q,x in faq]}]
o=ab(head)+css+FCSS+'</style>\n<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>\n'+shell+main+foot+js1+tail
if S: Image.open(S+'/comp/or2.jpg').convert('RGB').resize((1400,933),Image.LANCZOS).save('img/lift-or.webp',quality=84,method=6)
o=o.replace('href="privacy/"','href="../privacy/"')
os.makedirs('peach-original/breast-lift',exist_ok=True); open('peach-original/breast-lift/index.html','w',encoding='utf-8',newline='\n').write(o)
t=re.sub(r'<[^>]+>',' ',main); print('words',len(t.split()),'phrase',t.count('הרמת חזה'),'emdash','—' in main)
