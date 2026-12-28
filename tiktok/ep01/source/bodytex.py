"""Planche corps = tissu repris de la planche tete, etendu aux bras et au bas du corps."""
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter as gf
from views import VIEWS
tint_=lambda k: np.array([1.0,.80,.66]) if k=='j' else np.array([1.0,.86,.76])
def load(p): return np.asarray(Image.open(p).convert('RGB'),float)/255
def tile(c,h,w):
    c=np.concatenate([c,c[:,::-1]],1); c=np.concatenate([c,c[::-1]],0); r=np.tile(c,(h//c.shape[0]+1,w//c.shape[1]+1,1)); return r[:h,:w]
for w_,crop in (('j',(185,900,365,1010)),('k',(250,870,520,1000))):
    H=load(f'../gen/{w_}_head.png'); B=load(f'sh_{w_}_body.png'); h,w,_=B.shape
    fd,bd=VIEWS[w_]['front'],VIEWS[w_]['body']
    S=(1536/bd[3])/(768/fd[3]); F=Image.fromarray((H[:,:768]*255).astype('uint8')).resize((round(768*S),round(1024*S)),Image.LANCZOS); F=np.asarray(F,float)/255
    x0=768-F.shape[1]//2; y0=round(512-(fd[1]-bd[1])*1536/bd[3]-F.shape[0]/2)
    src=H[800:950,190:352] if w_=='j' else H[850:1015,150:300]
    Image.fromarray((np.clip(src,0,1)*255).astype('uint8')).save(f'tile_{w_}.png')
    p=np.asarray(Image.fromarray((src*255).astype('uint8')).resize((int(src.shape[1]*S),int(src.shape[0]*S)),Image.LANCZOS),float)/255
    if w_=='j': cloth=(B[...,0]>B[...,1]*1.15)&(B[...,2]>B[...,1]*1.1)
    else: cloth=(B[...,1]>B[...,0]*1.12)
    sh=B.mean(-1)/np.median(B.mean(-1)[cloth]); T=tile(p,h,w)*np.clip(sh,.45,1.15)[...,None]
    sk=(B[...,0]>B[...,2]*1.15)&~cloth; mean=np.median((B*tint_(w_))[sk],0); m2=gf(sk.astype(float),1)[...,None]>.9
    Image.fromarray(np.clip(np.where(m2,B*tint_(w_),mean)*255,0,255).astype('uint8')).save(f'tex_{w_}_skin.png')
    cl=gf(cloth.astype(float),1.2)[...,None]; dil=gf(cloth.astype(float),6)[...,None]>.02
    n=gf(np.random.default_rng(1).standard_normal((h,w)),1); n/=n.std(); tint=np.array([1.0,.86,.74]) if w_=='j' else np.array([1.02,.95,.88])
    out=np.where(dil,T*cl+tile(p,h,w)*(1-cl)*.8,B*tint*(1+.035*n)[...,None])
    hh,ww,_=F.shape; m=np.zeros((hh,ww)); m[14:-22,26:-26]=1; m=gf(m,9)
    ys,ye=max(0,y0),y0+hh; f=F[ys-y0:]; m=m[ys-y0:][...,None]; reg=out[ys:ye,x0:x0+ww]; bg=(np.abs(f-f[5,5]).max(-1,keepdims=True)<.05)
    out[ys:ye,x0:x0+ww]=reg*(1-m*(1-bg))+f*m*(1-bg)
    Image.fromarray(np.clip(out*255,0,255).astype('uint8')).save(f'tex_{w_}_body.png'); print(w_,y0,F.shape)
