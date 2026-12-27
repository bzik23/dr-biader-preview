# run from the repo root: python -X utf8 tools/botox.py   (rerun after any change to the home header/menu/footer/CSS)
from links import rel
import re,json,os
H=open('peach-original/index.html',encoding='utf-8').read().replace('\r\n','\n')
base_css=re.search(r"\ncss='''(.*?)'''",open('tools/breast_lift.py',encoding='utf-8').read(),re.S).group(1)
step_css='\n'.join(l for l in open('tools/nose_surgery.py',encoding='utf-8').read().split('\n') if l.startswith(('.tp-way .tp-steps::before','@keyframes npLight')))
step_mob=next(l for l in open('tools/nose_surgery.py',encoding='utf-8').read().split('\n') if l.startswith('  .tp-way .tp-steps::before'))
def ab(x): return rel(x,'botox',('fillers', 'plan', 'areas'))
def cut(s,a,b): i=s.index(a); return s[i:s.index(b,i)]
def rep(s,a,b): assert a in s,a; return s.replace(a,b)
T='בוטוקס במצח ובצידי העיניים וחומרי מילוי | ד״ר ביאדר'; D='בוטוקס במצח, בין הגבות ובצידי העיניים וחומרי מילוי לפנים, אצל ד״ר ביאדר, מומחה בכירורגיה פלסטית בתל אביב.'
assert len(T)<=60 and len(D)<=120,(len(T),len(D))
k=H.index('</style>',H.index('LAYOUT CONCEPT')); head=re.sub(r'<link rel="preload" as="video"[^>]*>\n','',H[:k])
head=re.sub(r'<meta name="description"[^>]*>\n?','',head)
head=re.sub(r'<title>.*?</title>',lambda m:f'<title>{T}</title>\n<meta name="description" content="{D}">',head)
shell=ab(H[k+8:H.index('<main id="top">')])
contact=ab(cut(H,'<section class="section" id="contact"','</section>')+'</section>')
contact=rep(contact,'פגישת ייעוץ היא הצעד הראשון. נכיר, נבין מה חשוב לכם, ונבנה יחד את התהליך הנכון.','בפגישת הייעוץ נבחן את מבנה הפנים ואת תנועת השרירים, נבין מה חשוב לכם, ונבנה תוכנית טיפול אישית.')
contact=rep(contact,'<option>אסתטיקה והזרקות</option>','<option selected>אסתטיקה והזרקות</option>')
foot=ab(cut(H,'  <footer>','<script>\n(function(){\n  "use strict"'))
js=H[H.index('<script>\n(function(){\n  "use strict"'):]
j=js[:js.index('  /* COVERFLOW */')]+cut(js,'  /* films play inside','  /* HERO: keep blurred')+'})();\n</script>\n'
j=rep(j,'היי, הגעתי מהאתר ואשמח לתאם פגישת ייעוץ','היי, הגעתי מעמוד הבוטוקס באתר ואשמח לתאם פגישת ייעוץ')
tail=ab(H[H.index('<button class="a11y-btn"'):])

CTL=re.search(r"\nCTL='(.*?)'\n",open('tools/nose_surgery.py',encoding='utf-8').read()).group(1)
ic=lambda p:f'<svg viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'
facts=[(ic('<circle cx="12" cy="12" r="8.5"/><path d="M12 7v5l3.2 2"/>'),'משך הטיפול','10 עד 20 דקות'),
(ic('<path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.300 16.300l2.1 2.1M5.6 18.400l2.1-2.1M16.300 7.700l2.1-2.1"/><circle cx="12" cy="12" r="3.200"/>'),'תחילת השפעה','3 עד 7 ימים'),
(ic('<path d="M5 12.500l4.500 4.500L19 7.500"/>'),'תוצאה מלאה','אחרי כשבועיים'),
(ic('<rect x="4" y="5.500" width="16" height="14" rx="2"/><path d="M4 10h16M8.500 3.500v4M15.500 3.500v4"/>'),'ההשפעה נמשכת','כ-3 חודשים')]
# points on img/botox-face.webp, percent
zones=[('1','המצח','קמטים רוחביים, שנוצרים כשמרימים גבות.','השריר שמקמט את המצח הוא גם זה שמרים את הגבות. לכן מטפלים בו בעדינות, ולרוב יחד עם האזור שבין הגבות, כדי שהמבט יישאר פתוח.',[(42,26)]),
('2','בין הגבות','קמטים אלכסוניים, "קמטי זעף", שמופיעים בריכוז או בכעס.','לפעמים הם נותנים לפנים מבט כועס או עייף, גם כשמרגישים מצוין. הרפיה של השרירים באזור מרככת את המבט.',[(41.5,39.6)]),
('3','צידי העיניים','הקווים העדינים שנפתחים בחיוך.','כאן המטרה היא לרכך ולא למחוק. חיוך צריך להמשיך להיראות כמו חיוך.',[(74.500,47),(14.500,48)])]
dots=''.join(f'<i class="bx-dot z{n}" style="left:{x}%;top:{y}%">{n}</i>' for n,_,_,_,pp in zones for x,y in pp)
steps=[('consult.jpg','62% 72%','פגישת ייעוץ','מקשיבים, ועוברים על הרקע הרפואי, התרופות וטיפולים קודמים.','ד״ר ביאדר בפגישת ייעוץ במרפאה'),
('clinic-office.jpg','62% 52%','תכנון אישי','בוחנים את הפנים במנוחה ובהבעה, וקובעים אזורים ומינון.','ד״ר ביאדר בחדר הייעוץ שלו'),
('botox-step.webp','50% 50%','ההזרקה','כמה הזרקות קטנות במחט דקה מאוד. רוב המטופלים.ות מתארים.ות עקיצות קלות.','מזרק עם מחט דקה ליד הפנים, תמונה להמחשה'),
('flow-logo.webp','50% 25%','ליווי','עוקבים אחרי התוצאה, ומתכננים לפיה את ההמשך.','ד״ר ביאדר מחייך במרפאה')]
depths=[('הזרקה עמוקה','יוצרת אפקט של הרמה ונפח.',104,15),('הזרקה בינונית','ממלאת קפלים ומרככת שקעים.',70,11),('הזרקה שטחית','משפרת את מרקם העור וממלאת קמטוטים עדינים.',42,6)]
def depth(y,ry):
    return f'<svg viewBox="0 0 240 140" aria-hidden="true"><rect y="30" width="240" height="22" fill="#F9DDCD"/><rect y="52" width="240" height="34" fill="#F4CBB4"/><rect y="86" width="240" height="54" fill="#FBE9DC"/><path d="M0 30H240M0 52H240M0 86H240" stroke="#D9A98C" stroke-width="1"/><ellipse cx="120" cy="{y}" rx="{ry*2.6:.0f}" ry="{ry}" fill="#C29A4A" opacity=".5"/><path d="M{120+(y-2)*.62:.0f} 2L120 {y}" stroke="#94691F" stroke-width="2.4" stroke-linecap="round"/></svg>'
fareas=[('נפח וקווי מתאר',[('עצמות הלחיים','החזרת נפח והרמה קלה'),('קו הלסת','עיצוב קווי המתאר וצמצום הרפיון'),('הסנטר','איזון הפרופורציות והמבנה'),('הרקות','החזרת נפח ומראה צעיר')]),
('קפלים, קמטוטים ושפתיים',[('קפלי אף-שפה וקמטי מריונט','מילוי וטשטוש של שקעים לצד הפה'),('קמטוטים עדינים','מילוי שטחי שמחליק את מרקם העור'),('השפתיים','הדגשה טבעית של נפח וצורה')]),
('איכות העור',[('Skin Booster','שיפור כולל של איכות העור והזוהר'),('הצוואר','שיפור המרקם, הצפיפות והגמישות')])]
rec=[('באותו יום','חוזרים לשגרה. לא משפשפים ולא מעסים את האזור, ודוחים אימון מאומץ לפי ההנחיות שתקבלו.'),('אחרי 3 עד 7 ימים','השרירים מתחילים להירפות והקמטים מתרככים בהדרגה.'),('אחרי כשבועיים','ההשפעה מלאה. זה הזמן להתרשם מהתוצאה.'),('אחרי כ-3 חודשים','התנועה חוזרת לאט. טיפול חוזר נעשה לרוב כל 3 עד 6 חודשים, לפי הצורך.')]
faq=[('כמה זמן מחזיק בוטוקס במצח?','לרוב כשלושה חודשים, ולפעמים מעט יותר. משך ההשפעה תלוי בעוצמת השרירים, במינון ובגוף של כל אחד ואחת. לתחזוקה מומלץ בדרך כלל טיפול חוזר אחת ל-3 עד 6 חודשים, בהתאם לצורך.'),
('האם הפנים ייראו קפואות?','מראה קפוא קשור בדרך כלל למינון גבוה מדי או למיקום לא מדויק. המטרה היא להרפות את השריר, לא לבטל את ההבעה, ולכן המינון נקבע אישית לכל אזור.'),
('האם הטיפול כואב?','המחט דקה מאוד וההזרקות קצרות. רוב המטופלים.ות מתארים.ות תחושה של עקיצות קלות, שחולפת מיד.'),
('מה קורה אם מפסיקים?','השרירים חוזרים בהדרגה לפעילות הרגילה, והקמטים חוזרים בהתאם. הפסקת הטיפול לא גורמת לקמטים להיות עמוקים יותר משהיו.'),
('האם בוטוקס מתאים גם לגברים?','כן. אצל גברים השרירים לרוב חזקים יותר, ולכן ייתכן שיידרש מינון שונה. גם קו הגבה שונה, והתכנון שומר על מראה גברי וטבעי.'),
('באיזה גיל מתחילים?','אין גיל אחד נכון. מה שקובע הוא מצב הקמטים והרצון שלכם. לפעמים התשובה הכנה היא שעדיין אין צורך. הטיפול האסתטי מיועד לבני ובנות 18 ומעלה.'),
('כמה זמן מחזיקים חומרי מילוי?','לרוב בין 9 חודשים לשנה וחצי, בהתאם לסוג החומר, לאזור ולקצב הספיגה בגוף. ברוב המקרים מומלץ טיפול מקיף אחת לשנה, וטיפול תחזוקה אחרי כחצי שנה.'),
('אפשר לשלב בוטוקס וחומרי מילוי?','כן, במקרים מתאימים. בוטוקס מרפה שרירים וחומר מילוי משלים נפח, ולכן הם יכולים להשלים זה את זה. בפגישת הייעוץ מחליטים מה נכון לכם, ובאיזה סדר.'),
('איך מתכוננים לטיפול?','מגיעים עם פנים נקיות, ומעדכנים מראש על תרופות, מחלות רקע וטיפולים קודמים. אין להפסיק תרופות לדילול דם על דעת עצמכם, אלא רק בתיאום עם מי שרשם אותן.'),
('מהן תופעות הלוואי של בוטוקס?','לרוב מדובר באודם, בנפיחות, ברגישות או בסימן כחול קטן, ולעיתים בכאב ראש, שחולפים מעצמם. לעיתים רחוקות תיתכן צניחה זמנית של גבה או עפעף. במקרים נדירים מאוד החומר משפיע מעבר לאזור ההזרקה. אם מופיעים קושי בבליעה, בדיבור או בנשימה, או חולשת שרירים, יש לפנות מיד לטיפול רפואי.'),
('מהן תופעות הלוואי של חומרי מילוי?','לרוב נפיחות, אודם, רגישות או סימן כחול, שחולפים תוך ימים. ייתכנו גם גושים קטנים או אסימטריה. במקרים נדירים החומר עלול לחסום כלי דם. כאב חזק, שינוי בצבע העור או הפרעה בראייה מחייבים פנייה מיידית לטיפול רפואי.'),
('כמה עולה הטיפול?','המחיר נקבע לפי מספר האזורים, סוג החומר והכמות שמתאימה לכם. אחרי הבדיקה תקבלו הצעה מסודרת וברורה.')]

main=f'''<main id="top">
    <section class="tp-hero bx-hero"><div class="wrap tp-hgrid">
      <div class="tp-copy">
        <nav class="tp-crumb" aria-label="מיקום באתר"><a href="../">דף הבית</a><span aria-hidden="true">/</span><a href="../#t-aesthetic">טיפולים אסתטיים</a><span aria-hidden="true">/</span><span aria-current="page">בוטוקס</span></nav>
        <h1>בוטוקס במצח, בין&nbsp;הגבות ובצידי העיניים</h1>
        <p class="tp-sub">מבט רענן ורגוע, והבעות שנשארות שלכם.</p>
        <p class="tp-lead">בוטוקס מרכך את קמטי ההבעה בחלק העליון של הפנים, וחומרי מילוי מחזירים נפח ורעננות. ד״ר ביאדר מתאים את הטיפול למבנה הפנים של כל אחד ואחת, כדי לשמור על מראה טבעי והרמוני.</p>
        <p class="tp-sign"><b>ד״ר ביאדר בלאל</b> מומחה בכירורגיה פלסטית · דירוג 5.0 לפי 222 חוות דעת</p>
        <nav class="bx-nav" aria-label="בעמוד הזה"><a href="#areas">בוטוקס</a><a href="#fillers">חומרי מילוי</a><a href="#plan">תוכנית אישית</a></nav>
      </div>
      <div class="tp-pic"><img src="../../img/botox-hero.webp" width="900" height="1200" style="object-position:50% 40%" alt="אישה עם עור חלק ומבט רענן, ומזרק ליד הפנים. תמונה להמחשה של טיפול בוטוקס" fetchpriority="high"></div>
    </div></section>

    <section class="tp-facts" aria-label="בוטוקס בקצרה"><div class="wrap"><dl>{''.join(f'<div>{s}<dt>{a}</dt><dd>{b}</dd></div>' for s,a,b in facts)}</dl><p>הזמנים מתייחסים לבוטוקס. הם משוערים ומשתנים מאדם לאדם.</p></div></section>

    <section class="section bx-map" id="areas"><div class="wrap bx-grid">
      <div class="bx-fig"><div class="bx-face"><img src="../../img/botox-face.webp" width="880" height="1173" alt="פנים של אישה במבט חזית, עם סימון שלושת אזורי הטיפול: המצח, בין הגבות וצידי העיניים. תמונה להמחשה" loading="lazy" decoding="async"></div>{dots}</div>
      <div><h2>בוטוקס: שלושה אזורים, מבט אחד</h2><p class="lead">האזורים משפיעים זה על זה. לכן בוחנים אותם יחד, גם כשמטפלים רק באחד מהם.</p>
        <ol class="bx-list">{''.join(f'<li data-z="{n}"><h3>{h}</h3><p><b>{a}</b> {b}</p></li>' for n,h,a,b,_ in zones)}</ol></div>
    </div></section>

    <section class="tp-doc"><div class="wrap tp-dgrid">
      <div class="tp-dimg"><img src="../../img/flow-doctor.webp" width="750" height="1000" style="object-position:50% 10%" alt="ד״ר ביאדר בלאל, מומחה בכירורגיה פלסטית, במרפאה שלו" loading="lazy" decoding="async"></div>
      <div><h2>טבעי, לא קפוא</h2><p>בוטוקס הוא שם מוכר לבוטולינום טוקסין, חומר שנמצא בשימוש נרחב ברפואה. באסתטיקה מזריקים כמויות קטנות שלו לאזורים מסוימים בפנים, והוא מרפה זמנית את שרירי ההבעה שיוצרים את הקמטים.</p><p>הזרקה מדויקת שומרת על הבעות טבעיות, ומינון גבוה מדי עלול להיראות קפוא. לכן המפתח הוא מינון נכון, דיוק וניסיון. ד״ר ביאדר, מומחה בכירורגיה פלסטית עם למעלה מ-13 שנות ניסיון, מכיר לעומק את מבנה הפנים, ומתאים את הכמות ואת הנקודות לכל הבעה.</p><a class="tp-link" href="../#about">עוד על ד״ר ביאדר</a></div>
    </div></section>

    <section class="section tp-opt"><div class="wrap">
      <div class="sec-head center"><h2>בוטוקס או חומר מילוי?</h2><p class="lead">לא כל קמט נוצר מאותה סיבה, ולכן לא לכולם מתאים אותו פתרון.</p></div>
      <div class="tp-o3"><article><h3>הקמט מופיע בהבעה</h3><p>זה המקום של בוטוקס. הוא מרפה את השריר שיוצר את הקמט, בעיקר במצח, בין הגבות ובצידי העיניים.</p></article>
      <article><h3>הקמט נשאר גם במנוחה</h3><p>בוטוקס יכול לרכך אותו, אך לא תמיד להעלים. בקפלים ובאזורים שאיבדו נפח, כמו הלחיים, אפשר לשקול <a href="#fillers">חומר מילוי</a>, שמשלים את מה שחסר.</p></article>
      <article><h3>הרקמה צנחה</h3><p>בנפילה מתקדמת של הרקמות (ptosis), ייתכן שהזרקות לא יספיקו. במקרה כזה שוקלים גם טיפול ניתוחי, כמו מתיחת פנים, כדי להגיע לתוצאה הרצויה.</p></article></div>
    </div></section>

    <section class="section bx-fill" id="fillers"><div class="wrap">
      <div class="bx-grid">
        <div class="bx-fig"><div class="bx-face"><img src="../../img/natural-result.jpg" width="1000" height="1500" style="object-position:50% 25%" alt="אישה עם עור רענן ומראה טבעי, תמונה להמחשה של חומרי מילוי" loading="lazy" decoding="async"></div></div>
        <div><h2>חומרי מילוי, נפח במראה טבעי</h2><p class="lead">חומרי מילוי משחזרים נפח, מטשטשים קפלים ומעניקים לעור מראה רענן. הם גמישים וסופחים נוזלים, ולכן אפשר לעצב איתם את הפנים בעדינות.</p>
          <p class="bx-p">הנפוצים שבהם מבוססים על חומצה היאלורונית. לאזורים עמוקים מתאים לפעמים חומר סמיך יותר, קלציום הידרוקסיאפטיט. במרפאה של ד״ר ביאדר משתמשים רק בחומרים מאושרים, של חברות מובילות בארץ ובעולם.</p></div>
      </div>
      <div class="bx-film"><div class="ff"><video playsinline preload="none" poster="../../media/dr-fillers.webp" width="640" height="960" aria-label="ד״ר ביאדר מסביר על סוגי חומרי המילוי ועל האזור שמתאים לכל אחד"><source src="../../media/dr-fillers.mp4" type="video/mp4"></video>{CTL}</div>
        <div><h3>ד״ר ביאדר פותח את המגירה</h3><p class="bx-p">פחות משתי דקות, והסבר פשוט: איזה חומר מתאים לכל אזור, ולמה.</p><ul><li><b>לחיים וקו הלסת.</b> חומר סמיך, בעומק ובכמות קטנה, להרמה עדינה.</li><li><b>קפלים ליד הפה.</b> חומר רך יותר, שמתאים לאזורים שזזים.</li><li><b>מתחת לעיניים.</b> טיפות עדינות, במטרה להימנע מנפיחות.</li><li><b>איכות העור.</b> נקודות קטנות ושטחיות, לזוהר ולמרקם.</li></ul></div></div>
      <h3 class="bx-h">העומק קובע את התוצאה</h3>
      <div class="bx-depth">{''.join(f'<article>{depth(y,ry)}<h4>{h}</h4><p>{t}</p></article>' for h,t,y,ry in depths)}</div>
      <h3 class="bx-h">באילו אזורים מטפלים?</h3>
      <div class="bx-areas">{''.join(f'<div><h4>{g}</h4><dl>'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in L)+'</dl></div>' for g,L in fareas)}</div>
      <p class="bx-p bx-c">כל אזור מטופל בגישה שונה, לפי מבנה הפנים, גיל העור והרצון האישי שלכם.</p>
      <div class="bx-time"><div><b>9 חודשים עד שנה וחצי</b><span>משך התוצאה, לרוב. החומר נספג בהדרגה.</span></div><div><b>פעם בשנה</b><span>טיפול מקיף, ברוב המקרים.</span></div><div><b>אחרי כחצי שנה</b><span>טיפול תחזוקה, לפי קצב הספיגה והתוצאה הרצויה.</span></div></div>
      <p class="bx-p bx-c">העובדה שהתוצאה אינה קבועה היא יתרון: אפשר להתאים את הטיפול לאורך הזמן, לשנות סגנון או לרענן. מצד שני, כדי לשמור על התוצאה צריך לחזור על הטיפול מדי תקופה.</p>
    </div></section>

    <section class="section bx-plan" id="plan"><div class="wrap tp-two">
      <div><h2>תוכנית טיפול שנבנית בשבילכם</h2><p class="lead">בפגישת הייעוץ בוחנים את מבנה הפנים, את מצב העור ואת ההעדפות האישיות, ובונים יחד תוכנית מותאמת.</p></div>
      <div><ol class="bx-pl"><li><b>האזורים</b><span>בוחרים במה לטפל, ובמה עדיף לא לגעת.</span></li><li><b>החומר והעומק</b><span>מתאימים את סוג החומר ואת עומק ההזרקה לכל אזור.</span></li><li><b>הכמות</b><span>קובעים כמות מדויקת, שמשאירה את הפנים טבעיות.</span></li><li><b>מספר המפגשים</b><span>מתכננים כמה מפגשים נדרשים כדי להשלים את הטיפול.</span></li></ol>
      <p class="bx-p">התהליך שקוף ואחראי, וההחלטות מתקבלות יחד, בשיחה פתוחה.</p></div>
    </div></section>

    <section class="section tp-fit"><div class="wrap tp-two">
      <div><h2>למי הטיפול מתאים?</h2><p class="lead">לנשים ולגברים שרוצים.ות לרכך קמטים או להחזיר נפח, בלי ניתוח ובמראה טבעי.</p></div>
      <div class="tp-lists"><div><h3>מתאים במיוחד אם</h3><ul class="yes"><li>קמטים מופיעים כשמרימים גבות, מתרכזים או מחייכים</li><li>המבט נראה עייף או כועס, בלי קשר להרגשה</li><li>הלחיים, הרקות או השפתיים איבדו נפח</li><li>חשוב לכם שינוי עדין, שלא ייראה כמו טיפול</li></ul></div>
      <div><h3>לא מטפלים, או דוחים, אם</h3><ul class="no"><li>יש היריון או הנקה</li><li>יש זיהום או דלקת באזור ההזרקה</li><li>ידועה רגישות לאחד ממרכיבי החומר המוזרק</li><li>יש מחלת עצב-שריר, למשל מיאסטניה גרביס (לגבי בוטוקס)</li></ul></div></div>
    </div></section>

    <section class="section tp-way"><div class="wrap">
      <div class="sec-head center"><h2>איך זה עובד, צעד אחר צעד</h2></div>
      <ol class="tp-steps">{''.join(f'<li><div class="wl-pic"><img src="../../img/{a}" style="object-position:{p}" alt="{alt}" loading="lazy" decoding="async"></div><div><h3>{h}</h3><p>{t}</p></div></li>' for a,p,h,t,alt in steps)}</ol>
      <div class="tp-rec"><h3>מה קורה אחרי טיפול בוטוקס</h3><dl>{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in rec)}</dl></div>
    </div></section>

    <section class="section tp-faq"><div class="wrap tp-two"><div><h2>שאלות נפוצות על בוטוקס וחומרי מילוי</h2><p class="lead">יש לכם שאלה אחרת? <a href="#wa" data-wa>אפשר לכתוב לנו בוואטסאפ</a>.</p></div>
      <div>{''.join(f'<details{" open" if n==0 else ""}><summary>{q}</summary><p>{x}</p></details>' for n,(q,x) in enumerate(faq))}</div></div></section>

    {contact}
    <p class="wrap tp-note">המידע בעמוד הוא כללי ואינו תחליף לייעוץ רפואי אישי. חלק מהתמונות להמחשה.</p>
  </main>

'''
css=base_css+step_css+'''
/* ===== botox page ===== */
.bx-film{display:grid;grid-template-columns:.85fr 1.15fr;gap:clamp(36px,6vw,96px);align-items:center;margin-top:clamp(56px,7vw,96px)}.bx-film .ff{width:min(100%,320px);aspect-ratio:2/3;margin:12px auto 40px}.bx-film h3{font-size:clamp(1.6rem,2.4vw,2rem);line-height:1.2}
.bx-film ul{list-style:none;margin:1.2rem 0 0;padding:0}.bx-film li{padding:.75rem 0;border-top:1px solid var(--line);font-size:1.06rem;line-height:1.55;color:var(--muted)}.bx-film li b{color:var(--ink)}
@media (max-width:980px){.bx-film{grid-template-columns:1fr}.bx-film .ff{width:min(66vw,280px)}}
.bx-hero .tp-copy h1{font-size:clamp(2.3rem,4.7vw,4rem);line-height:1.08;text-wrap:balance}
.bx-hero .tp-sub{max-width:32ch}
.bx-grid{display:grid;grid-template-columns:.85fr 1.15fr;gap:clamp(36px,6vw,96px);align-items:center}
.bx-fig{position:relative;width:min(100%,420px);aspect-ratio:3/4;margin:12px auto}
.bx-face{position:absolute;inset:0;border-radius:50%;overflow:hidden;background:#F9DDCD;outline:1px solid #C29A4A;outline-offset:11px}
.bx-face img{display:block;width:100%;height:100%;object-fit:cover}
.bx-dot{position:absolute;display:grid;place-items:center;width:34px;height:34px;margin:-17px 0 0 -17px;border-radius:50%;background:#fff;border:1px solid #C29A4A;color:#94691F;font:700 1rem/1 var(--font-body);transition:transform .3s,background .3s,color .3s}
.bx-dot::before{content:"";position:absolute;inset:-12px;z-index:-1;border-radius:50%;background:radial-gradient(closest-side,rgba(255,243,220,.95),rgba(255,243,220,0))}
.bx-nav{display:flex;flex-wrap:wrap;gap:.4rem 1.6rem;margin-top:1.5rem}.bx-nav a{display:inline-flex;align-items:center;min-height:44px;font-weight:600;color:var(--mauve-deep);text-decoration:underline;text-decoration-color:#C29A4A;text-underline-offset:7px}
.bx-map,.bx-fill,.bx-plan{scroll-margin-top:60px}.tp-o3 a{color:var(--mauve-deep);text-decoration:underline;text-underline-offset:4px}
.bx-fill .lead{margin-top:.8rem;text-wrap:pretty}.bx-p{margin-top:1rem;color:var(--muted);font-size:1.08rem;line-height:1.7;max-width:60ch;text-wrap:pretty}.bx-c{margin-inline:auto;text-align:center;text-wrap:balance}
.bx-h{margin:clamp(48px,6vw,80px) 0 1.6rem;text-align:center;font-size:clamp(1.6rem,2.4vw,2rem);line-height:1.2}
.bx-depth{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(20px,3vw,44px)}.bx-depth article{text-align:center}.bx-depth svg{display:block;width:100%;border-radius:14px;background:#fff;border:1px solid var(--line)}
.bx-depth h4,.bx-areas h4{font-family:var(--font-display);font-size:1.3rem;line-height:1.3}.bx-depth h4{margin:1rem 0 0}.bx-areas h4{margin:0}.bx-depth p{margin-top:.25rem;color:var(--muted);font-size:1.06rem;line-height:1.6}
.bx-areas{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(24px,3.4vw,52px)}.bx-areas>div{border-top:2px solid #C29A4A;padding-top:1rem}.bx-areas dl{margin:.6rem 0 0}.bx-areas dl div{padding:.65rem 0;border-top:1px solid var(--line)}.bx-areas dl div:first-child{border-top:0}
.bx-areas dt{font-weight:700;font-size:1.08rem}.bx-areas dd{margin:.1rem 0 0;color:var(--muted);font-size:1.04rem;line-height:1.5}
.bx-time{display:grid;grid-template-columns:repeat(3,1fr);margin:clamp(40px,5vw,64px) 0 0;padding:1.8rem 1rem;background:#fff;border:1px solid #C29A4A;border-radius:28px;text-align:center}.bx-time div{padding:0 1.2rem}.bx-time div+div{border-inline-start:1px solid rgba(194,154,74,.5)}.bx-time b{display:block;font-family:var(--font-display);font-size:1.4rem;line-height:1.3;color:var(--mauve-deep)}.bx-time span{display:block;margin-top:.25rem;color:var(--muted);font-size:1.02rem;line-height:1.5;text-wrap:balance}
.bx-plan{background:var(--surface)}.bx-pl{list-style:none;counter-reset:q;margin:0;padding:0}.bx-pl li{counter-increment:q;display:grid;grid-template-columns:34px 10rem 1fr;gap:1rem;align-items:baseline;padding:.9rem 0;border-bottom:1px solid var(--line)}.bx-pl li::before{content:counter(q);display:grid;place-items:center;width:32px;height:32px;border:1px solid #C29A4A;border-radius:50%;color:#94691F;font-weight:700}.bx-pl b{font-family:var(--font-display);font-size:1.25rem;line-height:1.3}.bx-pl span{color:var(--muted);font-size:1.06rem;line-height:1.55}
.bx-map .lead{margin-top:.8rem;max-width:50ch;text-wrap:pretty}
.bx-list{list-style:none;counter-reset:n;margin:1.6rem 0 0;padding:0}
.bx-list li{counter-increment:n;position:relative;padding:1.1rem 3.4rem 1.1rem 0;border-top:1px solid var(--line)}
.bx-list li::before{content:counter(n);position:absolute;right:0;top:1.1rem;display:grid;place-items:center;width:34px;height:34px;border:1px solid #C29A4A;border-radius:50%;background:#fff;color:#94691F;font-weight:700;transition:background .3s,color .3s}
.bx-list h3{font-size:1.4rem;line-height:1.3}.bx-list p{margin-top:.25rem;color:var(--muted);font-size:1.06rem;line-height:1.65;text-wrap:pretty}.bx-list b{color:var(--ink)}
@media (hover:hover){.bx-list li:hover::before{background:#94691F;color:#fff}
.bx-grid:has(li[data-z="1"]:hover) .z1,.bx-grid:has(li[data-z="2"]:hover) .z2,.bx-grid:has(li[data-z="3"]:hover) .z3{background:#94691F;color:#fff;transform:scale(1.18)}}
.tp-doc p+p{margin-top:.9rem}.tp-doc h2{font-size:var(--fs-h2);line-height:1.15;margin-bottom:.9rem}
.tp-steps .wl-pic img{width:100%;height:100%;object-fit:cover}
@media (prefers-reduced-motion:reduce){.bx-dot{transition:none}}
@media (max-width:980px){
  .bx-grid{grid-template-columns:1fr}.bx-fig{width:min(76vw,340px)}
  .bx-areas{grid-template-columns:1fr}
'''+step_mob+'''
}
@media (max-width:620px){.bx-depth,.bx-time{grid-template-columns:1fr}.bx-time div+div{border-inline-start:0;border-top:1px solid rgba(194,154,74,.5);margin-top:1.1rem;padding-top:1.1rem}.bx-pl li{grid-template-columns:34px 1fr;row-gap:.1rem}.bx-pl span{grid-column:2}}
'''
ld=[{"@context":"https://schema.org","@type":"MedicalProcedure","name":"בוטוקס במצח, בין הגבות ובצידי העיניים","alternateName":["הזרקת בוטוקס","Botulinum toxin injection"],"procedureType":"https://schema.org/NoninvasiveProcedure","bodyLocation":"מצח, בין הגבות, צידי העיניים","description":D},
{"@context":"https://schema.org","@type":"MedicalProcedure","name":"חומרי מילוי לפנים","alternateName":["הזרקת חומצה היאלורונית","Dermal fillers"],"procedureType":"https://schema.org/NoninvasiveProcedure","bodyLocation":"פנים"},
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":x}} for q,x in faq]}]
o=ab(head)+css+'</style>\n<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>\n'+shell+main+foot+j+tail
os.makedirs('peach-original/botox',exist_ok=True); open('peach-original/botox/index.html','w',encoding='utf-8',newline='\n').write(o)
t=re.sub(r'<[^>]+>',' ',main); print('words',len(t.split()),'botox',t.count('בוטוקס'),'emdash','—' in main)
print('missing',[u for u in set(re.findall(r'(?:src|poster|data-src)="(\.\./[^"]+)"',o)) if not os.path.exists('peach-original/botox/'+u)])
