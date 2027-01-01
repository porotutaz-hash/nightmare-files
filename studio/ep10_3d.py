"""Test: same flat characters, 3D set (bg/canyon.png, made with Higgsfield). Run: python ep10_3d.py t 0 1 ... | r"""
import sys,os
_a=sys.argv;sys.argv=['x','n']
import ep10 as M
from ep10 import *
sys.argv=_a
import numpy as np
def surf(im):
    a=np.asarray(im.convert('RGBA')).astype(np.uint16);al=a[:,:,3:];b=np.dstack([a[:,:,[2,1,0]]*al//255,al]).astype(np.uint8).copy(order='C')
    return C.ImageSurface.create_for_data(bytearray(b.tobytes()),C.FORMAT_ARGB32,im.width,im.height)
def build():
    """split the set in two layers (far view / cliffs) so they can slide at different speeds"""
    import cv2
    im=cv2.cvtColor(cv2.imread('bg/canyon.png'),cv2.COLOR_BGR2RGB);im=cv2.resize(im,(1620,2880),interpolation=cv2.INTER_AREA)
    hh,w=im.shape[:2];L,R=int(.20*w),int(.81*w)
    m=np.full((hh,w),cv2.GC_BGD,np.uint8);top=int(.505*hh);m[top:int(.935*hh),:int(.195*w)]=cv2.GC_PR_FGD;m[top:int(.935*hh),int(.82*w):]=cv2.GC_PR_FGD
    m[int(.53*hh):int(.9*hh),:int(.12*w)]=cv2.GC_FGD;m[int(.53*hh):int(.9*hh),int(.87*w):]=cv2.GC_FGD
    s=cv2.resize(m,(w//3,hh//3),interpolation=cv2.INTER_NEAREST);cv2.grabCut(cv2.cvtColor(cv2.resize(im,(w//3,hh//3)),cv2.COLOR_RGB2BGR),s,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
    a=((s==1)|(s==3)).astype(np.uint8)*255;a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((5,5)));a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((15,15)));a=cv2.GaussianBlur(cv2.resize(a,(w,hh)),(0,0),2.2)
    far=im.copy();n=L;far[:,:L]=im[:,L:L+n][:,::-1];n=w-R;far[:,R:]=im[:,R-n:R][:,::-1];k=cv2.GaussianBlur(far,(0,0),7);far=k
    Image.fromarray(far).save('bg/_far.png');Image.fromarray(np.dstack([im,a])).save('bg/_near.png')
    x=im[int(.60*hh):int(.86*hh),int(.015*w):int(.115*w)];Image.fromarray(cv2.resize(np.rot90(x).copy(),(800,150))).save('bg/_ice.png')
if not os.path.exists('bg/_near.png') or 'b' in sys.argv[1:2]:build()
FAR,NEAR=surf(Image.open('bg/_far.png')),surf(Image.open('bg/_near.png'))
ice=Image.open('bg/_ice.png').convert('RGB');g=np.asarray(ice).astype(float).mean(2)/255;g=(g-g.min())/(np.ptp(g)+1e-6)
saw=Image.fromarray((np.array([150,104,60])+g[...,None]*np.array([92,86,72])).clip(0,255).astype(np.uint8))
TEX={'pure':surf(ice),'junk':surf(ice),'saw':surf(saw)}
SH=[True]
def layer(c,s,t,k,z):
    dx=k*26*math.sin(t*.55);c.save();c.translate(540+dx,960);q=1080/1620*z;c.scale(q,q);c.translate(-810,-1440);c.set_source_surface(s,0,0);c.paint();c.restore()
def slab(c,kind,x0,x1,y,hh=118):
    w=x1-x0;c.save();rr(c,x0,y,w,hh,10);c.clip();c.translate(x0,y);c.save();c.scale(max(1,w/800),hh/150);c.set_source_surface(TEX[kind],0,0);c.paint();c.restore()
    gr=C.LinearGradient(0,0,0,hh);gr.add_color_stop_rgba(0,1,1,1,.30);gr.add_color_stop_rgba(.35,1,1,1,0);gr.add_color_stop_rgba(1,.02,.08,.22,.55);c.set_source(gr);c.paint();c.restore()
    if kind=='saw':specks(c,x0+14,x1-24,y+10,hh-14,n=int(w/9))
    poly(c,[(x0,y+12),(x0+16,y-16),(x1-16,y-16),(x1,y+12)]);fs(c,h('f1fbff' if kind!='saw' else 'ecd0a2'),0)
    if kind=='junk':
        for f,g_,q,rot in((boot,.13,64,.2),(banana,.33,70,-.3),(fishb,.55,66,.15),(boot,.76,62,-.5),(banana,.9,66,.5)):f(c,x0+w*g_,y+q,.8,rot)
def scene(c,t,y=1010,kind='pure',tr=None,face=None,crack=0,snowy=True,water=1330,brk=None,wheelturn=None):
    SH[0]=brk is None;z=1.10+.03*math.sin(t*.4);layer(c,FAR,t,-1,z)
    if brk is None:slab(c,kind,150,930,y)
    else:
        for sg in(-1,1):
            c.save();px=150 if sg<0 else 930;c.translate(px,y);c.rotate(-sg*min(1.15,brk));c.translate(-px,-y);slab(c,kind,*((150,545) if sg<0 else (535,930)),y);c.restore()
    if crack:crackline(c,540,y,118,crack)
    layer(c,NEAR,t,.35,1.04)
    if snowy:snow(c,t,46)
    if tr is not None:M.truck(c,tr,y+2,.66,tr/50 if wheelturn is None else wheelturn,t,face or ('up','smile',(.6,.1)),shake=.6)
def lit(f,wd):
    def k(c,x,y,s=1,*a,**kw):
        if SH[0] and s>.01:
            c.save();c.translate(x+18*s,y+2);c.scale(wd*s,20*s);r=C.RadialGradient(0,0,.1,0,0,1);r.add_color_stop_rgba(0,.02,.07,.2,.55);r.add_color_stop_rgba(1,.02,.07,.2,0);c.set_source(r);c.arc(0,0,1,0,2*P);c.fill();c.restore()
        c.push_group();f(c,x,y,s,*a,**kw);c.set_operator(C.OPERATOR_ATOP);c.save();x0,y0=c.user_to_device(x,y-400*s) if 0 else (0,0)
        c.identity_matrix();q=C.LinearGradient(150,700,950,1450);q.add_color_stop_rgba(0,1,.96,.82,.20);q.add_color_stop_rgba(.45,1,1,1,0);q.add_color_stop_rgba(1,.03,.10,.32,.34);c.set_source(q);c.paint();c.restore();c.set_operator(C.OPERATOR_OVER);c.pop_group_to_source();c.paint()
    return k
M.scene,M.slab=scene,slab;M.truck=lit(M.truck,430);M.bolt=lit(M.bolt,110);M.egg2=lit(M.egg2,90)
_fs=M.fs
def fs2(c,col,lw=9,*a,**k):   # close-ups: real ice / sawdust texture instead of a flat colour
    kind={h('bfe9ff'):'pure',h('e3bd84'):'saw'}.get(tuple(col)) if lw==0 else None
    if not kind:return _fs(c,col,lw,*a,**k)
    c.save();c.clip();c.scale(2.4,12.8);c.set_source_surface(TEX[kind],-170,0);c.paint();c.restore();c.new_path()
    c.save();c.rectangle(0,0,W,H);c.set_source_rgba(1,1,1,.30);c.fill();c.restore()
M.fs=fs2
if __name__=='__main__':
    print({k:round(v,2) for k,v in C0.items()},E.T)
    m=sys.argv[1]
    if m=='t':E.sheet(M.draw,[float(x) for x in sys.argv[2:]],'sheet3d.png',cols=4);Image.open('sheet3d.png').save('sheet3d.jpg',quality=82)
    if m=='r':
        cuts=[(0,C0['mock']),(C0['first'],C0['ugly'])];wav=os.environ.get('WAV','ep10_mix.wav')
        p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p t3d_v.mp4'.split(),stdin=subprocess.PIPE)
        for a,b in cuts:
            for f in range(round(a*30),round(b*30)):p.stdin.write(E.frame(M.draw,f/30).tobytes())
        p.stdin.close();assert p.wait()==0
        x,sr=sf.read(wav);sf.write('t3d.wav',np.concatenate([x[int(round(a*30)/30*sr):int(round(b*30)/30*sr)] for a,b in cuts]),sr)
        subprocess.check_call('ffmpeg -y -v error -i t3d_v.mp4 -i t3d.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart test3d.mp4',shell=True);print('OK')
