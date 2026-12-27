# every page folder under peach-original/. Add a new page here and all the generators link to it correctly.
import re
PAGES=('breast-lift','breast-augmentation','breast-reduction','nose-surgery','eyelid-surgery','ear-pinning','tummy-tuck','liposuction','facelift','forehead-lift','chin-surgery','buttock-lift','thigh-lift','mommy-makeover','post-weight-loss','cleft-lip-palate','congenital','hyperhidrosis','botox','privacy')
def rel(x,me,keep=()):
    """home-page markup -> markup for the page in folder `me`; `keep` = ids that exist on that page"""
    x=x.replace(f'href="{me}/"','href="./"').replace(f'href="{me}/#','href="#@')
    for p in PAGES: x=x.replace(f'href="{p}/',f'href="../{p}/')
    x=x.replace('../img/','../../img/').replace('../media/','../../media/')
    if me=='privacy': x=x.replace('href="#contact"','href="../#contact"')
    ok='|'.join(('contact','wa','@')+tuple(keep))
    return re.sub(rf'href="#(?!"|{ok})([\w-]*)"',r'href="../#\1"',x).replace('href="#@','href="#')
