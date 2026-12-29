# run from the repo root: python -X utf8 tools/accessibility.py   (rerun after any change to the home header/menu/footer/CSS)
# same template as the privacy page; importing it also rebuilds that page
import re,os
from links import rel,meta
import privacy as P
def ab(x): return rel(x,'accessibility',())
H,TEL,ML=P.H,P.TEL,P.ML
T='הצהרת נגישות | ד״ר ביאדר בלאל, כירורג פלסטי'; D='התאמות הנגישות באתר ובמרפאה של ד״ר ביאדר בלאל בתל אביב, ודרכי פנייה לרכז/ת הנגישות.'
assert len(T)<=60 and len(D)<=120,(len(T),len(D))
S=[
('menu','תפריט הנגישות','<p>הכפתור העגול בפינה השמאלית התחתונה פותח תפריט התאמות, בכל עמודי האתר:</p><ul><li>הגדלה והקטנה של הטקסט.</li><li>ניגודיות גבוהה.</li><li>תצוגה בגווני אפור.</li><li>הדגשת קישורים.</li><li>גופן קריא.</li><li>עצירת אנימציות וסרטוני רקע.</li></ul><p>הבחירות נשמרות בדפדפן שלכם גם לביקור הבא, ואפשר לבטל את כולן בלחיצה על "איפוס הגדרות".</p>'),
('site','התאמות נוספות באתר','<ul><li>שפת האתר מוגדרת כעברית, כדי שקוראי מסך יקריאו אותו נכון.</li><li>קישור "דלג לתוכן", שמופיע בלחיצה ראשונה על מקש Tab, מדלג על התפריט.</li><li>לתמונות יש תיאור חלופי, ותמונות קישוט מסומנות כך שקוראי מסך ידלגו עליהן.</li><li>לכל עמוד יש כותרת ראשית אחת, וכותרות משנה לפי סדר.</li><li>לסרטונים שיש בהם דיבור יש כתוביות בעברית.</li><li>לשדות בטופס יצירת הקשר יש תוויות.</li><li>במעבר בין קישורים וכפתורים במקש Tab מוצג סימון של המיקום, ומקש Esc סוגר את תפריט הנגישות.</li><li>אם הגדרתם במכשיר הפחתת תנועה, האנימציות באתר מצטמצמות בהתאם.</li></ul>'),
('standard','התקן שלפיו אנחנו עובדים','<p>אנחנו פועלים להנגיש את האתר לפי תקנות שוויון זכויות לאנשים עם מוגבלות (התאמות נגישות לשירות), תשע״ג-2013, ולפי התקן הישראלי ת״י 5568 ברמה AA, המבוסס על הנחיות WCAG הבינלאומיות.</p>'),
('limits','מה עדיין לא נגיש במלואו','<ul><li>מפת Google בתחתית העמוד מופעלת על ידי גורם חיצוני, ואין לנו שליטה על הנגישות שלה. הכתובת מופיעה גם כטקסט.</li></ul><p>ייתכן שתמצאו חלקים נוספים שדורשים שיפור. נשמח לשמוע עליהם ולטפל בהם, ובינתיים למסור לכם את המידע בטלפון או במייל.</p>'),
('clinic','נגישות המרפאה','<p>המרפאה נמצאת ברחוב הברזל 11, רמת החייל, תל אביב. הפגישות בתיאום מראש.</p><ul><li><b>חניה:</b> חניות נכים בחניונים הציבוריים באזור רמת החייל.</li><li><b>כניסה:</b> כניסה נגישה לבניין ומעלית. המרפאה כולה במפלס אחד.</li><li><b>שירותים:</b> שירותים נגישים בקומת המרפאה, משותפים למשרדים בקומה.</li><li><b>שמיעה:</b> אפשר לפנות אלינו ולתאם פגישה בכתב, במייל או בוואטסאפ.</li></ul><p>אם נדרשת לכם התאמה מסוימת, ספרו לנו בעת התיאום ונתכונן מראש.</p>'),
('contact','פנייה בנושא נגישות','<p>רכז/ת הנגישות במרפאה: גאליה בן יוסף.</p><ul><li>טלפון: '+TEL+'</li><li>מייל: '+ML+'</li></ul><p>כדי שנוכל לטפל בפנייה מהר, כדאי לציין באיזה עמוד נתקלתם בבעיה, מה ניסיתם לעשות, באיזה דפדפן ומכשיר, ואם השתמשתם בטכנולוגיה מסייעת כמו קורא מסך.</p>'),
]
toc=''.join(f'<li><a href="#p-{i}">{t}</a></li>' for i,t,_ in S)
secs=''.join(f'\n        <section id="p-{i}" aria-labelledby="ph-{i}"><h2 id="ph-{i}">{t}</h2>{b}</section>' for i,t,b in S)
main=f'''<main id="top">
    <section class="pv"><div class="wrap">
      <header class="pv-top">
        <nav class="tp-crumb" aria-label="מיקום באתר"><a href="../">דף הבית</a><span aria-hidden="true">/</span><span aria-current="page">הצהרת נגישות</span></nav>
        <h1>הצהרת נגישות</h1>
        <p class="lead">חשוב לנו שכל אחד ואחת יוכלו לקבל מידע, לפנות אלינו ולהגיע למרפאה בנוחות ובכבוד. כאן מפורטות ההתאמות באתר ובמרפאה, ולמי פונים כשמשהו לא עובד.</p>
        <p class="pv-date">עדכון אחרון: 29 בדצמבר 2026</p>
      </header>
      <div class="pv-grid">
        <nav class="pv-toc" aria-labelledby="pvToc"><h2 id="pvToc">בעמוד הזה</h2><ul>{toc}</ul></nav>
        <div class="pv-body">{secs}
        </div>
      </div>
    </div></section>
  </main>
'''
k=P.k; head=re.sub(r'<link rel="preload" as="video"[^>]*>\n','',H[:k])
o=ab(meta(head,T,D,'accessibility'))+P.css+'</style>\n'+ab(H[k+8:H.index('<main id="top">')])+main+ab(P.cut(H,'  <footer>','<script>\n(function(){\n  "use strict"'))+P.j+ab(H[H.index('<button class="a11y-btn"'):])
os.makedirs('peach-original/accessibility',exist_ok=True); open('peach-original/accessibility/index.html','w',encoding='utf-8',newline='\n').write(o)
ids=set(re.findall(r'\bid="([^"]+)"',o)); print('dead anchors',[a for a in set(re.findall(r'href="#([\w-]+)"',o)) if a not in ids],'emdash','—' in main)
print('missing',[u for u in set(re.findall(r'(?:src|poster|data-src)="(\.\./[^"]+)"',o)) if not os.path.exists('peach-original/accessibility/'+u)])
