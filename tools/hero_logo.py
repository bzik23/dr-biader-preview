# builds /hero-logo/ from /peach-original/: on desktop too, the hero shows only the logo; the copy moves under it, above the trust strip
import re,pathlib
R=pathlib.Path(__file__).resolve().parent.parent
s=(R/"peach-original/index.html").read_text(encoding="utf-8")
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
s=re.sub(r'href="(?!https?:|tel:|mailto:|\.|/|#|data:)([a-z][a-z-]*/(?:#[\w-]+)?)"',r'href="../peach-original/\1"',s)
sub('<meta property="og:type"','<meta name="robots" content="noindex">\n<meta property="og:type"')
sub('dr-biader-preview/peach-original/">','dr-biader-preview/hero-logo/">')
sub('<blockquote class="hero-quote">','<div class="hero-side"><blockquote class="hero-quote">')
sub('222 חוות דעת של מטופלים.ות</div>\n        </div>','222 חוות דעת של מטופלים.ות</div></div>\n        </div>')
CSS='''/* ===== desktop hero (30/12): like mobile, the logo alone beside the film; the copy follows right below, above the trust strip ===== */
@media (min-width:981px){
  #hero{display:block;min-height:0;padding-bottom:0}
  #hero .hero-panels{inset:0 0 auto;height:100vh;height:100svh}
  #hero .hero-panels::after{background:
    linear-gradient(to top,var(--bg) 0%,rgba(var(--scrim-rgb),0) 20%),
    linear-gradient(to left, rgba(var(--scrim-rgb),.97) 0%, rgba(var(--scrim-rgb),.93) 30%, rgba(var(--scrim-rgb),.7) 44%, rgba(var(--scrim-rgb),.25) 54%, rgba(var(--scrim-rgb),0) 62%),
    linear-gradient(to bottom, rgba(var(--scrim-rgb),.6) 0%, rgba(var(--scrim-rgb),0) 15%),
    radial-gradient(120% 90% at 86% 8%, var(--mauve-soft) 0%, transparent 46%)}
  .hero-logo{position:relative;z-index:2;display:grid;place-items:center;height:100vh;height:100svh;padding-bottom:12vh;margin-inline-end:47vw}
  .hero-logo img{grid-area:1/1;width:clamp(160px,13.5vw,190px);height:auto;opacity:0;animation:sgFade 1.4s cubic-bezier(.22,.8,.24,1) .2s forwards}
  .hero-logo .hl-sub{clip-path:inset(93% -2px -2px -2px);filter:brightness(.8) drop-shadow(.35px 0 0 #94722F)}
  #hero .hero-cue{top:0;bottom:auto;height:calc(100svh - 18px);align-items:flex-end;color:var(--ink)}
  #hero .hero-inner{background:var(--bg);padding-block:clamp(2.6rem,6vh,4.6rem) clamp(2.8rem,6.5vh,5rem)}
  #hero .hero-copy{max-width:940px;margin-inline:auto;padding:0;display:grid;grid-template-columns:auto auto;justify-content:center;column-gap:clamp(2.5rem,6vw,6rem);align-items:center}
  #hero .hero-id{grid-area:1/1/2/3;justify-self:center;align-items:center;text-align:center;border:0;padding:0;margin-bottom:clamp(1.4rem,3.2vh,2.2rem)}
  #hero h1.blend{grid-area:2/1;font-size:clamp(2rem,2.9vw,2.75rem);font-weight:500;line-height:1.14;letter-spacing:0;margin-top:0}
  #hero .hero-id{gap:.35rem}
  #hero .hero-spec{align-self:center}
  #hero .hero-name{font-weight:500;font-size:1.3rem}
  #hero .hero-spec{font-size:.8rem;font-weight:500;letter-spacing:.1em}
  #hero .hero-side{grid-area:2/2;border-inline-start:1px solid var(--olive);padding-inline-start:clamp(1.6rem,3vw,2.8rem)}
  #hero .hero-quote{margin:0;border:0;padding:0;font-size:clamp(1.05rem,1.2vw,1.18rem);line-height:1.7}
  #hero .hero-rating{margin-top:1rem;font-size:.86rem}
  #hero .hero-rating b{font-weight:500;font-size:1rem}
  /* the header logo steps aside while the large one is on screen */
  #hdr .brand{transition:opacity .35s,visibility .35s}
  body:has(#hero) #hdr.at-hero .brand{opacity:0;visibility:hidden}
}
@media (min-width:981px) and (prefers-reduced-motion:reduce){.hero-logo img{opacity:1;animation:none}}
/* mobile (30/12): a finer, quieter logo over the film */
@media (max-width:980px){.hero-logo img{width:min(46vw,230px)}}
/* trust slider on phones (30/12): 1.5s each; the old item clears before the next one appears, so texts never overlap */
@media (max-width:760px) and (prefers-reduced-motion:no-preference){
  .ts-on .trust-cell{transition:opacity .16s ease-in,transform 0s .16s}
  .ts-on .trust-cell.on{transition:opacity .32s ease-out .16s,transform .45s cubic-bezier(.22,.8,.24,1) .16s}
}
/* the copy sits below the fold now, so its entrance waits until it is reached */
.hero-copy.wait,.hero-copy.wait *{animation-play-state:paused!important}

'''
sub('/* ===== header actions (25/12)',CSS+'/* ===== header actions (25/12)')
sub('  /* HERO: keep blurred background video in step','''  /* hero copy: play its entrance when it scrolls into view */
  (function(){
    var c=document.querySelector(".hero-copy");if(!c||!("IntersectionObserver" in window))return;
    c.classList.add("wait");
    new IntersectionObserver(function(e,o){if(e[e.length-1].isIntersecting){c.classList.remove("wait");o.disconnect();}},{threshold:.2}).observe(c);
  })();

  /* HERO: keep blurred background video in step''')
sub('contains("a11y-still"))go(i+1);},2000);','contains("a11y-still"))go(i+1);},1500);')
sub("soft slider, 2s each","soft slider, 1.5s each")
(R/"hero-logo/index.html").write_text(s,encoding="utf-8",newline="\n")
