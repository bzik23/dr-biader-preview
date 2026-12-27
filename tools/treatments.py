# run from the repo root: python -X utf8 tools/treatments.py   (rerun after any change to the home header/menu/CSS)
# builds: eyelid-surgery, ear-pinning, breast-reduction, breast-augmentation, tummy-tuck, liposuction
import re,json,os
from links import rel
H=open('peach-original/index.html',encoding='utf-8').read().replace('\r\n','\n')
def cut(s,a,b): i=s.index(a); return s[i:s.index(b,i)]
def rep(s,a,b): assert a in s,a; return s.replace(a,b)
LIFT=open('tools/breast_lift.py',encoding='utf-8').read(); NOSE=open('tools/nose_surgery.py',encoding='utf-8').read()
CSS=re.search(r"\ncss='''(.*?)'''",LIFT,re.S).group(1)+re.search(r"\ncss=base_css\+'''(.*?)'''",NOSE,re.S).group(1)+'''
/* ===== treatment pages with the doctor's film ===== */
.nh-film,.nm-film .ff{aspect-ratio:3/4}.nh-film{width:min(100%,430px)}
.nh-film.tall,.nm-film .ff.tall{aspect-ratio:2/3}.nh-film.tall{width:min(100%,410px)}
.ff video::cue{font:600 1rem/1.4 var(--font-body);color:#fff;background:rgba(43,28,20,.72)}
.tc{margin-top:1.5rem;max-width:30rem}.tc p{font-size:.95rem;color:var(--muted);margin-bottom:.35rem}
.tc button{display:grid;grid-template-columns:auto 1fr auto;gap:.8rem;align-items:center;width:100%;min-height:48px;padding:.35rem 0;border:0;border-top:1px solid var(--line);background:none;color:var(--ink);font:600 1.05rem/1.4 var(--font-body);text-align:start;cursor:pointer;transition:color .25s}
.tc button:last-child{border-bottom:1px solid var(--line)}
.tc svg{width:30px;height:30px;padding:8px 7px 8px 9px;border:1px solid #C29A4A;border-radius:50%;fill:#94691F;background:#fff;transition:background .25s,fill .25s}
.tc time{font-weight:400;font-size:.95rem;color:var(--muted);font-variant-numeric:tabular-nums}
.tc button:hover,.tc button.now{color:var(--mauve-deep)}.tc button:hover svg,.tc button.now svg{background:var(--mauve-deep);fill:#fff}
.tc button:focus-visible{outline:3px solid var(--mauve-deep);outline-offset:3px}
.tp-hero .tp-copy h1{font-size:clamp(2.7rem,5.6vw,4.7rem);line-height:1.04;text-wrap:balance}
.tp-facts dd{font-size:1.35rem}.np{scroll-margin-top:70px}
.tz{background:var(--surface);scroll-margin-top:70px}.tz .tp-bat{margin-top:1rem}
.tz .tp-pair figcaption small{display:block;margin-top:.2rem;font:400 1rem/1.5 var(--font-body);color:var(--muted)}
.tp-cuts.two{grid-template-columns:1.4fr 1fr 1fr}@media (max-width:980px){.tp-cuts.two{grid-template-columns:1fr 1fr}}@media (max-width:620px){.tp-cuts.two{grid-template-columns:1fr}}
.tz-one{width:min(100%,380px);margin-inline:auto}
.tz-ul{list-style:none;margin:1.3rem 0 0;padding:0}.tz-ul li{padding:.8rem 0;border-top:1px solid var(--line);font-size:1.06rem;line-height:1.55;color:var(--muted)}.tz-ul b{color:var(--ink)}
.tm article .tm-i{display:block;width:170px;margin-bottom:1rem}
.tx{padding:clamp(28px,4vw,48px) 0 0}.tx .wrap{display:flex;flex-wrap:wrap;gap:.4rem 1.8rem;align-items:center}.tx b{font-family:var(--font-display);font-size:1.25rem}
.tx a{display:inline-flex;align-items:center;min-height:44px;font-weight:600;color:var(--mauve-deep);text-decoration:underline;text-decoration-color:#C29A4A;text-underline-offset:6px}
.tp-o3 a,.tp-faq details a,.tz a:not(.tp-link){color:var(--mauve-deep);text-decoration:underline;text-underline-offset:4px}
@media (max-width:980px){.nh-film,.nh-film.tall{width:min(72vw,340px)}.tc{max-width:none}.tm article .tm-i{width:130px}}
@media (max-width:620px){.tp-facts dd{white-space:normal;font-size:1.2rem}.tz .tp-pair{gap:1.4rem 1.9rem}}
'''
CTL=re.search(r"\nCTL='(.*?)'\n",NOSE).group(1)
JS0=H[H.index('<script>\n(function(){\n  "use strict"'):]
JS0=JS0[:JS0.index('  /* COVERFLOW */')]+cut(JS0,'  /* BEFORE / AFTER','  /* HERO: keep blurred')+'''
  /* jump to a topic in the hero film, with sound */
  (function(){
    var f=document.querySelector(".nh-film"),bs=[].slice.call(document.querySelectorAll(".tc button"));if(!f||!bs.length)return;
    var v=f.querySelector("video");
    bs.forEach(function(b){b.addEventListener("click",function(){
      if(v.muted)f.querySelector(".ff-s").click();else if(v.paused)f.querySelector(".ff-p").click();
      v.currentTime=+b.dataset.t;
      var r=f.getBoundingClientRect();if(r.top<70||r.bottom>innerHeight)f.scrollIntoView({block:"center",behavior:matchMedia("(prefers-reduced-motion:reduce)").matches?"auto":"smooth"});
    });});
    v.addEventListener("timeupdate",function(){var c=null;bs.forEach(function(b){if(v.currentTime>=+b.dataset.t-.2)c=b;});bs.forEach(function(b){b.classList.toggle("now",b===c);});});
  })();
})();
</script>
'''
HEAD=re.sub(r'<link rel="preload" as="video"[^>]*>\n','',H[:H.index('</style>',H.index('LAYOUT CONCEPT'))])
HEAD=re.sub(r'<meta name="description"[^>]*>\n?','',HEAD)
SHELL=H[H.index('</style>',H.index('LAYOUT CONCEPT'))+8:H.index('<main id="top">')]
CONTACT=cut(H,'<section class="section" id="contact"','</section>')+'</section>'
FOOT=cut(H,'  <footer>','<script>\n(function(){\n  "use strict"'); TAIL=H[H.index('<button class="a11y-btn"'):]

# ---------- small parts ----------
ic=lambda p:f'<svg viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'
CLOCK=ic('<circle cx="12" cy="12" r="8.5"/><path d="M12 7v5l3.2 2"/>')
MOON=ic('<path d="M19.5 14.2A8 8 0 1 1 9.8 4.5a6.4 6.4 0 0 0 9.7 9.7z"/>')
CUP=ic('<path d="M5 10h11v4.5a4.5 4.5 0 0 1-4.5 4.5h-2A4.5 4.5 0 0 1 5 14.5z"/><path d="M16 11.2h1.3a2.3 2.3 0 0 1 0 4.6H16M8.5 4.5c-.8 1 .8 1.7 0 2.8M12.5 4.5c-.8 1 .8 1.7 0 2.8"/>')
GYM=ic('<path d="M8.5 12h7M6.5 7.5v9M17.5 7.5v9M4 9.5v5M20 9.5v5"/><path d="M8.5 7.5v9M15.5 7.5v9"/>')
LEAF=ic('<path d="M5 19c7 0 13-5 14-14-9 1-14 7-14 14zM5 19l7.5-7.5"/>')
CAL=ic('<rect x="4" y="5.500" width="16" height="14" rx="2"/><path d="M4 10h16M8.500 3.500v4M15.500 3.500v4"/>')
BAND=ic('<path d="M7 4.500c1.500 2.500 1.500 5 0 7.500s-1.500 5 0 7.500M17 4.500c-1.500 2.500-1.500 5 0 7.500s1.500 5 0 7.500M7.800 9.500h8.400M7.800 14.500h8.400"/>')
SKIN='#F9DDCD'; LN='#B25E3C'; GD='#94691F'
st=f'fill="none" stroke="{LN}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"'
thin=f'fill="none" stroke="{LN}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" opacity=".75"'
dash=f'fill="none" stroke="{GD}" stroke-width="2" stroke-dasharray="6 5" stroke-linecap="round"'
def nums(p): return ''.join(f'<g><circle cx="{x}" cy="{y}" r="12" fill="#fff" stroke="#C29A4A"/><text x="{x}" y="{y+4.8}" text-anchor="middle" font-size="13.500" font-weight="700" fill="{GD}">{i}</text></g>' for i,(x,y) in enumerate(p,1))
def svg(b,lab,vb='0 0 300 400'): return f'<svg viewBox="{vb}" preserveAspectRatio="xMidYMid slice" role="img" aria-label="{lab}">{b}</svg>'
def film(src,label,hero=False,tall=False,w=720,h=960,vtt=None):
    tr=f'<track kind="captions" srclang="he" label="עברית" src="../../media/{src}.vtt" default>' if vtt else ''
    a='autoplay muted loop playsinline preload="auto"' if hero else 'playsinline preload="none"'
    return f'<div class="ff{" nh-film" if hero else ""}{" tall" if tall else ""}"{" data-auto" if hero else ""}><video {a} poster="../../media/{src}.webp" width="{w}" height="{h}" aria-label="{label}"><source src="../../media/{src}.mp4" type="video/mp4">{tr}</video>{CTL}</div>'
mmss=lambda t:f'{int(t)//60}:{int(t)%60:02d}'
def head(h,lead='',c=True): return f'<div class="sec-head{" center" if c else ""}"><h2>{h}</h2>{f"""<p class="lead">{lead}</p>""" if lead else ""}</div>'
def points(fig,h,lead,items,id=''):
    return f'''<section class="section np"{f' id="{id}"' if id else ''}><div class="wrap np-grid"><div class="np-fig">{fig}</div>
      <div><h2>{h}</h2><p class="lead">{lead}</p><ol class="np-list">{''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in items)}</ol></div></div></section>'''
def three(h,lead,items,extra=''):
    return f'''<section class="section tp-opt"><div class="wrap">{head(h,lead)}<div class="tp-o3">{''.join(f'<article{f""" id="{x[2]}" """ if len(x)>2 else ""}><h3>{x[0]}</h3><p>{x[1]}</p></article>' for x in items)}</div>{extra}</div></section>'''
def cuts(h,t,figs):
    return f'''<div class="tp-cuts{" two" if len(figs)==2 else ""}"><div class="tp-cuth"><h3>{h}</h3><p>{t}</p></div>{''.join(f'<figure>{s}<figcaption><b>{a}</b>{b}</figcaption></figure>' for a,b,s in figs)}</div>'''
def fit(h,lead,h1,yes,h2,no):
    li=lambda L:''.join(f'<li>{x}</li>' for x in L)
    return f'''<section class="section tp-fit"><div class="wrap tp-two"><div><h2>{h}</h2><p class="lead">{lead}</p></div>
      <div class="tp-lists"><div><h3>{h1}</h3><ul class="yes">{li(yes)}</ul></div><div><h3>{h2}</h3><ul class="no">{li(no)}</ul></div></div></div></section>'''
def pair(h,ps,a,b,la,lb,note,id='',link=True):
    return f'''<section class="section tz"{f' id="{id}"' if id else ''}><div class="wrap tp-bagrid"><div><h2>{h}</h2>{''.join(f'<p class="{"lead" if i==0 else "tp-bat"}">{p}</p>' for i,p in enumerate(ps))}</div>
      <div class="tp-pair"><figure><div class="tp-ov">{a}</div><figcaption>{la}</figcaption></figure><figure><div class="tp-ov">{b}</div><figcaption>{lb}</figcaption></figure><p>{note}</p></div></div></section>'''
IMG={'consult':('nose-step-consult.webp','50% 50%','ד״ר ביאדר מקשיב למטופל בפגישת ייעוץ'),'office':('clinic-office.jpg','62% 52%','ד״ר ביאדר בחדר הייעוץ שלו'),
'mark':('step-mark.webp','50% 50%','ד״ר ביאדר מסמן את קווי הניתוח'),'photo':('step-photo.webp','50% 50%','ד״ר ביאדר מצלם ומודד לפני ניתוח'),
'scrub':('step-scrub.webp','50% 50%','ד״ר ביאדר מתכונן לניתוח'),'or':('step-or.webp','50% 50%','ד״ר ביאדר בחדר הניתוח'),'surgeon':('or-surgeon.jpg','60% 18%','ד״ר ביאדר בחדר הניתוח'),
'care':('step-care.webp','50% 50%','ד״ר ביאדר מחייך אחרי ניתוח'),'doctor':('flow-doctor.webp','50% 8%','ד״ר ביאדר במרפאה')}
def way(name,steps,rec):
    s=''.join(f'<li><div class="wl-pic"><img src="../../img/{IMG[k][0]}" style="object-position:{IMG[k][1]}" alt="{IMG[k][2]}" loading="lazy" decoding="async"></div><div><h3>{h}</h3><p>{t}</p></div></li>' for k,h,t in steps)
    return f'''<section class="section tp-way"><div class="wrap">{head('איך זה עובד, צעד אחר צעד')}<ol class="tp-steps">{s}</ol>
      <div class="tp-rec"><h3>{name}</h3><dl>{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in rec)}</dl></div></div></section>'''
def doc(img,w,h,pos,alt,q,t):
    return f'''<section class="tp-doc"><div class="wrap tp-dgrid"><div class="tp-dimg"><img src="../../img/{img}" width="{w}" height="{h}" style="object-position:{pos}" alt="{alt}" loading="lazy" decoding="async"></div>
      <div><blockquote>“{q}”</blockquote><p>{t}</p><a class="tp-link" href="../#about">עוד על ד״ר ביאדר</a></div></div></section>'''
def faqs(name,L):
    return f'''<section class="section tp-faq"><div class="wrap tp-two"><div><h2>שאלות נפוצות על {name}</h2><p class="lead">יש לכם שאלה אחרת? <a href="#wa" data-wa>אפשר לכתוב לנו בוואטסאפ</a>.</p></div>
      <div>{''.join(f'<details{" open" if n==0 else ""}><summary>{q}</summary><p>{x}</p></details>' for n,(q,x) in enumerate(L))}</div></div></section>'''
PRICE=lambda n,by:(f'כמה עולה {n}?',f'המחיר נקבע לפי {by}, משך הניתוח והמקום שבו הוא מתבצע. אחרי הבדיקה תקבלו הצעה מסודרת.')
RISK=lambda x:('מה הסיכונים בניתוח?',f'כמו בכל ניתוח, ייתכנו דימום, זיהום, תגובה להרדמה, ריפוי איטי, אסימטריה או צורך בתיקון נוסף. {x} בפגישה עוברים על הכול בפתיחות, לפני שמחליטים.')
MORE={'breast-lift':'הרמת חזה','breast-augmentation':'הגדלת חזה','breast-reduction':'הקטנת חזה וגניקומסטיה','nose-surgery':'ניתוח אף','eyelid-surgery':'עפעפיים והרמת גבות','ear-pinning':'הצמדת אוזניים','tummy-tuck':'מתיחת בטן','liposuction':'שאיבת שומן','botox':'בוטוקס וחומרי מילוי'}

# ---------- illustrations ----------
eye=svg(f'''<rect width="300" height="400" fill="{SKIN}"/>
<path d="M44 128C84 88 158 74 252 112C200 96 128 98 52 142Z" fill="#8A5A44" opacity=".85"/>
<path d="M50 206C92 164 176 152 254 200" {dash}/><path d="M46 218C90 184 180 172 260 214" {thin}/>
<path d="M52 246C92 196 192 188 250 240C204 282 104 288 52 246Z" fill="#fff"/><clipPath id="ec"><path d="M52 246C92 196 192 188 250 240C204 282 104 288 52 246Z"/></clipPath>
<g clip-path="url(#ec)"><circle cx="152" cy="238" r="33" fill="#A9794F"/><circle cx="152" cy="238" r="15" fill="#3A241A"/><circle cx="162" cy="227" r="5" fill="#fff"/></g>
<path d="M44 250C92 194 192 186 258 238" fill="none" stroke="#5B3626" stroke-width="4.500" stroke-linecap="round"/><path d="M52 246C104 288 204 282 250 240" {st}/>
<path d="M66 282C112 322 194 318 244 274" {thin}/><path d="M80 304C126 338 190 332 232 298" {dash}/>'''+nums([(150,66),(232,158),(40,196),(150,352),(276,262)]),'איור של עין וגבה עם חמש נקודות: הגבה, עודף העור, קפל העפעף, העפעף התחתון והזווית החיצונית')
ear=svg(f'''<rect width="300" height="400" fill="#FBE9DC"/>
<path d="M196 330C176 366 128 366 118 326C110 296 92 276 82 236C66 164 92 76 168 66C236 58 262 124 242 182C228 224 212 262 206 300Z" fill="{SKIN}"/><path d="M196 330C176 366 128 366 118 326C110 296 92 276 82 236C66 164 92 76 168 66C236 58 262 124 242 182" {st}/>
<path d="M112 238C98 172 118 104 170 96C210 92 222 128 212 160" {st}/>
<path d="M146 300C128 262 130 236 144 208C154 186 158 158 150 132M150 170C166 150 184 142 200 146" {dash}/>
<path d="M206 196C178 184 152 214 154 252C156 282 178 294 196 282C190 268 196 256 208 250" fill="#EBB59B" opacity=".55"/><path d="M206 196C178 184 152 214 154 252C156 282 178 294 196 282C190 268 196 256 208 250C222 242 220 222 206 218" {st}/>'''+nums([(126,150),(182,238),(58,230),(152,330)]),'איור של אוזן עם ארבע נקודות: קפל האוזן, הסחוס שבבסיס, הזווית מהראש והתנוך')
def face(o):
    e=(f'M{150-68} 176C{150-68-o} 150 {150-76-o} 204 {150-66} 236' , f'M{150+68} 176C{150+68+o} 150 {150+76+o} 204 {150+66} 236')
    i=(f'M{150-70} 190C{150-70-o*.55} 176 {150-74-o*.55} 204 {150-68} 220', f'M{150+70} 190C{150+70+o*.55} 176 {150+74+o*.55} 204 {150+68} 220')
    return f'''<rect width="300" height="400" fill="#FBE9DC"/><path d="M110 300V360C80 372 40 380 10 410H290C260 380 220 372 190 360V300Z" fill="{SKIN}"/><path d="M110 300V356C84 372 44 378 14 408M190 300V356C216 372 256 378 286 408" {st}/>
{''.join(f'<path d="{p}" fill="{SKIN}" stroke="{LN}" stroke-width="2.2" stroke-linecap="round"/>' for p in e)}{''.join(f'<path d="{p}" {thin}/>' for p in i)}
<path d="M80 150C78 84 112 60 150 60C188 60 222 84 220 150C224 220 206 306 150 318C94 306 76 220 80 150Z" fill="{SKIN}" stroke="{LN}" stroke-width="2.2"/>
<path d="M76 172C66 88 108 42 152 42C200 42 234 88 224 172C218 128 196 104 150 104C104 104 82 128 76 172Z" fill="#8A5A44"/>
<path d="M106 172q14-9 30 0M164 172q16-9 30 0M108 192q13 7 26 0M166 192q13 7 26 0M150 196C148 220 140 232 152 236M128 264q22 16 44 0" {st}/>'''
def prof(front,nip,lab,extra=''):
    return f'<svg viewBox="0 0 240 320" preserveAspectRatio="xMidYMid slice" role="img" aria-label="{lab}"><path d="{front} L250 330 L250 -10 Z" fill="{SKIN}"/>{extra}<path d="{front}" {st}/>{nip}<path d="M20 205H214" fill="none" stroke="{GD}" stroke-width="1.6" stroke-dasharray="5 5"/></svg>'
nip=lambda d:f'<path d="{d}" fill="#EBB59B" stroke="{LN}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
red_b=prof('M164 -10 C158 40 150 68 132 96 C104 138 56 172 46 220 C38 266 80 286 114 268 C134 256 143 234 146 205 C151 245 143 280 148 330',nip('M45 228 C37 233 39 244 50 244'),'איור פרופיל לפני הקטנת חזה: חזה כבד, הפטמה נמוכה מקו הקפל')
red_a=prof('M164 -10 C158 38 152 66 140 90 C124 118 96 134 88 164 C82 194 112 216 146 205 C151 245 143 280 148 330',nip('M89 156 C80 156 79 167 87 171'),'איור פרופיל אחרי הקטנת חזה: חזה קטן ומורם, הפטמה מעל קו הקפל')
bbase='<path d="M22 14C10 78 44 116 80 116s70-38 58-102" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/><circle cx="80" cy="66" r="4" fill="currentColor" opacity=".45"/>'
g=f'fill="none" stroke="#B98A34" stroke-width="2.6" stroke-dasharray="5 4" stroke-linecap="round"'
bs=lambda x:f'<svg viewBox="0 0 160 128" aria-hidden="true">{bbase}{x}</svg>'
CC=f'<circle cx="80" cy="66" r="17" {g}/>'; CL=f'<path d="M80 85V114" {g}/>'; CF=f'<path d="M40 97Q80 135 120 97" {g}/>'
def implant(under):
    imp='<path d="M112 26C84 40 60 60 60 82C60 102 88 108 112 104Z" fill="#C29A4A" opacity=".42" stroke="#94691F" stroke-width="1.6"/>'
    mus=('<path d="M118 0C112 18 78 36 54 66" ' if under else '<path d="M122 0V122" ')+f'fill="none" stroke="{LN}" stroke-width="7" stroke-linecap="round" opacity=".55"/>'
    return f'<svg viewBox="0 0 160 128" aria-hidden="true"><path d="M128 0C112 12 66 34 42 76C32 100 70 120 118 112L122 128H160V0Z" fill="{SKIN}"/><path d="M128 0C112 12 66 34 42 76C32 100 70 120 118 112L122 128" fill="none" stroke="{LN}" stroke-width="2"/>{imp}{mus}</svg>'
torso='M64 -10C70 60 88 120 84 176C80 226 54 262 48 330L50 410H250L252 330C246 262 220 226 216 176C212 120 230 60 236 -10Z'
belly=svg(f'''<rect width="300" height="400" fill="#FBE9DC"/><path d="{torso}" fill="{SKIN}" stroke="{LN}" stroke-width="2.2"/>
<path d="M138 20C132 80 128 130 138 196C144 236 146 250 146 268M162 20C168 80 172 130 162 196C156 236 154 250 154 268" {dash}/>
<path d="M150 186C143 192 143 206 150 212C157 206 157 192 150 186Z" fill="#EBB59B" stroke="{LN}" stroke-width="1.8"/>
<path d="M92 252C126 268 174 268 208 252M100 236C130 248 170 248 200 236" {thin}/><path d="M62 306C104 334 196 334 238 306" fill="none" stroke="#B98A34" stroke-width="4" stroke-linecap="round"/>
<path d="M50 352C100 366 126 372 148 410M250 352C200 366 174 372 152 410" {thin}/>'''+nums([(114,282),(186,110),(176,200),(238,328),(74,150)]),'איור של בטן עם חמש נקודות: עודף העור, שרירי הבטן, הטבור, קו הצלקת והמותניים')
body=svg(f'''<rect width="300" height="400" fill="#FBE9DC"/><path d="M118 -10V40C116 62 60 64 42 84C28 102 30 140 34 180L70 176C72 150 74 134 78 122C88 160 92 190 88 214C80 246 72 270 74 310L80 410H146L150 312L154 410H220L226 310C228 270 220 246 212 214C208 190 212 160 222 122C226 134 228 150 230 176L266 180C270 140 272 102 258 84C240 64 184 62 182 40V-10Z" fill="{SKIN}" stroke="{LN}" stroke-width="2.2" stroke-linejoin="round"/>
<path d="M118 22C130 40 170 40 182 22" {st}/><path d="M92 118C104 138 134 138 146 120M208 118C196 138 166 138 154 120" {thin}/><path d="M150 206v10M112 282C130 292 142 298 150 312C158 298 170 292 188 282" {thin}/>
<g {dash}><path d="M128 44C138 54 162 54 172 44"/><ellipse cx="150" cy="206" rx="34" ry="30"/><path d="M92 196C102 212 102 232 90 244M208 196C198 212 198 232 210 244"/><path d="M88 312C98 340 98 362 92 384M212 312C202 340 202 362 208 384"/></g>'''+nums([(150,66),(196,98),(150,190),(76,228),(226,350)]),'איור גוף ניטרלי עם אזורי שאיבת שומן: סנטר וצוואר, חזה, בטן, מותניים וירכיים')
def fat(deep):
    out='M128 0C116 18 60 34 44 74C34 104 62 124 116 128'
    f1,f2=('6','30') if deep else ('22','12')
    return f'<svg class="tm-i" viewBox="0 0 160 128" aria-hidden="true"><path d="{out}H160V0Z" fill="{SKIN}"/><path d="{out}" fill="none" stroke="#E9B94E" stroke-width="{f1}" transform="translate({4+int(f1)//2} 0)" opacity=".85"/><path d="M{134 if deep else 140} 8C{126 if deep else 134} 26 {80 if deep else 96} 42 {68 if deep else 86} 76C{60 if deep else 80} 100 86 116 120 124" fill="none" stroke="{LN}" stroke-width="5" opacity=".7"/>'+('<ellipse cx="112" cy="78" rx="27" ry="30" fill="#E9B94E" opacity=".85"/>' if deep else '')+f'<path d="M{118 if deep else 126} 60c10 4 14 12 4 18s-4 14 8 16" fill="none" stroke="#C98568" stroke-width="7" stroke-linecap="round"/><path d="{out}" fill="none" stroke="{LN}" stroke-width="2"/></svg>'

BA=f'''<figure class="nb-case tz-one"><div class="ba-stage" data-ba><img class="ba-before" src="../../img/res-chest-front-before.webp" width="780" height="1040" alt="מטופל לפני ניתוח חזה גברי, מבט חזית" loading="lazy" decoding="async" draggable="false"><img class="ba-after" src="../../img/res-chest-front-after.webp" width="780" height="1040" alt="אותו מטופל אחרי ניתוח חזה גברי אצל ד״ר ביאדר, מבט חזית" loading="lazy" decoding="async" draggable="false"><div class="ba-handle"></div><div class="ba-knob" role="slider" aria-label="השוואת לפני ואחרי, ניתוח חזה גברי" aria-valuemin="0" aria-valuemax="100" aria-valuenow="50" tabindex="0"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M8 7l-4 5 4 5M16 7l4 5-4 5"/></svg></div></div><figcaption><b>לפני</b><span>מטופל של ד״ר ביאדר</span><b>אחרי</b></figcaption></figure>'''
EXP='מומחה בכירורגיה פלסטית, עם למעלה מ-13 שנות ניסיון'

P=[]
# ---------- 1. eyelids and brows ----------
P.append(dict(slug='eyelid-surgery',h1='ניתוח עפעפיים והרמת גבות',crumb='עפעפיים וגבות',cat=('t-face','פנים וצוואר'),opt='ניתוחי פנים וצוואר',
 T='ניתוח עפעפיים והרמת גבות | ד״ר ביאדר, כירורג פלסטי',D='ניתוח עפעפיים עליונים ותחתונים והרמת גבות אצל ד״ר ביאדר בתל אביב: למי מתאים, איך מתכננים, החלמה וסרטון מחדר הניתוח.',
 en='Blepharoplasty',loc='עפעפיים וגבות',keep=('brows',),
 sub='מבט פתוח ורענן, שעדיין נראה כמוכם.',
 lead='עודף עור בעפעפיים או גבה שירדה נותנים לפנים מבט עייף, גם אחרי לילה טוב. ד״ר ביאדר מודד ומתכנן את הניתוח לפי מבנה העיניים והגבות, אצל נשים וגברים כאחד.',
 film=('dr-eyelids','ד״ר ביאדר מסמן, מודד ומנתח: הרמת גבות ועפעפיים עליונים'),ftitle='ד״ר ביאדר מלווה אתכם מהסימון ועד סוף הניתוח',
 ch=[(0,'איך מסמנים את הגבה'),(13.4,'כמה עור להסיר'),(25.8,'הרמת הגבה, מחדר הניתוח')],
 facts=[(CLOCK,'משך הניתוח','שעה עד שעתיים'),(MOON,'הרדמה','לרוב מקומית'),(CAL,'הוצאת תפרים','אחרי כשבוע'),(CUP,'נפיחות וסימנים','כשבועיים')],
 body=[points(eye,'מה בודקים לפני ניתוח עפעפיים?','העפעף והגבה עובדים יחד. לכן בוחנים את כל האזור, ולא רק את העור העודף.',[('הגבה','כשהיא נמוכה, היא דוחפת עור אל העפעף. לפעמים היא מקור הבעיה.'),('עודף העור','מודדים כמה אפשר להסיר, ועדיין לעצום עיניים בנוחות.'),('קפל העפעף','כאן עובר החתך בעפעף העליון, ולכן הצלקת נוטה להיטמע.'),('העפעף התחתון','מטפלים בשקיות, בעודף עור או בשניהם.'),('הזווית החיצונית','כיוון החתך כאן משפיע על המבט, ושומר על צורת העין.')]),
  three('עפעפיים, גבות או שניהם?','מה שנראה כמו עודף עור בעפעף הוא לפעמים גבה שירדה. הבדיקה עושה את ההבדל.',[('עפעפיים עליונים','מסירים עודף עור, ולעיתים גם מעט שומן. מתאים כשהעור מכביד על המבט, ולפעמים אף מגביל את שדה הראייה.'),('עפעפיים תחתונים','מטפלים בשקיות ובעור רפוי. לעיתים החתך עובר בצד הפנימי של העפעף, בלי צלקת חיצונית.'),('הרמת גבות','מחזירים את הגבה לגובה שמתאים לפנים, ומקבעים אותה לשכבה עמוקה יותר. אפשר לשלב עם ניתוח עפעפיים.','brows')]),
  fit('למי מתאים ניתוח עפעפיים?','לנשים ולגברים שהמבט שלהם נראה כבד או עייף יותר ממה שהם מרגישים.','כדאי לשקול ניתוח אם',['העור בעפעף העליון מקופל או מכביד','הגבות ירדו, והמצח מתאמץ להרים אותן','יש שקיות קבועות מתחת לעיניים','העור מפריע לשדה הראייה'],'קודם מבררים אם',['יש יובש משמעותי בעיניים','יש מחלת עיניים או עבר ניתוח בעין','לחץ הדם אינו מאוזן','נוטלים.ות תרופות לדילול הדם']),
  way('ההחלמה מניתוח עפעפיים',[('consult','פגישת ייעוץ','מקשיבים, בודקים את העפעפיים, את הגבות ואת בריאות העיניים.'),('mark','סימון ומדידה','מסמנים בישיבה, ומודדים כל צד בנפרד.'),('or','הניתוח','לרוב בהרדמה מקומית, וחוזרים הביתה באותו היום.'),('care','ליווי והחלמה','הוצאת תפרים, ביקורות ומענה לשאלות לאורך הדרך.')],[('בימים הראשונים','נפיחות וסימנים כחולים. קירור עדין וראש מורם עוזרים.'),('אחרי כשבוע','מוציאים את התפרים, כשהם אינם נספגים.'),('אחרי כשבועיים','רוב הנפיחות יורדת, וחוזרים בהדרגה לפעילות מאומצת, באישור הרופא.'),('בחודשים הבאים','הצלקת ממשיכה להתבהר והמבט מתייצב.')]),
  doc('surgery.jpg',1050,700,'50% 50%','ד״ר ביאדר בזמן ניתוח בחדר הניתוח','מחליטים כמה עודפי עור להוציא ובאיזו כיווניות, כדי שזה ייצא אסתטי ויפה.',f'כך ד״ר ביאדר מסביר בסרטון את שלב המדידה. קודם קובעים לאן הגבה צריכה להגיע, ורק אז כמה עור להסיר מהעפעף. ד״ר ביאדר הוא {EXP} ותת-התמחות בכירורגיה קרניופציאלית, התחום שעוסק במבנה הפנים.')],
 fn='ניתוח עפעפיים',faq=[('איך יודעים אם צריך הרמת גבות או ניתוח עפעפיים?','בודקים את גובה הגבה מול עודף העור בעפעף. אם הגבה ירדה, הסרת עור בלבד עלולה לא להספיק. לעיתים משלבים את שני הניתוחים, כמו בסרטון שבעמוד.'),('רואים את הצלקת?','בעפעף העליון החתך עובר בקפל הטבעי, ולכן הוא נוטה להיטמע עם הזמן. בהרמת גבות מיקום החתך תלוי בשיטה, ומסבירים אותו מראש.'),('האם הניתוח כואב?','רוב המטופלים.ות מתארים.ות מתיחות, רגישות ויובש, יותר מאשר כאב. בימים הראשונים נעזרים בטיפות ובמשככי כאבים, לפי ההנחיות.'),('מתי אפשר להרכיב עדשות מגע ולהתאפר?','ממתינים עד שהחתכים מחלימים ומקבלים אישור בביקורת. עד אז משקפיים הם הפתרון הנוח.'),('כמה זמן התוצאה נשמרת?','לרוב לאורך שנים. הפנים ממשיכות להשתנות עם הגיל, ולכן גם העור והגבות יכולים להשתנות בהמשך.'),('קופת החולים משתתפת בעלות?','לפעמים, כשעודף העור מגביל את שדה הראייה. הזכאות תלויה בבדיקות ובאישור הקופה, וכדאי לברר מולה מראש.'),RISK('בניתוח עפעפיים ייתכנו גם יובש בעיניים וקושי זמני בעצימתן, ובמקרים נדירים מאוד פגיעה בראייה.'),PRICE('ניתוח עפעפיים','האזורים המטופלים, השילוב עם הרמת גבות')],
 more=['forehead-lift','facelift','botox']))

# ---------- 2. ears ----------
P.append(dict(slug='ear-pinning',h1='הצמדת אוזניים',crumb='הצמדת אוזניים',cat=('t-face','פנים וצוואר'),opt='הצמדת אוזניים',
 T='ניתוח הצמדת אוזניים לילדים ולמבוגרים | ד״ר ביאדר',D='ניתוח הצמדת אוזניים אצל ד״ר ביאדר בתל אביב: למה האוזן בולטת, מאיזה גיל מנתחים, החלמה וסרטון הסבר של הרופא.',
 en='Otoplasty',loc='אוזניים',keep=('kids',),
 sub='אוזניים שמשתלבות בפנים, במראה טבעי.',
 lead='אוזניים בולטות מעסיקות ילדים, בני נוער ומבוגרים. בניתוח עיצוב אוזניים מקרבים אותן לראש ומעדנים את הקפלים שלהן, כך שהמבט חוזר אל הפנים.',
 film=('dr-ears','ד״ר ביאדר מסביר למה אוזניים בולטות ואיך מצמידים אותן'),vtt=1,ftitle='ד״ר ביאדר מסביר על הצמדת אוזניים',
 ch=[(9.6,'למה אוזן בולטת'),(35.3,'איך בוחרים שיטה'),(40.4,'צמודה, אבל לא מדי')],
 facts=[(CLOCK,'משך הניתוח','שעה עד שעתיים'),(MOON,'הרדמה','מקומית או כללית'),(CUP,'חזרה לשגרה קלה','שבוע עד שבועיים'),(BAND,'סרט ראש בלילה','כמה שבועות')],
 body=[points(ear,'למה האוזן בולטת?','לכל אוזן סיבה משלה, ולפעמים יותר מאחת. מזהים את הסיבה, ומתאימים לה את השיטה.',[('הקפל','האוזן לא מקופלת מספיק בחלק החיצוני. יוצרים את הקפל החסר.'),('הסחוס שבבסיס','הוא גדול, ומרחיק את האוזן מהראש. מקטינים או מקרבים אותו.'),('הזווית מהראש','האוזן נפתחת בזווית רחבה. מקבעים אותה קרוב יותר.'),('התנוך','לפעמים גם הוא בולט, ומתאימים אותו לשאר האוזן.')]),
  pair('צמודות, אבל לא צמודות מדי',['המטרה היא אוזן שלא מושכת תשומת לב. כשמצמידים יותר מדי, התוצאה נראית מלאכותית.','החתך עובר בדרך כלל מאחורי האוזן, במקום שקשה לראות. בודקים גם את הסימטריה בין שני הצדדים, אף שאצל כולם האוזניים מעט שונות זו מזו.'],svg(face(44),'איור פנים עם אוזניים בולטות'),svg(face(17),'איור פנים אחרי הצמדת אוזניים, במראה טבעי'),'לפני','אחרי','איור להמחשה בלבד.'),
  three('הצמדת אוזניים, בכל גיל','ילדים, בני נוער ומבוגרים. העיקרון דומה, הדגשים שונים.',[('ילדים','אפשר לשקול ניתוח בערך מגיל 5 עד 7, כשהסחוס יציב דיו. חשוב לא פחות שהילד או הילדה מבינים ורוצים בכך.','kids'),('בני נוער','זה הגיל שבו המראה מעסיק במיוחד. מדברים עם שני הצדדים, ונדרשת הסכמת הורים עד גיל 18.'),('מבוגרים','אף פעם לא מאוחר. לרוב אפשר לנתח בהרדמה מקומית ולחזור הביתה באותו היום.')]),
  fit('למי מתאים הניתוח?','למי שהאוזניים מעסיקות אותם לאורך זמן, בגיל שבו האוזן כבר יציבה.','כדאי לשקול ניתוח אם',['האוזניים בולטות, באחד הצדדים או בשניהם','נמנעים.ות מתספורת או מאיסוף השיער','הילד או הילדה מבקשים זאת בעצמם','ניתוח קודם לא הביא לתוצאה הרצויה'],'עדיף להמתין אם',['האוזן עדיין רכה מדי בגלל הגיל','הבקשה היא של הסביבה, ולא של הילד','יש דלקת פעילה באוזן או בעור','קשה כרגע להימנע מספורט מגע']),
  f'''<section class="section nm tm"><div class="wrap">{head('לכל אוזן, השיטה שלה','מיד אחרי ניתוח הצמדת אוזניים, ד״ר ביאדר מסביר למה ההתאמה חשובה.')}<div class="nm-grid">
        <article><h3>תפרים וקיפול</h3><p>כשחסר קפל, מעצבים אותו בעזרת תפרים פנימיים ששומרים על הצורה החדשה.</p></article>
        <figure class="nm-film">{film('dr-ears-or','ד״ר ביאדר מספר על ניתוח הצמדת אוזניים, מיד אחרי הניתוח')}<figcaption><b>רגע אחרי ניתוח</b><small>10 שניות · ד״ר ביאדר מחדר הניתוח</small></figcaption></figure>
        <article><h3>עיצוב הסחוס</h3><p>כשהסחוס שבבסיס גדול, מקטינים או מקרבים אותו. לעיתים משלבים בין השיטות.</p></article></div></div></section>''',
  way('ההחלמה מהצמדת אוזניים',[('office','פגישת ייעוץ','בודקים את האוזניים, מקשיבים, ועונים גם על השאלות של הילדים.'),('photo','מדידה ותכנון','מודדים כל אוזן בנפרד, ובוחרים שיטה.'),('scrub','הניתוח','החתך עובר לרוב מאחורי האוזן. בסיום מניחים חבישה.'),('care','ליווי והחלמה','הסרת החבישה, ביקורות והנחיות ברורות לבית.')],[('בימים הראשונים','חבישה רכה ששומרת על האוזניים. ייתכנו לחץ ורגישות.'),('אחרי כשבוע','מסירים את החבישה בביקורת, וחוזרים בהדרגה לשגרה.'),('בשבועות הבאים','סרט ראש רך בלילה, כדי לשמור על הצורה.'),('אחרי 6 עד 8 שבועות','חזרה לשחייה ולספורט מגע, באישור הרופא.')]),
  doc('or-surgeon.jpg',1400,2100,'50% 22%','ד״ר ביאדר בזמן ניתוח','אנחנו רוצים לקבל מראה של אוזן שהיא צמודה יותר, אבל לא צמודה מדי.',f'ד״ר ביאדר הוא {EXP} ותת-התמחות בכירורגיה קרניופציאלית, התחום שעוסק במבנה הפנים ובמומים מולדים. את השיטה הוא בוחר לפי מבנה האוזן, אצל ילדים ומבוגרים כאחד.')],
 fn='הצמדת אוזניים',faq=[('מאיזה גיל אפשר לעבור הצמדת אוזניים?','בדרך כלל בין גיל 5 ל-7 ומעלה, כשהאוזן קרובה לגודלה הסופי והסחוס מספיק יציב. מחליטים לפי הבדיקה והבשלות של הילד. אין גיל מקסימלי.'),('הניתוח משפיע על השמיעה?','לא אמור להשפיע. מעצבים את החלק החיצוני של האוזן, ולא את האיברים שאחראים לשמיעה.'),('הצלקת נראית?','לרוב היא מוסתרת מאחורי האוזן ומתבהרת עם הזמן. אצל חלק מהאנשים יש נטייה לצלקת בולטת, ולכן חשוב לספר על כך מראש.'),('אפשר לנתח רק אוזן אחת?','כן. עם זאת, לפעמים עבודה עדינה בשני הצדדים נותנת סימטריה טובה יותר.'),('האוזן יכולה לחזור לבלוט?','ייתכן שינוי מסוים עם הזמן, ולעיתים נדרש תיקון. ההקפדה על סרט הראש ועל ההנחיות בשבועות הראשונים עוזרת לשמור על התוצאה.'),('מתי חוזרים לגן, לבית הספר או לעבודה?','לרוב אחרי שבוע עד שבועיים. מספורט מגע ומשחייה נמנעים למשך זמן ארוך יותר.'),RISK('ייתכנו גם שינוי זמני בתחושה באוזן או צלקת בולטת.'),PRICE('ניתוח הצמדת אוזניים','השיטה, סוג ההרדמה')],
 more=['eyelid-surgery','nose-surgery']))

# ---------- 3. breast reduction ----------
P.append(dict(slug='breast-reduction',h1='הקטנת חזה',crumb='הקטנת חזה',cat=('t-breast','ניתוחי חזה'),opt='ניתוחי חזה',
 T='ניתוח הקטנת חזה וגניקומסטיה | ד״ר ביאדר בלאל',D='ניתוח הקטנת חזה לנשים וניתוח גניקומסטיה לגברים אצל ד״ר ביאדר בתל אביב: הקלה, צלקות, החלמה וסרטון הסבר.',
 en='Reduction mammaplasty',loc='חזה',keep=('men',),
 sub='חזה קל יותר, מורם, ובפרופורציה לגוף.',
 lead='חזה כבד יכול להכאיב, להגביל ולהעסיק את המחשבה כל היום. הניתוח מסיר רקמה עודפת ומעצב מחדש את החזה. גם לגברים עם גניקומסטיה יש פתרון, והוא מופיע בהמשך העמוד.',
 film=('dr-reduction','ד״ר ביאדר מסביר על ניתוח הקטנת חזה'),vtt=1,ftitle='ד״ר ביאדר מסביר על הקטנת חזה',
 ch=[(0,'מתי חזה גדול הופך לבעיה'),(16.2,'מה עושים בניתוח'),(38.2,'מה משתנה אחריו')],
 facts=[(CLOCK,'משך הניתוח','2 עד 3 שעות'),(MOON,'הרדמה','כללית'),(CUP,'חזרה לעבודה','2 עד 3 שבועות'),(GYM,'פעילות גופנית','אחרי כ-6 שבועות')],
 body=[pair('הקטנה והרמה, באותו ניתוח',['בניתוח מוציאים רקמה עודפת, מקטינים את הנפח ועוטפים מחדש את מה שנשאר. לכן הקטנת חזה כוללת גם הרמה.','הגודל החדש נקבע יחד, לפי מבנה הגוף ומה שנוח לכם. המטרה היא חזה שמתאים לפרופורציות, ולא מספר על תווית.'],red_b,red_a,'לפני','אחרי','<i aria-hidden="true"></i>קו הקפל התחתון. איור להמחשה בלבד.'),
  three('מה חזה כבד עושה לגוף?','לא רק עניין של מראה. על התופעות האלה ד״ר ביאדר מדבר בסרטון.',[('כאב ועומס','כאבי גב, צוואר וכתפיים, וסימנים עמוקים של כתפיות החזייה.'),('עור רגיש','פריחות וגירוי בקפל שמתחת לחזה, בעיקר בחום ובלחות.'),('פחות תנועה','קשה יותר לעשות ספורט בנוחות, ולפעמים גם לרדת במשקל.')],cuts('איפה עוברים החתכים?','מיקום החתכים תלוי בגודל החזה, בצניחה ובכמות העור. בפגישה תראו בדיוק מה מתאים לכם.',[('סביב העטרה וקו אנכי','להקטנה קטנה עד בינונית.',bs(CC+CL)),('בתוספת קו בקפל התחתון','להקטנה גדולה או לעודף עור.',bs(CC+CL+CF))])),
  fit('למי מתאים ניתוח הקטנת חזה?','למי שהחזה מכביד עליהם, בגוף או בהרגשה, לאורך זמן.','כדאי לשקול ניתוח אם',['יש כאבי גב, צוואר או כתפיים שקשורים למשקל החזה','פריחות חוזרות מתחת לחזה','קשה לעשות ספורט או למצוא בגדים מתאימים','יש פער בולט בין שני הצדדים'],'עדיף להמתין אם',['החזה עדיין מתפתח','מתוכננים היריון או הנקה בקרוב','תהליך ירידה גדולה במשקל עדיין נמשך','קשה כרגע להפסיק לעשן לקראת הניתוח']),
  f'''<section class="section tz" id="men"><div class="wrap tp-bagrid"><div><h2>גניקומסטיה: הקטנת חזה לגברים</h2><p class="lead">גניקומסטיה היא התפתחות של רקמת שד אצל גברים. היא נפוצה, ולא תמיד נעלמת עם דיאטה או אימונים.</p>
        <ul class="tz-ul"><li><b>קודם מבררים.</b> לפעמים הסיבה היא תרופה או שינוי הורמונלי, ואז מטפלים בה תחילה.</li><li><b>בניתוח</b> מסירים את הרקמה, ולעיתים משלבים <a href="../liposuction/">שאיבת שומן</a>, כדי לקבל חזה שטוח וטבעי.</li><li><b>אחריו</b> לובשים חולצת לחץ, וחוזרים לספורט בהדרגה.</li></ul><p class="tp-bat">אפשר לגרור את הכפתור ולראות את ההבדל. התוצאה משתנה מאדם לאדם.</p></div>{BA}</div></section>''',
  way('ההחלמה מהקטנת חזה',[('consult','פגישת ייעוץ','מקשיבים למה שמפריע, בודקים, ומפנים לבדיקות הדמיה לפי הצורך.'),('photo','תכנון אישי','קובעים יחד גודל, צורה ומיקום חתכים.'),('surgeon','הניתוח','בהרדמה כללית, בדרך כלל עם לילה של השגחה.'),('doctor','ליווי והחלמה','ביקורות מסודרות והנחיות ברורות עד ההחלמה.')],[('בימים הראשונים','מנוחה, הליכה קלה וחזייה תומכת. ההקלה בכתפיים מורגשת אצל רבים כבר בהתחלה.'),('אחרי 2 עד 3 שבועות','חזרה לעבודה משרדית, לפי ההרגשה.'),('אחרי כ-6 שבועות','חזרה הדרגתית לספורט ולהרמת משקלים, באישור הרופא.'),('עד שנה','הצורה מתייצבת והצלקות ממשיכות להתבהר.')]),
  doc('lift-or.webp',1400,933,'50% 50%','ד״ר ביאדר בלאל בזמן ניתוח','ניתוח של הקטנת חזה כולל בתוכו גם הרמת חזה.',f'ד״ר ביאדר הוא {EXP}. בפגישה הוא מסביר בפשטות מה אפשר להשיג, איפה יעברו הצלקות, ומה ישתנה ביום-יום: תנועה חופשית יותר, תחושה קלה יותר ודימוי עצמי טוב יותר.')],
 fn='הקטנת חזה',faq=[('אפשר להיניק אחרי הקטנת חזה?','לפעמים, אבל אי אפשר להבטיח. הניתוח עלול לפגוע ביכולת להניק. אם חשוב לכם להניק בעתיד, ספרו על כך בפגישה.'),('אילו צלקות נשארות?','בכל הקטנה נשארות צלקות סביב העטרה ובחלק התחתון של החזה. הן בולטות יותר בחודשים הראשונים, ובדרך כלל מתבהרות בהמשך.'),('התחושה בפטמה משתנה?','ייתכן שינוי זמני בתחושה, ולעיתים קבוע. הסיכוי תלוי בכמות הרקמה שמסירים ובמבנה החזה.'),('החזה יכול לגדול שוב?','כן, במידה מסוימת. עלייה במשקל, היריון ושינויים הורמונליים משפיעים גם אחרי ניתוח. משקל יציב עוזר לשמור על התוצאה.'),('קופת החולים משתתפת בעלות?','לפעמים, לפי קריטריונים רפואיים של הקופה. כדאי לברר מולה מראש, ולהגיע עם תיעוד של הכאבים והטיפולים.'),('ואם אצל גבר מדובר רק בשומן?','כשהבליטה נובעת בעיקר משומן, ייתכן ששאיבת שומן תספיק. הבדיקה מבחינה בין שומן לרקמת שד, ולפעמים יש שילוב של השניים.'),RISK('ייתכנו גם שינוי בתחושה, פגיעה באספקת הדם לפטמה או צלקת בולטת.'),PRICE('ניתוח הקטנת חזה','סוג הניתוח וההיקף שלו')],
 more=['breast-lift','breast-augmentation','liposuction']))

# ---------- 4. breast augmentation ----------
P.append(dict(slug='breast-augmentation',h1='הגדלת חזה',crumb='הגדלת חזה',cat=('t-breast','ניתוחי חזה'),opt='ניתוחי חזה',
 T='ניתוח הגדלת חזה והחלפת שתלים | ד״ר ביאדר בלאל',D='ניתוח הגדלת חזה אצל ד״ר ביאדר בתל אביב: שתל, הרמה או שילוב, מיקום השתל, החלפת שתלים, החלמה וסרטון הסבר.',
 en='Breast augmentation',loc='חזה',keep=('replace',),
 sub='נפח שמתאים לגוף שלכם, במראה טבעי.',
 lead='הגדלת חזה טובה מתחילה בשאלה למה, ולא בשאלה כמה. ד״ר ביאדר בודק את מבנה החזה ואת כמות הרקמה, ומתאים את הניתוח למה שחשוב לכם.',
 film=('dr-breast','ד״ר ביאדר מסביר מתי מתאים שתל, מתי הרמה ומתי שילוב'),vtt=1,ftitle='ד״ר ביאדר מסביר: שתל, הרמה או שילוב',
 ch=[(0,'חזה קטן'),(12.6,'חזה שהתרוקן וצנח'),(33,'כשמספיקה הרמה'),(43,'מה קורה בפגישת הייעוץ')],
 facts=[(CLOCK,'משך הניתוח','שעה עד שעתיים'),(MOON,'הרדמה','כללית'),(CUP,'חזרה לשגרה קלה','שבוע עד שבועיים'),(GYM,'פעילות גופנית','אחרי כ-6 שבועות')],
 body=[three('שתל, הרמה או שילוב?','ד״ר ביאדר מחלק את התשובה לשלושה מצבים, לפי הנפח ומצב העור.',[('החזה קטן','מעטפת העור קטנה ואין מספיק נפח. שתל סיליקון מוסיף את מה שחסר.'),('החזה התרוקן וצנח','שתל לבדו יגדיל חלק מהחזה וישאיר חלק אחר צנוח. לכן משלבים הגדלה והרמה.'),('החזה צנח, והנפח מספיק','כאן לא צריך שתל. <a href="../breast-lift/">הרמת חזה</a> בלבד יכולה לתת תוצאה יפה.')],cuts('איפה יושב השתל?','שתי האפשרויות טובות. הבחירה תלויה בעובי הרקמה, במבנה החזה ובאורח החיים.',[('מעל השריר','כשיש מספיק רקמה שמכסה את השתל. ההחלמה לרוב נוחה יותר.',implant(False)),('מתחת לשריר','כשהרקמה דקה. השריר מוסיף כיסוי בחלק העליון.',implant(True)),('חתך בקפל התחתון','מיקום נפוץ, שמוסתר בדרך כלל מתחת לחזה.',bs(CF))])),
  f'''<section class="section tz"><div class="wrap tp-two"><div><h2>איך בוחרים שתל?</h2><p class="lead">לא לפי תמונה של מישהי אחרת. לפי הגוף שלכם, אורח החיים והמראה שתרצו לראות במראה.</p></div>
        <ul class="tz-ul"><li><b>רוחב החזה.</b> המידה שקובעת איזה שתל ייראה טבעי, ומאיזה גודל הוא כבר גדול מדי.</li><li><b>עובי הרקמה.</b> ככל שהיא דקה יותר, חשוב יותר לבחור מיקום שמסתיר את קצות השתל.</li><li><b>צורה ובליטה.</b> אפשר מראה מתון או מלא יותר. רואים ומחזיקים דוגמאות לפני שמחליטים.</li><li><b>המבט קדימה.</b> שתל כבד מדי מותח את הרקמה עם השנים, ולכן לפעמים פחות הוא יותר.</li></ul></div></section>''',
  fit('למי מתאים ניתוח הגדלת חזה?','למי שרוצים.ות להוסיף נפח, להשלים פער בין הצדדים או להחזיר מלאות שאבדה.','כדאי לשקול ניתוח אם',['החזה קטן ביחס לגוף, וזה מפריע לכם','הנפח ירד אחרי היריון, הנקה או הרזיה','יש פער בולט בין שני הצדדים','המשקל יציב ומצב הבריאות טוב'],'עדיף להמתין אם',['יש היריון או הנקה, או שהם מתוכננים בקרוב','החזה עדיין מתפתח','יש זיהום פעיל או ממצא בחזה שטרם נבדק','ההחלטה מגיעה מלחץ של מישהו אחר']),
  f'''<section class="section np" id="replace"><div class="wrap tp-two"><div><h2>החלפת שתלים והוצאתם</h2><p class="lead">שתלים אינם מיועדים להישאר לכל החיים. אין תאריך תפוגה קבוע, ולכן חשוב לעקוב.</p></div>
        <ul class="tz-ul"><li><b>מתי בודקים?</b> כשיש שינוי בצורה, התקשות, כאב או נפיחות, וגם במעקב הדמיה תקופתי כשאין שום סימן.</li><li><b>מתי מחליפים?</b> כשיש קרע או קופסית מכווצת, או כשרוצים גודל וצורה אחרים.</li><li><b>אפשר גם בלי.</b> מי שרוצים.ות להיפרד מהשתלים יכולים להוציא אותם, ולעיתים לשלב <a href="../breast-lift/">הרמת חזה</a> באותו ניתוח.</li></ul></div></section>''',
  way('ההחלמה מהגדלת חזה',[('consult','פגישת ייעוץ','מבינים מה אתם אוהבים, מה אתם רוצים ומה הציפיות.'),('office','בדיקה ותכנון','בוחנים את מבנה החזה ומחליטים מה הניתוח המתאים.'),('surgeon','הניתוח','בהרדמה כללית. לרוב משתחררים באותו היום או למחרת.'),('doctor','ליווי והחלמה','ביקורות מסודרות, ותוכנית מעקב לשנים הבאות.')],[('בימים הראשונים','תחושת לחץ ומתיחה, בעיקר כשהשתל מתחת לשריר. נעזרים במשככי כאבים.'),('אחרי שבוע עד שבועיים','חזרה לעבודה משרדית ולפעילות קלה.'),('אחרי כ-6 שבועות','חזרה הדרגתית לספורט ולהרמת משקלים, באישור הרופא.'),('בחודשים הבאים','השתל מתייצב במקומו והחזה מתרכך.')]),
  doc('surgery.jpg',1050,700,'50% 50%','ד״ר ביאדר בזמן ניתוח בחדר הניתוח','בוחנים את מבנה החזה ומחליטים מה הניתוח הכי מתאים.',f'לפני הבדיקה, ד״ר ביאדר מקדיש זמן לשיחה: מה אתם אוהבים, מה אתם רוצים ומה הציפיות שלכם. רק אז מחליטים יחד. ד״ר ביאדר הוא {EXP}, והגישה שלו עקבית: תוצאה טבעית והרמונית.')],
 fn='הגדלת חזה',faq=[('כמה זמן מחזיקים שתלים?','אין מספר אחד. שתלים אינם מיועדים לכל החיים, והסיכוי להחלפה או להוצאה עולה עם השנים. מקובל להתחיל מעקב באולטרסאונד או ב-MRI כ-5 עד 6 שנים אחרי הניתוח, ולחזור עליו כל שנתיים-שלוש.'),('אפשר להיניק עם שתלים?','לעיתים קרובות כן, אבל אי אפשר להבטיח. הדבר תלוי גם במיקום החתך ובמבנה החזה. חשוב לספר על כך בתכנון.'),('שתלים מפריעים לבדיקות ממוגרפיה?','אפשר להיבדק, ויש להודיע מראש שיש שתלים. לפעמים צריך צילומים נוספים או בדיקה משלימה.'),('אפשר להגדיל בלי שתל?','לפעמים, בעזרת הזרקת שומן עצמי. השינוי מתון, וחלק מהשומן נספג. בודקים אם הדבר מתאים לכם.'),('איך נמנעים ממראה מלאכותי?','בוחרים שתל לפי רוחב החזה ועובי הרקמה, ולא רק לפי נפח. התאמה נכונה היא מה שנותן מראה טבעי.'),('מה חשוב לדעת על בטיחות השתלים?','קיימים סיבוכים שקשורים לשתל: קופסית מכווצת, קרע, תזוזה וצורך בניתוח נוסף. במקרים נדירים דווח על סוג של לימפומה סביב השתל, בעיקר בשתלים עם מעטפת מחוספסת. נפיחות או גוש חדשים מצריכים בדיקה.'),RISK('ייתכן גם שינוי בתחושה בפטמה.'),PRICE('ניתוח הגדלת חזה','סוג השתל, השילוב עם הרמה')],
 more=['breast-lift','breast-reduction']))

# ---------- 5. tummy tuck ----------
P.append(dict(slug='tummy-tuck',h1='מתיחת בטן',crumb='מתיחת בטן',cat=('t-body','עיצוב הגוף'),opt='עיצוב הגוף',
 T='ניתוח מתיחת בטן בתל אביב | ד״ר ביאדר בלאל',D='ניתוח מתיחת בטן אצל ד״ר ביאדר: רגילה או היקפית, תיקון שרירי הבטן, הצלקת, החלמה וסרטון הסבר של הרופא.',
 en='Abdominoplasty',loc='בטן',keep=('body-lift',),
 sub='בטן שטוחה ומהודקת, בגישה אחראית.',
 lead='אחרי היריון או ירידה גדולה במשקל, לפעמים נשארים עור רפוי ושרירים מופרדים שאימונים לא מחזירים למקום. הניתוח מתאים לנשים ולגברים, ומתוכנן קודם כול סביב הבטיחות.',
 film=('dr-tummy','ד״ר ביאדר מסביר על הגישה שלו לניתוח מתיחת בטן'),vtt=1,ftitle='ד״ר ביאדר מסביר על מתיחת בטן',
 ch=[(0,'הסוד לניתוח מוצלח'),(16.6,'תוצאה טובה, בלי סיכון מיותר'),(33.6,'שילוב עם שאיבת שומן'),(44,'איך שומרים על התוצאה')],
 facts=[(CLOCK,'משך הניתוח','2 עד 4 שעות'),(MOON,'הרדמה','כללית'),(BAND,'מחוך','כ-6 שבועות'),(GYM,'חזרה מלאה לשגרה','אחרי כ-6 שבועות')],
 body=[points(belly,'מה עושים בניתוח מתיחת בטן?','הניתוח מטפל בכמה שכבות יחד: עור, שריר, ולעיתים גם שומן.',[('העור העודף','מסירים את העור הרפוי מהחלק התחתון של הבטן.'),('שרירי הבטן','כשהם התרחקו זה מזה, מקרבים אותם חזרה לקו האמצע.'),('הטבור','נשאר שלכם. מתאימים את מיקומו בעור לאחר המתיחה.'),('הצלקת','ארוכה ונמוכה, מתוכננת לרוב בקו שבגד תחתון מכסה.'),('המותניים','שאיבת שומן עדינה יכולה להשלים את הקו.')]),
  three('איזו מתיחת בטן מתאימה לכם?','התשובה תלויה בכמות העור, במצב השרירים ובמקום שבו נמצא העודף.',[('מתיחת בטן רגילה','לעור רפוי בקדמת הבטן, עם או בלי הפרדת שרירים. זה הניתוח הנפוץ.'),('מתיחה היקפית (Body Lift)','אחרי ירידה גדולה במשקל, כשיש עודף גם במותניים ובגב התחתון. הניתוח ארוך יותר, והצלקת מקיפה את הגוף.','body-lift'),('רק שאיבת שומן','כשהעור אלסטי והשרירים במקומם, ייתכן שלא צריך מתיחה. <a href="../liposuction/">שאיבת שומן</a> יכולה להספיק.')]),
  f'''<section class="section tz"><div class="wrap tp-two"><div><h2>גישה שמרנית, מתוך ניסיון</h2><p class="lead">צלקת ארוכה היא חלק מהניתוח. סיבוכים הם מה שמשתדלים למנוע, וכאן התכנון חשוב.</p></div>
        <ul class="tz-ul"><li><b>לא מותחים יותר מדי.</b> מתח גבוה על העור פוגע באספקת הדם ומקשה על הריפוי.</li><li><b>שואבים במידה.</b> כמות שנותנת חיטוב יפה, גם אם בעתיד יידרש טיפול נוסף.</li><li><b>מתכוננים היטב.</b> משקל יציב, הפסקת עישון וכושר בסיסי משפיעים על ההחלמה.</li></ul></div></section>''',
  fit('למי מתאים ניתוח מתיחת בטן?','לנשים ולגברים שהמשקל שלהם יציב, אבל העור והשרירים לא חזרו למקום.','כדאי לשקול ניתוח אם',['נשאר עור רפוי אחרי היריון או הרזיה','שרירי הבטן התרחקו זה מזה','יש גירוי חוזר בקפל העור','המשקל יציב כמה חודשים'],'עדיף להמתין אם',['מתוכנן היריון נוסף','תהליך הירידה במשקל עדיין נמשך','רוב השומן נמצא עמוק, סביב האיברים','קשה כרגע להפסיק לעשן']),
  way('ההחלמה ממתיחת בטן',[('consult','פגישת ייעוץ','בודקים עור, שרירים ובקעים, ועוברים על הרקע הרפואי.'),('office','תכנון אישי','בוחרים היקף, קו צלקת, ושילוב של שאיבת שומן במידת הצורך.'),('or','הניתוח','בהרדמה כללית, עם השגחה בבית החולים אחריו.'),('doctor','ליווי והחלמה','מחוך, ביקורות והנחיות ברורות לכל שבוע.')],[('בימים הראשונים','הולכים מעט ולאט, בכיפוף קל. ייתכנו נקזים קטנים, שמוסרים בביקורת.'),('בשבועות הראשונים','נזקקים לעזרה בבית. לא מרימים משאות, וגם לא ילדים.'),('אחרי כ-6 שבועות','חזרה הדרגתית לספורט, באישור הרופא.'),('עד שנה וחצי','הנפיחות נעלמת והצלקת ממשיכה להתבהר.')]),
  doc('lift-or.webp',1400,933,'50% 50%','ד״ר ביאדר בלאל בזמן ניתוח','הסוד לניתוח מתיחת בטן מוצלח זה לנסות כמה שיותר להימנע מסיבוכים.',f'ד״ר ביאדר הוא {EXP}. הוא מתכנן את הניתוח כך שייתן את התוצאה המרבית, ועדיין יישאר שמרן מספיק כדי לשמור עליכם. גם אורח החיים שלכם הוא חלק מהתוצאה: תנועה, תזונה טובה ומשקל יציב.')],
 fn='מתיחת בטן',faq=[('מה ההבדל בין מתיחת בטן לשאיבת שומן?','שאיבת שומן מסירה שומן שמתחת לעור. מתיחת בטן מסירה עור עודף ויכולה לתקן הפרדת שרירים. לפעמים משלבים בין השתיים.'),('איך תיראה הצלקת?','היא ארוכה ונמוכה, מצד לצד, ולרוב יש גם צלקת סביב הטבור. בחודשים הראשונים היא אדומה, ובמשך שנה עד שנה וחצי היא בדרך כלל מתבהרת.'),('הניתוח מתקן בקע?','לעיתים אפשר לתקן בקע קטן באותו ניתוח. אם יש חשד לבקע, מבררים אותו מראש, לפעמים בעזרת הדמיה.'),('מה אם יהיה היריון אחרי הניתוח?','היריון אפשרי, אבל הוא עלול למתוח שוב את העור ואת השרירים. לכן עדיף לנתח אחרי שהמשפחה הושלמה.'),('הניתוח מתאים גם לגברים?','כן, בעיקר אחרי ירידה גדולה במשקל. התכנון שונה, ושומר על קווי מתאר גבריים.'),('זה תחליף לירידה במשקל?','לא. התוצאה הטובה ביותר מתקבלת כשהמשקל כבר יציב. לפעמים העצה הנכונה היא לרדת במשקל קודם.'),RISK('ייתכנו גם הצטברות נוזל מתחת לעור, ירידה בתחושה, פגיעה באספקת הדם לעור וקרישי דם.'),PRICE('ניתוח מתיחת בטן','סוג המתיחה, השילוב עם שאיבת שומן')],
 more=['liposuction','breast-lift']))

# ---------- 6. liposuction ----------
P.append(dict(slug='liposuction',h1='שאיבת שומן',crumb='שאיבת שומן',cat=('t-body','עיצוב הגוף'),opt='עיצוב הגוף',tall=1,
 T='ניתוח שאיבת שומן בתל אביב | ד״ר ביאדר בלאל',D='שאיבת שומן בבטן, במותניים, בירכיים, בסנטר ובצוואר אצל ד״ר ביאדר: למי מתאים, למי לא, החלמה וסרטוני הסבר.',
 en='Liposuction',loc='גוף',keep=(),
 sub='קווי מתאר נקיים, במקום שבו השומן מתעקש.',
 lead='יש אזורים שלא מגיבים לאימונים ולתזונה. שאיבת שומן מעצבת אותם, אצל נשים וגברים. לא לכולם היא מתאימה, וד״ר ביאדר אומר את זה בפשטות כבר בתחילת הסרטון.',
 film=('dr-lipo','ד״ר ביאדר מסביר למי מתאימה שאיבת שומן ולמי לא'),ftitle='ד״ר ביאדר מסביר: למי זה מתאים, ולמי לא',
 ch=[(13.8,'למי זה לא מתאים'),(33.8,'למי זה כן מתאים'),(51.1,'עיצוב בעזרת אולטרסאונד'),(70.3,'כשיש גם עודף עור')],
 facts=[(CLOCK,'משך הניתוח','שעה עד שעתיים'),(MOON,'הרדמה','מקומית או כללית'),(BAND,'מחוך','כמה שבועות'),(LEAF,'תוצאה סופית','עד חצי שנה')],
 body=[f'''<section class="section nm tm"><div class="wrap">{head('איזה שומן אפשר לשאוב?','לא כל בטן בולטת היא אותו סיפור. ד״ר ביאדר מדגים את ההבדל בשרטוט.')}<div class="nm-grid">
        <article>{fat(False)}<h3>שומן מתחת לעור</h3><p>השומן שאפשר לצבוט ביד. אותו אפשר לשאוב, לעצב ולצמצם.</p><ul><li>העור אלסטי? שאיבת שומן יכולה להספיק</li><li>יש גם עודף עור? שוקלים <a href="../tummy-tuck/">מתיחת בטן</a></li></ul></article>
        <figure class="nm-film">{film('dr-lipo-belly','ד״ר ביאדר מסביר על שרטוט את ההבדל בין שומן תת-עורי לשומן עמוק',tall=True,w=640)}<figcaption><b>ד״ר ביאדר מסביר על שרטוט</b><small>דקה אחת</small></figcaption></figure>
        <article>{fat(True)}<h3>שומן עמוק, סביב האיברים</h3><p>הוא נמצא מתחת לשרירי הבטן, ואי אפשר לשאוב אותו.</p><ul><li>הבטן בולטת אבל קשה למגע</li><li>הפתרון העיקרי הוא ירידה במשקל</li></ul></article></div></div></section>''',
  points(body,'באילו אזורים מטפלים?','כמעט בכל מקום שיש בו שומן תת-עורי עודף. לפעמים מטפלים בכמה אזורים יחד, כדי לשמור על פרופורציה.',[('סנטר וצוואר','הדגשה של קו הלסת, דרך פתחים קטנים.'),('חזה גברי','לבד, או יחד עם ניתוח <a href="../breast-reduction/#men">גניקומסטיה</a>.'),('בטן','כשהעור מהודק והשומן נמצא מתחתיו.'),('מותניים','הקו שמשנה את כל הצללית, מלפנים ומאחור.'),('ירכיים','הצד הפנימי או החיצוני, בעדינות ובהדרגה.')]),
  three('עיצוב, לא רק הסרה','מה שנשאר חשוב לא פחות ממה שיוצא.',[('שאיבת שומן קלאסית','צינורית דקה נכנסת דרך פתחים קטנים. עובדים בשכבות, כדי לקבל משטח חלק.'),('בעזרת אולטרסאונד','האנרגיה מחממת את הרקמה ועוזרת לעור להתכווץ. מתאים כשהעור מעט רפוי.'),('High Definition','עיצוב מדויק יותר, שמדגיש את קווי המתאר הטבעיים של הגוף, אצל מי שמתאימים.ות לכך.')]),
  fit('למי מתאימה שאיבת שומן?','לנשים ולגברים קרובים למשקל היציב שלהם, עם שומן מקומי שלא זז.','מתאים במיוחד אם',['השומן ממוקד באזור מסוים','העור אלסטי ומתכווץ היטב','המשקל יציב','הציפיות הן לעיצוב, ולא לירידה במשקל'],'פחות מתאים אם',['יש השמנה משמעותית','רוב השומן עמוק, סביב האיברים','יש עור רפוי בעודף גדול','יש היריון או בעיה רפואית לא מאוזנת']),
  way('ההחלמה משאיבת שומן',[('consult','פגישת ייעוץ','בודקים את השומן ואת העור, ואומרים בכנות אם זה מתאים.'),('mark','סימון ותכנון','מסמנים את האזורים בעמידה, לפני הניתוח.'),('surgeon','הניתוח','פתחים קטנים וצינורית דקה. לרוב חוזרים הביתה באותו היום.'),('doctor','ליווי והחלמה','מחוך, ביקורות ומעקב עד שהתוצאה מתייצבת.')],[('בימים הראשונים','נפיחות, סימנים כחולים ורגישות, כמו אחרי אימון קשה.'),('אחרי כשבוע','רבים חוזרים לעבודה משרדית. ההליכה מומלצת.'),('אחרי 4 עד 6 שבועות','חזרה הדרגתית לספורט מאומץ, באישור הרופא.'),('עד חצי שנה','הנפיחות נעלמת, והצורה הסופית מתגלה.')]),
  doc('surgery.jpg',1050,700,'50% 50%','ד״ר ביאדר בזמן ניתוח בחדר הניתוח','אנשים שצריכים בעיקר לרדת במשקל לפני שהם שוקלים לעשות פעולה נוספת.',f'כך אומר ד״ר ביאדר על מי ששאיבת שומן לא תעזור להם. הוא {EXP}, ומעדיף לומר את האמת בפגישה הראשונה: לפעמים מתאימה שאיבה, לפעמים שילוב עם הסרת עור, ולפעמים עדיף לחכות.')],
 fn='שאיבת שומן',faq=[('כמה משקל יורדים בשאיבת שומן?','זו לא שיטה לירידה במשקל. השינוי נראה בצורה ובהיקפים, הרבה יותר מאשר על המשקל.'),('השומן יכול לחזור?','תאי השומן שהוסרו לא חוזרים. אם עולים במשקל, התאים שנשארו יכולים לגדול, גם באזורים אחרים. משקל יציב שומר על התוצאה.'),('מה קורה לעור אחרי השאיבה?','כשהעור אלסטי, הוא מתכווץ אל הצורה החדשה. כשיש עודף עור גדול, שאיבה לבדה עלולה להדגיש אותו, ואז שוקלים גם הסרת עור.'),('אפשר לעשות שאיבת שומן בסנטר?','כן. זה אחד האזורים הנפוצים, אצל נשים וגברים. בודקים קודם אם מדובר בשומן, בעור רפוי או במבנה הסנטר.'),('שאיבת שומן מעלימה צלוליט?','לא. צלוליט קשור למבנה של העור ושל רקמת החיבור, ושאיבת שומן לא נועדה לטפל בו.'),('נשארות צלקות?','הפתחים קטנים, ולרוב ממוקמים במקומות מוצנעים. הסימנים מתבהרים עם הזמן.'),RISK('ייתכנו גם אי-סדירות במשטח העור, הצטברות נוזל, שינוי בתחושה, ובמקרים נדירים קרישי דם או תסחיף שומן.'),PRICE('שאיבת שומן','מספר האזורים, השיטה')],
 more=['tummy-tuck','breast-reduction']))

exec(open('tools/more_treatments.py',encoding='utf-8').read())

# ---------- build ----------
for p in P:
    s=p['slug']; assert len(p['T'])<=60 and len(p['D'])<=120,(s,len(p['T']),len(p['D']))
    ab=lambda x:rel(x,s,p['keep'])
    hd=re.sub(r'<title>.*?</title>',lambda m:f'<title>{p["T"]}</title>\n<meta name="description" content="{p["D"]}">',HEAD)
    c=rep(CONTACT,'פגישת ייעוץ היא הצעד הראשון. נכיר, נבין מה חשוב לכם, ונבנה יחד את התהליך הנכון.','בפגישת הייעוץ נבדוק מה מתאים לכם, נענה על כל שאלה, ותצאו עם תמונה ברורה.')
    c=rep(c,'מה תרצו לשתף','מה חשוב לכם לשתף'); c=rep(c,f'<option>{p["opt"]}</option>',f'<option selected>{p["opt"]}</option>')
    j=rep(JS0,'כדי שנחזור אליכם','ונחזור אליכם בהקדם'); j=rep(j,'היי, הגעתי מהאתר ואשמח לתאם פגישת ייעוץ',f'היי, הגעתי מעמוד {p["crumb"]} באתר ואשמח לתאם פגישת ייעוץ')
    tall=p.get('tall'); play='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3v18l15-9z"/></svg>'
    if p.get('film'):
        chap=f'''<div class="tc" role="group" aria-label="קפיצה לנושא בסרטון"><p>{p['ftitle']}</p>{''.join(f'<button type="button" data-t="{t}">{play}<span>{l}</span><time>{mmss(t)}</time></button>' for t,l in p['ch'])}</div>'''
        hero=film(p['film'][0],p['film'][1],True,tall,640 if tall else 720,960,p.get('vtt'))
    else:
        chap='<nav class="hz-n" aria-label="בעמוד הזה">'+''.join(f'<a href="{u}">{l}</a>' for u,l in p['nav'])+'</nav>'
        hero=f'''<div class="hz"><div class="hz-o">{p['hero']}</div><div class="hz-d"><img src="../../img/hero-doctor.webp" width="360" height="360" alt="ד״ר ביאדר בלאל"></div></div>'''
    facts='' if not p['facts'] else f'''<section class="tp-facts" aria-label="{p.get('fl','הניתוח בקצרה')}"><div class="wrap"><dl>{''.join(f'<div>{i}<dt>{a}</dt><dd>{b}</dd></div>' for i,a,b in p['facts'])}</dl><p>הזמנים משוערים ומשתנים מאדם לאדם.</p></div></section>'''
    main=f'''<main id="top">
    <section class="tp-hero nh"><div class="wrap tp-hgrid">
      <div class="tp-copy">
        <nav class="tp-crumb" aria-label="מיקום באתר"><a href="../">דף הבית</a><span aria-hidden="true">/</span><a href="../#{p['cat'][0]}">{p['cat'][1]}</a><span aria-hidden="true">/</span><span aria-current="page">{p['crumb']}</span></nav>
        <h1>{p['h1']}</h1>
        <p class="tp-sub">{p['sub']}</p>
        <p class="tp-lead">{p['lead']}</p>
        {chap}
        <p class="tp-sign"><b>ד״ר ביאדר בלאל</b> מומחה בכירורגיה פלסטית · דירוג 5.0 לפי 222 חוות דעת</p>
      </div>
      {hero}
    </div></section>

    {facts}

    '''+'\n\n    '.join(p['body'])+f'''

    {faqs(p['fn'],p['faq'])}
    <nav class="tx" aria-label="טיפולים קרובים"><div class="wrap"><b>אולי יעניין אתכם גם</b>{''.join(f'<a href="../{m}/">{MORE[m]}</a>' for m in p['more'])}</div></nav>

    {c}
    <p class="wrap tp-note">המידע בעמוד הוא כללי ואינו תחליף לייעוץ רפואי אישי. האיורים להמחשה.</p>
  </main>

'''
    plain=lambda x:re.sub(r'<[^>]+>','',x)
    ld=[{"@context":"https://schema.org","@type":"MedicalProcedure","name":p['h1'],"alternateName":p['en'],"procedureType":"https://schema.org/"+p.get("proc","SurgicalProcedure"),"bodyLocation":p['loc'],"description":p['D']},
    {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":plain(x)}} for q,x in p['faq']]}]
    o=ab(hd)+CSS+'</style>\n<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>\n'+ab(SHELL)+main+ab(FOOT)+j+ab(TAIL)
    d='peach-original/'+s; os.makedirs(d,exist_ok=True); open(d+'/index.html','w',encoding='utf-8',newline='\n').write(o)
    miss=[u for u in set(re.findall(r'(?:src|poster)="(\.\./[^"]+)"',o)) if not os.path.exists(os.path.join(d,u))]
    imgs=re.findall(r'<img src="([^"]+)"',main); dup={u for u in imgs if imgs.count(u)>1}
    links=[u for u in set(re.findall(r'href="(\.\./[\w-]+/)',o)) if not os.path.exists(os.path.join(d,u,'index.html'))]
    dead=[a for a in set(re.findall(r'href="#([\w-]+)"',main)) if a!='wa' and f'id="{a}"' not in o]
    print(s,'dead',dead,'words',len(plain(main).split()),'missing',miss,'dup',dup,'badlinks',links,'emdash','—' in main)
