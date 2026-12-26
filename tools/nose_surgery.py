# run from the repo root: python -X utf8 tools/nose_surgery.py   (rerun after any change to the home header/menu/CSS)
import re,json,os
H=open('peach-original/index.html',encoding='utf-8').read().replace('\r\n','\n')
SRC=open('tools/breast_lift.py',encoding='utf-8').read()
base_css=re.search(r"\ncss='''(.*?)'''",SRC,re.S).group(1)
def ab(x):
    x=x.replace('href="breast-lift/','href="../breast-lift/').replace('href="nose-surgery/"','href="./"').replace('href="nose-surgery/#','href="#')
    x=x.replace('../img/','../../img/').replace('../media/','../../media/')
    return re.sub(r'href="#(?!contact|wa|methods)([\w-]*)"',r'href="../#\1"',x)
def cut(s,a,b): i=s.index(a); return s[i:s.index(b,i)]
k=H.index('</style>',H.index('LAYOUT CONCEPT')); head=re.sub(r'<link rel="preload" as="video"[^>]*>\n','',H[:k])
T='ניתוח אף בתל אביב | ד״ר ביאדר בלאל, כירורג פלסטי'; D='ניתוח אף אצל ד״ר ביאדר בלאל, מומחה בכירורגיה פלסטית: לפני ואחרי, גישה סגורה ופתוחה, החלמה ותיקון ניתוח קודם.'
assert len(T)<=60 and len(D)<=120,(len(T),len(D))
head=re.sub(r'<title>.*?</title>',f'<title>{T}</title>\n<meta name="description" content="{D}">',head)
shell=ab(H[k+8:H.index('<main id="top">')])
contact=cut(H,'<section class="section" id="contact"','</section>')+'</section>'
def rep(s,a,b): assert a in s,a; return s.replace(a,b)
contact=rep(contact,'פגישת ייעוץ היא הצעד הראשון. נכיר, נבין מה חשוב לכם, ונבנה יחד את התהליך הנכון.','בפגישת הייעוץ נבדוק את האף ואת הנשימה, נבין מה חשוב לך, ונסביר בפשטות מה אפשר להשיג. בלי התחייבות ובלי לחץ. עלות הפגישה מקוזזת אם נסגר ניתוח.')
contact=rep(contact,'מה תרצו לשתף','מה חשוב לך לשתף'); contact=rep(contact,'<option>ניתוח אף</option>','<option selected>ניתוח אף</option>')
foot=ab(cut(H,'  <footer>','<script>\n(function(){\n  "use strict"'))
js=H[H.index('<script>\n(function(){\n  "use strict"'):]
j=js[:js.index('  /* COVERFLOW */')]+cut(js,'  /* BEFORE / AFTER','  /* HERO: keep blurred')
j=rep(j,'כדי שנחזור אליכם','ונחזור אליך בהקדם'); j=rep(j,'היי, הגעתי מהאתר ואשמח לתאם פגישת ייעוץ','היי, הגעתי מעמוד ניתוח אף באתר ואשמח לתאם פגישת ייעוץ')
j=rep(j,'setSplit(50);','setSplit(+stage.dataset.start||50);')
j+='''
  /* films play inside their own frame. The hero one starts by itself, muted (browsers allow only that); its sound button restarts it with sound */
  (function(){
    var still=matchMedia("(prefers-reduced-motion:reduce)").matches,all=[];
    [].forEach.call(document.querySelectorAll(".ff"),function(f){
      var v=f.querySelector("video"),pb=f.querySelector(".ff-p"),sb=f.querySelector(".ff-s"),auto=f.hasAttribute("data-auto"),away=false,heard=!auto;
      function ui(){
        f.classList.toggle("on",!v.paused);f.classList.toggle("snd",!v.muted);
        pb.setAttribute("aria-label",v.paused?"הפעלת הסרטון":"עצירת הסרטון");
        sb.querySelector("em").textContent=v.muted?"להפעלת קול":"להשתקה";
      }
      function solo(){all.forEach(function(o){if(o!==v&&!o.muted)o.pause();});}
      function play(){f.classList.add("st");if(!v.muted)solo();var r=v.play();if(r)r.catch(function(){});}
      all.push(v);
      function flip(){away=false;v.paused?play():v.pause();}
      pb.addEventListener("click",flip);v.addEventListener("click",flip);
      sb.addEventListener("click",function(){
        v.muted=!v.muted;
        if(!v.muted){if(!heard){heard=true;v.currentTime=0;}play();}
      });
      ["play","pause","volumechange"].forEach(function(e){v.addEventListener(e,ui);});
      new IntersectionObserver(function(en){
        if(!en[en.length-1].isIntersecting){if(!v.paused){away=true;v.pause();}}
        else if(away){away=false;play();}
      }).observe(v);
      if(auto&&!still)play();
      ui();
    });
  })();

  /* before/after: thumbnails choose which pair is on the big stage */
  (function(){
    var t=[].slice.call(document.querySelectorAll(".nb-th")),p=document.querySelectorAll(".nb-case");
    function pick(i,f){t.forEach(function(b,n){var o=n===i;b.setAttribute("aria-selected",o);b.tabIndex=o?0:-1;p[n].hidden=!o;});if(f)t[i].focus();}
    t.forEach(function(b,i){
      b.addEventListener("click",function(){pick(i);});
      b.addEventListener("keydown",function(e){var k={ArrowLeft:1,ArrowRight:-1}[e.key];if(k){e.preventDefault();pick((i+k+t.length)%t.length,true);}});
    });
  })();
})();
</script>
'''
tail=ab(H[H.index('<button class="a11y-btn"'):])
CTL='<div class="ff-c"><button type="button" class="ff-p" aria-label="הפעלת הסרטון"><svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path class="pl" d="M8 5v14l11-7z"/><path class="ps" d="M7 5h4v14H7zM14 5h4v14h-4z"/></svg></button><button type="button" class="ff-s"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500z" fill="currentColor"/><path class="w" d="M15.500 9a4.200 4.200 0 0 1 0 6M18 6.500a7.800 7.800 0 0 1 0 11"/><path class="x" d="M16 9.500l5 5M21 9.500l-5 5"/></svg><em>להפעלת קול</em></button></div>'
wa='<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'+re.search(r'data-wa aria-label="שיחה בוואטסאפ">\s*<svg[^>]*>(.*?)</svg>',H,re.S).group(1)+'</svg>'

cases=[('w1-front','מטופלת','מבט חזית','מבט חזית'),('w1-side','מטופלת','מבט צד','אותה מטופלת, מבט צד'),('m1-front','מטופל','מבט חזית','מטופל, מבט חזית'),('w2-front','מטופלת','אף וסנטר','ניתוח אף והרמת סנטר, מבט חזית')]
def stage(n,who,short,full,i):
    after=('אותה מטופלת' if who=='מטופלת' else 'אותו מטופל')
    lz='' if i==0 else ' loading="lazy"'
    return f'''<figure class="nb-case" role="tabpanel" id="nbp{i}" aria-labelledby="nbt{i}"{'' if i==0 else ' hidden'}><div class="ba-stage" data-ba{' data-start="76"' if n=='w1-side' else ''}>
        <img class="ba-before" src="../../img/nose-{n}-before.webp" width="780" height="1040" alt="{who} לפני ניתוח אף, {short}"{lz} decoding="async" draggable="false">
        <img class="ba-after" src="../../img/nose-{n}-after.webp" width="780" height="1040" alt="{after} אחרי ניתוח אף אצל ד״ר ביאדר, {short}"{lz} decoding="async" draggable="false">
        <div class="ba-handle"></div><div class="ba-knob" role="slider" aria-label="השוואת לפני ואחרי, {full}" aria-valuemin="0" aria-valuemax="100" aria-valuenow="50" tabindex="0"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M8 7l-4 5 4 5M16 7l4 5-4 5"/></svg></div>
      </div><figcaption><b>לפני</b><span>{full}</span><b>אחרי</b></figcaption></figure>'''
thumbs=''.join(f'<button type="button" class="nb-th" role="tab" id="nbt{i}" aria-controls="nbp{i}" aria-selected="{"true" if i==0 else "false"}" tabindex="{0 if i==0 else -1}"><img src="../../img/nose-{n}-after.webp" width="780" height="1040" alt="" loading="lazy" decoding="async"><span><b>{w}</b>{s}</span></button>' for i,(n,w,s,f) in enumerate(cases))

ic=lambda p:f'<svg viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'
facts=[(ic('<circle cx="12" cy="12" r="8.5"/><path d="M12 7v5l3.2 2"/>'),'משך הניתוח','שעה עד שלוש'),
(ic('<path d="M19.5 14.2A8 8 0 1 1 9.8 4.5a6.4 6.4 0 0 0 9.7 9.7z"/>'),'הרדמה','לרוב כללית'),
(ic('<path d="M5 10h11v4.5a4.5 4.5 0 0 1-4.5 4.5h-2A4.5 4.5 0 0 1 5 14.5z"/><path d="M16 11.2h1.3a2.3 2.3 0 0 1 0 4.6H16M8.5 4.5c-.8 1 .8 1.7 0 2.8M12.5 4.5c-.8 1 .8 1.7 0 2.8"/>'),'חזרה לשגרה קלה','שבוע עד 10 ימים'),
(ic('<path d="M5 19c7 0 13-5 14-14-9 1-14 7-14 14zM5 19l7.5-7.5"/>'),'תוצאה סופית','עד שנה')]

# profile line drawing (own illustration, traced freely) with numbered points
P='M205 -6C196 22 178 44 170 70C166 84 168 92 166 101C162 112 160 118 156 128C146 150 128 176 116 194C109 205 114 216 127 220C140 224 152 224 158 231C162 239 156 246 151 254C145 263 148 271 160 275C154 281 150 289 155 297C160 306 167 309 164 319C158 334 156 350 166 363C180 380 206 385 232 389C262 394 282 414 292 446'
pts=[(143,152,'גב האף','הקו שבין העיניים לקצה: ליישר, לעדן גבנון, לשמור על רכות.'),(113,203,'קצה האף','לצמצם, להרים או לחדד, במידה שנשארת טבעית.'),(166,211,'הנחיריים','הצרה עדינה, כשיש בה צורך. לעיתים נשאר סימן קטן בקפל.'),(160,238,'הזווית עם השפה','משפיעה על המראה גם במבט צד וגם בחיוך.'),(161,350,'הסנטר','לא חלק מהאף, אבל קובע איך הוא נראה. לכן בודקים את שניהם יחד.')]
prof=f'<svg viewBox="40 0 300 440" preserveAspectRatio="xMidYMid slice" role="img" aria-label="איור פרופיל פנים עם חמש נקודות: גב האף, קצה האף, הנחיריים, הזווית עם השפה והסנטר"><path d="{P} L350 450 L350 -10 Z" fill="#F9DDCD"/><path d="{P}" fill="none" stroke="#B25E3C" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><path d="M196 128C206 118 222 117 234 124M200 134C208 128 220 128 228 133M184 98C200 86 224 85 244 96M172 215C164 205 176 194 185 205" fill="none" stroke="#B25E3C" stroke-width="2" stroke-linecap="round"/><path d="M102 190V362" stroke="#94691F" stroke-width="1.3" stroke-dasharray="5 5"/>'+''.join(f'<g><circle cx="{x+dx}" cy="{y+dy}" r="11" fill="#fff" stroke="#C29A4A"/><text x="{x+dx}" y="{y+dy+4.6}" text-anchor="middle" font-size="13" font-weight="700" fill="#94691F">{i}</text></g>' for i,((x,y,_,_),(dx,dy)) in enumerate(zip(pts,[(-22,-8),(-30,0),(34,-4),(-36,8),(-24,6)]),1))+'</svg>'

steps=[('nose-step-consult.webp','50% 50%','פגישת ייעוץ','מקשיבים, בודקים את האף ואת הנשימה, ומבינים מה חשוב לשנות ומה לשמור.','ד״ר ביאדר מסביר למטופל על ניתוח האף'),
('clinic-office.jpg','62% 52%','תכנון אישי','בוחרים גישה, סגורה או פתוחה, ומתאמים ציפיות על בסיס מה שריאלי.','ד״ר ביאדר בחדר הייעוץ שלו'),
('nose-step-or.webp','50% 50%','הניתוח','בחדר ניתוח, עם רופא מרדים. בסיומו מונח על האף סד קטן ששומר עליו.','ד״ר ביאדר מתכונן לניתוח'),
('portrait.jpg','50% 12%','ליווי והחלמה','הסרת הסד, ביקורות מסודרות ומענה לשאלות לאורך הדרך.','ד״ר ביאדר מטפל במרפאה')]
rec=[('בימים הראשונים','תחושת גודש, נפיחות וסימנים כחולים סביב העיניים. נחים עם ראש מורם.'),('אחרי כשבוע','מסירים את הסד. הרבה אנשים חוזרים אז לעבודה וללימודים.'),('אחרי כחודש','חזרה הדרגתית לספורט, באישור הרופא. רוב הנפיחות כבר ירדה.'),('עד שנה','הקצה ממשיך להתעדן והתוצאה הסופית מתייצבת.')]
faq=[('מה ההבדל בין ניתוח אף סגור לפתוח?','בניתוח סגור כל החתכים נמצאים בתוך הנחיריים. בניתוח פתוח מוסיפים חתך קטן בעור שבין הנחיריים, שמאפשר לראות את מבנה האף במלואו. הבחירה תלויה במה שצריך לתקן, ולא בשאלה איזו שיטה טובה יותר.'),
('מאיזה גיל אפשר לעבור ניתוח אף?','אחרי שהאף סיים לגדול, בדרך כלל לקראת סוף גיל ההתבגרות. הגיל המדויק משתנה מאדם לאדם ונקבע בבדיקה. מתחת לגיל 18 נדרשת הסכמת הורים.'),
('האם ניתוח אף כואב?','רוב המנותחים מתארים לחץ וגודש יותר מאשר כאב. בימים הראשונים נעזרים במשככי כאבים, לפי הנחיית הרופא.'),
('מתי רואים את התוצאה הסופית?','שינוי רואים כבר כשמסירים את הסד, אבל האף עדיין נפוח. רוב הנפיחות יורדת בחודשים הראשונים, והקצה ממשיך להתעדן עד שנה, ולעיתים מעט יותר.'),
('אפשר לשפר גם את הנשימה באותו ניתוח?','לעיתים כן. אם הבדיקה מראה סטייה של מחיצת האף או היצרות, אפשר לשלב את התיקון בתוכנית הניתוח. לפעמים נדרשת גם בדיקה של רופא אף אוזן גרון.'),
('עברתי כבר ניתוח אף ואני לא שלם עם התוצאה. מה עושים?','בדרך כלל ממתינים כשנה מהניתוח הקודם, עד שהרקמות מתייצבות. לאחר מכן בודקים מה השתנה, כמה סחוס נשאר, ומה אפשר לשפר באופן ריאלי.'),
('מתי אפשר לחזור להרכיב משקפיים?','משקפיים לוחצים על גשר האף, ולכן בשבועות הראשונים צריך להימנע מכך או להיעזר בפתרון זמני. ההנחיה המדויקת ניתנת בביקורת. עדשות מגע הן לרוב חלופה נוחה.'),
('מה הסיכונים בניתוח אף?','כמו בכל ניתוח, ייתכנו דימום, זיהום, תגובה להרדמה, אסימטריה, קושי בנשימה, שינוי בתחושה או צורך בתיקון נוסף. בפגישה עוברים על הכול בפתיחות, לפני שמחליטים.'),
('כמה עולה ניתוח אף?','המחיר נקבע לפי מורכבות הניתוח, הגישה, משך הניתוח והמקום שבו הוא מתבצע, ולפי השאלה אם מדובר בניתוח ראשון או חוזר. אחרי הבדיקה מקבלים הצעה מסודרת. עלות פגישת הייעוץ מקוזזת אם נסגר ניתוח.')]
faq[5]=('עברתי ניתוח אף בעבר והתוצאה מאכזבת. מה עושים?',faq[5][1])
rev=[('היום הורדתי את הגבס ואני לא יכולה לתאר כמה אני מאושרת. האף יצא עדין, טבעי ומדויק לפנים שלי, בדיוק כמו שדמיינתי.','ל.&nbsp;נחמני','ניתוח אף משולב'),
('הגעתי אחרי שנים של אכזבה מניתוח אף קודם, עם לא מעט חששות. כבר מהרגע הראשון הרגשתי שאני בידיים מקצועיות, עם רופא קשוב, סבלני ויסודי.','ל.&nbsp;תייר','תיקון ניתוח אף')]
for q,_,_ in rev: assert q in H,q

main=f'''<main id="top">
    <section class="tp-hero nh"><div class="wrap tp-hgrid">
      <div class="tp-copy">
        <nav class="tp-crumb" aria-label="מיקום באתר"><a href="../">דף הבית</a><span aria-hidden="true">/</span><a href="../#treatments">הטיפולים</a><span aria-hidden="true">/</span><span aria-current="page">ניתוח אף</span></nav>
        <h1>ניתוח אף</h1>
        <p class="tp-sub">אף שמתאים לפנים שלך, במראה עדין וטבעי.</p>
        <p class="tp-lead">האף נמצא במרכז הפנים, ולכן גם שינוי קטן בו מורגש. אצל נשים וגברים כאחד, ד״ר ביאדר מתכנן את הניתוח לפי תווי הפנים, הנשימה ומה שחשוב לך לשמור.</p>
        <div class="tp-cta"><a class="btn btn-primary" href="#contact">לתיאום פגישת ייעוץ</a><a class="tp-wa" href="#wa" data-wa>{wa}שאלה בוואטסאפ</a></div>
        <p class="tp-sign"><b>ד״ר ביאדר בלאל</b> מומחה בכירורגיה פלסטית · דירוג 5.0 לפי 222 חוות דעת</p>
      </div>
      <div class="ff nh-film" data-auto><video autoplay muted loop playsinline preload="auto" poster="../../media/nose-film-poster.webp" width="720" height="900" aria-label="ד״ר ביאדר מסביר למטופל על ניתוח אף, מתכונן ומנתח"><source src="../../media/nose-film.mp4" type="video/mp4"></video>{CTL}</div>
    </div></section>

    <section class="section nb" id="before-after"><div class="wrap nb-grid">
      <div class="nb-copy"><h2>ניתוח אף, לפני ואחרי</h2><p class="lead">אפשר לגרור את הכפתור לצדדים ולראות את ההבדל. השינוי עדין, והפנים נשארות אותן פנים.</p>
        <div class="nb-ths" role="tablist" aria-label="בחירת זוג תמונות">{thumbs}</div>
        <p class="nb-note">תמונות של מטופלים של ד״ר ביאדר. התמונות יושרו לאותו גודל ולאותו קו עיניים, כדי שההשוואה תהיה הוגנת. התוצאה משתנה מאדם לאדם.</p></div>
      <div class="nb-stage">{''.join(stage(*c,i) for i,c in enumerate(cases))}</div>
    </div></section>

    <section class="tp-facts nf" aria-label="הניתוח בקצרה"><div class="wrap"><dl>{''.join(f'<div>{s}<dt>{a}</dt><dd>{b}</dd></div>' for s,a,b in facts)}</dl><p>הזמנים משוערים ומשתנים מאדם לאדם.</p></div></section>

    <section class="section np"><div class="wrap np-grid">
      <div class="np-fig">{prof}</div>
      <div><h2>מה אפשר לשנות בניתוח אף?</h2><p class="lead">ניתוח אף, או רינופלסטיקה, מעצב את העצם ואת הסחוס. לא מחפשים אף מושלם, אלא אף ששייך לפנים שלך.</p>
        <ol class="np-list">{''.join(f'<li><b>{a}</b><span>{b}</span></li>' for _,_,a,b in pts)}</ol></div>
    </div></section>

    <section class="section nm" id="methods"><div class="wrap">
      <div class="sec-head center"><h2>ניתוח אף סגור או פתוח?</h2><p class="lead">שתי הגישות טובות. ההבדל הוא במקום החתכים, והבחירה נעשית לפי האף שלך.</p></div>
      <div class="nm-grid">
        <article><h3>גישה סגורה</h3><p>כל החתכים נמצאים בתוך האף, בלי צלקת חיצונית בין הנחיריים.</p><ul><li>מתאימה להסרת גבנון ולעידון הקצה</li><li>ההחלמה לרוב מהירה יותר</li><li>דורשת מיומנות, כי שדה הראייה מצומצם</li></ul></article>
        <figure class="nm-film"><div class="ff"><video playsinline preload="none" poster="../../img/nose-closed-poster.webp" width="630" height="840" aria-label="ד״ר ביאדר מסביר על ניתוח אף סגור"><source src="../../media/nose-closed.mp4" type="video/mp4"></video>{CTL}</div>
          <figcaption><b>ד״ר ביאדר מסביר תוך כדי ניתוח</b><small>דקה אחת · כולל צילום מחדר הניתוח</small></figcaption></figure>
        <article><h3>גישה פתוחה</h3><p>נוסף חתך קטן בעור שבין הנחיריים, שבדרך כלל מיטשטש עם הזמן.</p><ul><li>מתאימה למבנה מורכב ולאסימטריה</li><li>נפוצה בניתוחים חוזרים</li><li>הנפיחות בקצה עשויה להימשך יותר</li></ul></article>
      </div>
    </div></section>

    <section class="section tp-fit"><div class="wrap tp-two">
      <div><h2>למי מתאים ניתוח אף?</h2><p class="lead">לנשים ולגברים שמשהו באף מפריע להם לאורך זמן, במראה, בנשימה או בשניהם.</p></div>
      <div class="tp-lists"><div><h3>כדאי לשקול ניתוח אם</h3><ul class="yes"><li>גבנון, קצה צנוח או אף רחב מפריעים לך</li><li>יש אסימטריה, מלידה או אחרי חבלה</li><li>הנשימה דרך האף לא נוחה</li><li>ניתוח קודם לא הביא לתוצאה הרצויה</li></ul></div>
      <div><h3>עדיף להמתין אם</h3><ul class="no"><li>האף עדיין גדל</li><li>עברה פחות משנה מניתוח אף קודם</li><li>יש דלקת פעילה או בעיה רפואית לא מאוזנת</li><li>ההחלטה מגיעה מלחץ של מישהו אחר</li></ul></div></div>
    </div></section>

    <section class="section tp-opt nx"><div class="wrap">
      <div class="sec-head center"><h2>יותר ממראה</h2></div>
      <div class="tp-o3"><article><h3>יופי ונשימה, יחד</h3><p>שינוי בצורת האף משפיע גם על מעבר האוויר. לכן בודקים את המחיצה ואת התמיכה של האף לפני שמתכננים את המראה.</p></article>
      <article><h3>תיקון ניתוח אף</h3><p>ניתוח חוזר מורכב יותר: יש צלקות, ולעיתים חסר סחוס. מתחילים בבדיקה יסודית ובשיחה כנה על מה שאפשר לשפר.</p></article>
      <article><h3>אף וסנטר</h3><p>סנטר קטן גורם לאף להיראות גדול יותר. לפעמים שילוב של הרמת סנטר מאפשר שינוי עדין יותר באף עצמו.</p></article></div>
    </div></section>

    <section class="section tp-way"><div class="wrap">
      <div class="sec-head center"><h2>איך זה עובד, צעד אחר צעד</h2></div>
      <ol class="tp-steps">{''.join(f'<li><div class="wl-pic"><img src="../../img/{a}" style="object-position:{p}" alt="{alt}" loading="lazy" decoding="async"></div><div><h3>{h}</h3><p>{t}</p></div></li>' for a,p,h,t,alt in steps)}</ol>
      <div class="tp-rec"><h3>ההחלמה מניתוח אף</h3><dl>{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in rec)}</dl></div>
    </div></section>

    <section class="tp-doc"><div class="wrap tp-dgrid">
      <div class="tp-dimg"><img src="../../img/lift-or.webp" width="1400" height="933" alt="ד״ר ביאדר בלאל בזמן ניתוח" loading="lazy" decoding="async"></div>
      <div><blockquote>“צריך לעשות את זה בצורה חכמה ומעודנת.”</blockquote><p>כך ד״ר ביאדר מסביר את הגישה שלו תוך כדי ניתוח: להסיר רק מה שצריך, לשמור על התמיכה של האף ועל הנשימה, ולהימנע ממראה מלאכותי. הוא מומחה בכירורגיה פלסטית, עם למעלה מ-12 שנות ניסיון ותת-התמחות בכירורגיה קרניופציאלית, התחום שעוסק במבנה הפנים.</p><a class="tp-link" href="../#about">עוד על ד״ר ביאדר</a></div>
    </div></section>

    <section class="section nr"><div class="wrap"><h2>מה מספרים המטופלים</h2><div class="nr-grid">{''.join(f'<figure><blockquote>{q}</blockquote><figcaption><b>{n}</b>{t}</figcaption></figure>' for q,n,t in rev)}</div></div></section>

    <section class="section tp-faq"><div class="wrap tp-two"><div><h2>שאלות נפוצות על ניתוח אף</h2><p class="lead">יש לך שאלה אחרת? <a href="#wa" data-wa>אפשר לכתוב לנו בוואטסאפ</a>.</p></div>
      <div>{''.join(f'<details{" open" if n==0 else ""}><summary>{q}</summary><p>{x}</p></details>' for n,(q,x) in enumerate(faq))}</div></div></section>

    {contact}
    <p class="wrap tp-note">המידע בעמוד הוא כללי ואינו תחליף לייעוץ רפואי אישי.</p>
  </main>

'''
css=base_css+'''
/* ===== nose page ===== */
.nh .tp-hgrid{grid-template-columns:1.08fr .92fr}
.ff{position:relative}
.ff video{display:block;width:100%;height:100%;object-fit:cover;border-radius:50%;outline:1px solid #C29A4A;outline-offset:12px;background:var(--mauve-soft);cursor:pointer}
.ff-c{position:absolute;left:50%;bottom:0;transform:translate(-50%,60%);display:flex;gap:.7rem}
.ff-c button{display:flex;align-items:center;justify-content:center;gap:.55rem;height:52px;min-width:52px;padding:0;border:1px solid #C29A4A;border-radius:99px;background:#fff;color:var(--mauve-deep);box-shadow:0 0 0 5px var(--mauve-soft);cursor:pointer;transition:background .3s,color .3s}
.ff-c .ff-s{padding:0 1.1rem;font:600 1rem var(--font-body);white-space:nowrap}.ff-s em{font-style:normal}
.ff-c button:hover{background:var(--mauve-deep);color:#fff}.ff-c button:focus-visible{outline:3px solid var(--mauve-deep);outline-offset:6px}
.ff .ps,.ff.on .pl,.ff .w,.ff.snd .x{display:none}.ff.on .ps,.ff.snd .w{display:inline}
.ff:not([data-auto]):not(.st) .ff-s{display:none}
.nh-film{width:min(100%,500px);aspect-ratio:4/5;margin-inline:auto;margin-bottom:34px}
.nm-film .ff{aspect-ratio:3/4;margin:12px}
.nb{background:var(--surface)}
.nb-grid{display:grid;grid-template-columns:1fr 1fr;gap:clamp(32px,6vw,96px);align-items:center}
.nb .lead{margin-top:.9rem;text-wrap:pretty;max-width:44ch}
.nb-stage{width:min(100%,450px);margin-inline:auto}
.nb-case{margin:0}.nb-case[hidden]{display:none}
.nb-case .ba-stage{margin:12px;border-radius:50%;box-shadow:none;outline:1px solid #C29A4A;outline-offset:11px}
.nb-case figcaption{direction:ltr;display:flex;justify-content:space-between;align-items:baseline;gap:1rem;margin-top:1.7rem;padding-inline:4%}
.nb-case figcaption b{font-family:var(--font-display);font-size:1.4rem;line-height:1.2}.nb-case figcaption b:last-child{color:var(--mauve-deep)}
.nb-case figcaption span{direction:rtl;text-align:center;font-size:1rem;color:var(--muted);text-wrap:balance}
.nb-ths{display:grid;grid-template-columns:repeat(4,1fr);gap:clamp(8px,1.4vw,20px);max-width:520px;margin-top:2rem}
.nb-th{padding:0;border:0;background:none;cursor:pointer;font:inherit;color:var(--muted);text-align:center}
.nb-th img{display:block;width:calc(100% - 12px);max-width:96px;height:auto;aspect-ratio:3/4;object-fit:cover;margin:6px auto;border-radius:50%;outline:1px solid var(--line);outline-offset:5px;transition:outline-color .3s}
.nb-th span{display:block;margin-top:.9rem;font-size:.95rem;line-height:1.35}.nb-th b{display:block;color:var(--ink)}
.nb-th:hover img{outline-color:#C29A4A}.nb-th[aria-selected=true] img{outline:2px solid #C29A4A}.nb-th[aria-selected=true] b{color:var(--mauve-deep)}
.nb-th:focus-visible{outline:3px solid var(--mauve-deep);outline-offset:4px;border-radius:12px}
.nb-note{margin-top:1.7rem;font-size:.95rem;line-height:1.65;color:var(--muted);max-width:56ch;text-wrap:pretty}
.nf{padding-top:clamp(48px,5vw,72px)}.nf dd{font-size:1.4rem}
.np-grid{display:grid;grid-template-columns:.8fr 1.2fr;gap:clamp(32px,6vw,96px);align-items:center}
.np-fig{width:min(100%,380px);aspect-ratio:3/4;margin:12px auto;border-radius:50%;overflow:hidden;background:var(--surface);outline:1px solid #C29A4A;outline-offset:11px}
.np-fig svg{display:block;width:100%;height:100%}.np-fig text{font-family:var(--font-body)}
.np .lead{margin-top:.8rem;text-wrap:pretty;max-width:52ch}
.np-list{list-style:none;counter-reset:n;margin:1.6rem 0 0;padding:0}
.np-list li{counter-increment:n;display:grid;grid-template-columns:34px 9.5rem 1fr;gap:1rem;align-items:baseline;padding:.85rem 0;border-top:1px solid var(--line)}
.np-list li::before{content:counter(n);display:grid;place-items:center;width:30px;height:30px;border:1px solid #C29A4A;border-radius:50%;background:#fff;color:#94691F;font-weight:700;font-size:.95rem}
.np-list b{font-family:var(--font-display);font-size:1.25rem;line-height:1.3}.np-list span{color:var(--muted);font-size:1.06rem;line-height:1.55;text-wrap:pretty}
.nm{background:linear-gradient(var(--surface-2),var(--mauve-soft));scroll-margin-top:70px}
.nm .lead,.nx .lead{margin-top:.8rem}
.nm-grid{display:grid;grid-template-columns:1fr minmax(240px,300px) 1fr;gap:clamp(28px,5vw,76px);align-items:center}
.nm article h3{font-size:1.75rem;line-height:1.2}.nm article>p{margin-top:.6rem;font-size:1.1rem;line-height:1.65;color:var(--muted);text-wrap:pretty}
.nm ul{list-style:none;margin:1.1rem 0 0;padding:0}.nm li{padding:.75rem 0;border-top:1px solid rgba(194,154,74,.5);font-size:1.06rem;line-height:1.5}
.nm-film{margin:0;text-align:center}.nm-film figcaption{margin-top:3.3rem}.nm-film figcaption b{display:block;font-family:var(--font-display);font-size:1.2rem;line-height:1.35;text-wrap:balance}.nm-film small{display:block;margin-top:.3rem;font-size:.95rem;color:var(--muted)}
.nx{background:none;padding-top:0}
.nr-grid{display:grid;grid-template-columns:1fr 1fr;gap:clamp(28px,5vw,72px);margin-top:1.6rem}
.nr figure{margin:0;display:flex;flex-direction:column}.nr figure::before{content:"”";height:2.4rem;font-family:var(--font-display);font-size:5rem;line-height:1;color:#C29A4A}
.nr blockquote{margin:0;font-family:var(--font-display);font-size:clamp(1.2rem,1.7vw,1.45rem);line-height:1.6;text-wrap:pretty}
.nr figcaption{margin-top:auto;padding-top:1.2rem;color:var(--muted)}.nr figcaption b{color:var(--ink);margin-inline-end:.6rem}
.nr{padding-bottom:0}
@media (max-width:980px){
  .nh .tp-hgrid,.nb-grid,.np-grid{grid-template-columns:1fr}
  .nh-film{order:-1;width:min(76vw,380px);margin-top:14px;margin-bottom:56px}
  .nb-copy{display:contents}.nb-copy h2{order:0}.nb .lead{order:1;margin-top:-1rem}.nb-stage{order:2}.nb-ths{order:3;width:100%;margin:0 auto}.nb-note{order:4;margin:0 auto}
  .nm-grid{grid-template-columns:1fr;gap:2.4rem}.nm-film{order:-1}.nm-film .ff{width:min(66vw,260px);margin-inline:auto}
  .np-fig{width:min(72vw,320px)}
}
@media (max-width:620px){
  .nb-stage{width:min(100%,360px)}.nb-th span{font-size:.88rem}
  .np-list li{grid-template-columns:34px 1fr;row-gap:.15rem}.np-list span{grid-column:2}
  .nr-grid{grid-template-columns:1fr}
  .nf dd{font-size:1.2rem;white-space:normal}
}
'''
ld=[{"@context":"https://schema.org","@type":"MedicalProcedure","name":"ניתוח אף","alternateName":["רינופלסטיקה","Rhinoplasty"],"procedureType":"https://schema.org/SurgicalProcedure","bodyLocation":"אף","description":D},
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":x}} for q,x in faq]}]
o=ab(head)+css+'</style>\n<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>\n'+shell+main+foot+j+tail
os.makedirs('peach-original/nose-surgery',exist_ok=True); open('peach-original/nose-surgery/index.html','w',encoding='utf-8',newline='\n').write(o)
t=re.sub(r'<[^>]+>',' ',main); print('words',len(t.split()),'phrase',t.count('ניתוח אף'),'emdash','—' in main)
miss=[u for u in set(re.findall(r'(?:src|poster|data-src)="(\.\./[^"]+)"',o)) if not os.path.exists(os.path.join('peach-original/nose-surgery',u))]; print('missing',miss)
