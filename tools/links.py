# every page folder under peach-original/. Add a new page here and all the generators link to it correctly.
import re
PAGES=('breast-lift','breast-augmentation','breast-reduction','nose-surgery','eyelid-surgery','ear-pinning','tummy-tuck','liposuction','facelift','forehead-lift','chin-surgery','buttock-lift','thigh-lift','mommy-makeover','post-weight-loss','cleft-lip-palate','congenital','hyperhidrosis','botox','privacy','accessibility','about')
def rel(x,me,keep=()):
    """home-page markup -> markup for the page in folder `me`; `keep` = ids that exist on that page"""
    x=x.replace('href="./"','href="../"').replace('class="skip" href="#top"','class="skip" href="#@top"').replace(f'href="{me}/"','href="./"').replace(f'href="{me}/#','href="#@')
    for p in PAGES: x=x.replace(f'href="{p}/',f'href="../{p}/')
    x=x.replace('../img/','../../img/').replace('../media/','../../media/')
    if me in ('privacy','accessibility'): x=x.replace('href="#contact"','href="../#contact"')
    ok='|'.join(('contact','wa','@')+tuple(keep))
    return re.sub(rf'href="#(?!"|{ok})([\w-]*)"',r'href="../#\1"',x).replace('href="#@','href="#')

# title, description and share card (WhatsApp, Facebook, LinkedIn, X, Telegram). When the site moves to its own domain, change SITE and run this file plus all the generators.
SITE='https://bzik23.github.io/dr-biader-preview/'
def meta(head,T,D,me=''):
    head=re.sub(r'<meta (?:name="(?:description|twitter:[^"]*)"|property="og:[^"]*")[^>]*>\n?','',head)
    url=SITE+'peach-original/'+(me+'/' if me else ''); img=SITE+'img/share-card.jpg'
    og=[('type','website'),('locale','he_IL'),('site_name','ד״ר ביאדר'),('title',T),('description',D),('url',url),('image',img),('image:secure_url',img),('image:type','image/jpeg'),('image:width','1200'),('image:height','630'),('image:alt','ד״ר ביאדר לצד הלוגו שלו')]
    new=f'<title>{T}</title>\n<meta name="description" content="{D}">\n'+'\n'.join(f'<meta property="og:{k}" content="{v}">' for k,v in og)+'\n<meta name="twitter:card" content="summary_large_image">'
    assert '"' not in T+D
    return re.sub(r'<title>.*?</title>',lambda m:new,head,count=1)
if __name__=='__main__':
    p='peach-original/index.html'; h=open(p,encoding='utf-8',newline='').read(); k=h.index('LAYOUT CONCEPT')
    T='ד״ר ביאדר בלאל | מומחה בכירורגיה פלסטית בתל אביב'; D='ניתוחים פלסטיים וטיפולים אסתטיים אצל ד״ר ביאדר בלאל, מומחה בכירורגיה פלסטית בתל אביב. תוצאה טבעית והרמונית.'
    assert len(T)<=60 and len(D)<=120
    open(p,'w',encoding='utf-8',newline='').write(meta(h[:k],T,D)+h[k:])
