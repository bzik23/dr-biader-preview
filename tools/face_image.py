# Face and neck card picture: swaps the pink studio backdrop for warm beige, keeps the hair.
# Run from the repo root: python tools/face_image.py WORKDIR   (source picture at WORKDIR/dl/face.jpg)
import sys,os,numpy as np,cv2
from PIL import Image
S=sys.argv[1]; im=Image.open(S+'/dl/face.jpg').convert('RGB'); m=S+'/mask.png'
if not os.path.exists(m):
    from rembg import remove,new_session
    remove(im,session=new_session('birefnet-general'),only_mask=True).save(m)
a=np.asarray(Image.open(m).convert('L')).astype(np.float32)/255
x=np.asarray(im).astype(np.float32); H,W=a.shape; yy,xx=np.mgrid[0:H,0:W]
y1,x0,x1=int(H*.07),int(W*.1),int(W*.131)
z=np.zeros((H,W),np.uint8); z[:y1,x0:x1]=(x.mean(2)[:y1,x0:x1]<190); z=cv2.dilate(z,np.ones((9,9),np.uint8)); z[:,x1+4:]=0
x=cv2.inpaint(x.astype(np.uint8),z,7,cv2.INPAINT_TELEA).astype(np.float32); a[z>0]=0
bg=np.median(x[a<.02],axis=0)
t=np.array([222,211,199],np.float32)*(1.03-.10*(yy/H)-.04*(xx/W))[...,None]
# backdrop seen between hairs: pink by colour (blue nearly equals green), only around the hair edge
g=np.maximum(x[...,1],1); pink=np.clip((x[...,2]/g-.80)/.13,0,1)*np.clip((x[...,0]-90)/80,0,1)
zone=cv2.GaussianBlur((a<.5).astype(np.float32),(0,0),9); hair=((xx>W*.5)&(yy<H*.78)).astype(np.float32)
w=np.maximum(1-a,pink*np.clip(zone*4,0,1)*hair)[...,None]
new=np.clip(x/bg*t,0,255)
# wisps over the backdrop: keep their darkness, drop the leftover pink hue
L=new.mean(2,keepdims=True); tl=t.mean(2,keepdims=True); new=new*.25+(t*L/tl)*.75
zf=cv2.GaussianBlur(cv2.dilate(z,np.ones((13,13),np.uint8)).astype(np.float32),(0,0),2.5)*(xx<W*.1335); out=x*(1-w)+new*w; out=np.clip(out*(1-zf[...,None])+t*zf[...,None],0,255).astype(np.uint8)
o=Image.fromarray(out); o.save(S+'/face-new.png'); o.save('img/cat-face-neck.jpg',quality=88,optimize=True)
c=Image.new('RGB',(1920,1500)); c.paste(o,(0,0)); c.paste(o.crop((900,250,1240,650)).resize((544,640)),(0,860)); c.paste(o.crop((180,0,520,400)).resize((544,640)),(560,860)); c.paste(o.crop((860,480,1260,856)).resize((680,640)),(1120,860)); c.save(S+'/face-check.png')
