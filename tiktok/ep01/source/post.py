import sys,os,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
from timeline import *
from multiprocessing import Pool
F='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'; W,H=1080,1920; A=2
ft=lambda s: ImageFont.truetype(F,s)
def sub(im,txt,big):
    f=ft(150 if big else 74); d=ImageDraw.Draw(im); y=1310 if not big else 1290
    lines=txt.split('\n'); lh=84
    for i,l in enumerate(lines):
        w=d.textlength(l,font=f); d.text(((W-w)/2,y+i*lh-(lh*(len(lines)-1))/2),l,font=f,fill=(255,238,40),stroke_width=9 if big else 6,stroke_fill=(0,0,0))
def banner(im,t):
    k=min(1,max(0,(t-8.98)/.16)); k=1-(1-k)**3
    if k<=0: return im
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov); y=1180; h=int(300*k)
    d.rectangle([0,y+150-h//2,W,y+150+h//2],fill=(8,10,16,205)); 
    for yy in(y+150-h//2,y+150+h//2): d.rectangle([0,yy-3,W,yy+3],fill=(214,168,52,255))
    if k>.9:
        dx=int((1-k)*600)
        def c(s,yy,f,col,sw=4): w=d.textlength(s,font=f); d.text(((W-w)/2+dx,yy),s,font=f,fill=col,stroke_width=sw,stroke_fill=(0,0,0,255))
        c('NOUVELLE MISSION',y+26,ft(50),(224,178,60,255)); c('Affronter le voisin du 3e',y+92,ft(76),(255,255,255,255),5)
        if t>=9.42:
            f=ft(46); items=[('X',(90,140,230),'Accepter'),('O',(220,80,80),'Pleurer')]; ws=[70+d.textlength(a[2],font=f) for a in items]; x=(W-sum(ws)-90)/2
            for (b,col,s),w in zip(items,ws):
                on=b=='O' and t>=9.62 and int(t*8)%2; d.ellipse([x,y+208,x+56,y+264],fill=col+(255,),outline=(255,255,255,255),width=3); bw=d.textlength(b,font=ft(38)); d.text((x+28-bw/2,y+214),b,font=ft(38),fill='white')
                d.text((x+72,y+208),s,font=f,fill=(255,230,60,255) if on else (255,255,255,255),stroke_width=3,stroke_fill=(0,0,0,255)); x+=w+90
    return Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB')
BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.5
def one(a):
    f,src,dst=a; t=f/FPS; im=Image.open(src).convert('RGB'); w,h=im.size
    x=np.asarray(im,float); lum=x.mean(-1,keepdims=True); x=lum+(x-lum)*1.10; x=np.clip(x/255,0,1)**.92; x=(x*.72+.28*x*x*(3-2*x))*255          # couleurs plus vives
    b=np.tile(BAY,(h//4+1,w//4+1))[:h,:w,None]; x=np.clip(np.round((x+b*7)/7)*7,0,255).astype('uint8')     # couleurs 15 bits tramees, comme la console
    im=Image.fromarray(x); gl=im.filter(ImageFilter.GaussianBlur(9)); im=Image.blend(im,Image.fromarray(np.maximum(np.asarray(im),(np.asarray(gl)*.92).astype('uint8'))),.18)
    im=im.resize((W,W*h//w),Image.BICUBIC); im=im.crop((0,(im.height-H)//2,W,(im.height-H)//2+H)); im=im.filter(ImageFilter.UnsharpMask(2.2,85,2))
    for a0,b0,s in SUBS:
        if a0<=t<b0: sub(im,s,s=='SI !')
    im=banner(im,t); im.save(dst)
if __name__=='__main__':
    s,d=sys.argv[1:3]; os.makedirs(d,exist_ok=True)
    fs=sorted(x for x in os.listdir(s) if x[0]=='0' or x[0]=='z' and 0 or x[:1] in '0123'); fs=[x for x in fs if x[:4].isdigit()]
    with Pool(int(os.environ.get('NP','2'))) as p: p.map(one,[(int(x[:4]),f'{s}/{x}',f'{d}/{x[:4]}.png') for x in fs])
