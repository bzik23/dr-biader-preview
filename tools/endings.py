# LAST build step, run from the repo root after any other generator: python -X utf8 tools/endings.py
# films (.ff) stop when finished; those listed show a chosen still from the same film (media/end/<film>-end.webp), the rest keep their last frame or opening picture
import re,glob
STILL={'dr-ears-or','dr-ears','dr-reduction','dr-fillers','dr-lipo-belly'}; POSTER={'meet-doctor','nose-closed','tst-polina'}
def ending(name,url):
    if name in STILL: return f''' onplay="(new Image).src='{url}'" onended="this.autoplay=false;this.poster='{url}'"'''
    return '' if name in POSTER else ' onended="event.stopImmediatePropagation()"'
def apply(html,url):
    n=[]
    def fix(m):
        name=re.search(r'([\w-]+)\.mp4',m.group(3)).group(1) if '.mp4' in m.group(3) else None
        if not name or name=='hero-clinic': return m.group(0)
        t=re.sub(r' on(?:ended|play)="[^"]*"| loop(?=[ >])','',m.group(2)); n.append(name)
        return m.group(1)+t.replace('<video','<video'+ending(name,url(name)),1)+m.group(3)
    return re.sub(r'(<div class="ff[ "][^>]*>\s*)(<video\b[^>]*>)(.*?</video>)',fix,html,flags=re.S),n
if __name__=='__main__':
    for f in glob.glob('peach-original/**/index.html',recursive=True)+['hero-logo/index.html']:
        s=open(f,encoding='utf-8',newline='').read(); up='../'*(f.replace('\\','/').count('/'))
        o,n=apply(s,lambda x:f'{up}media/end/{x}-end.webp')
        if n: open(f,'w',encoding='utf-8',newline='').write(o); print(f,n)
