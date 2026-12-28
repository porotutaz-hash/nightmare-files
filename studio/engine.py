# Bolt vs Brick engine: characters, props, captions, sound. 1080x1920 @30
import json,math,os,subprocess,sys,numpy as np
try:import cairocffi as C
except(ImportError,OSError):import cairo as C   # pycairo: its Windows wheel includes the Cairo library
FONT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts','Anton-Regular.ttf')
if os.name=='nt':   # make Anton usable by Cairo in this process without installing it
    import ctypes;ctypes.windll.gdi32.AddFontResourceExW(FONT,0x10,0)
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1080,1920,30;GY=1330
INK=(.09,.09,.13);P=math.pi
def h(s):return tuple(int(s[i:i+2],16)/255 for i in(0,2,4))
YEL,RED,TEAL,STEEL,CREAM,ORG=map(h,('ffc928','d9503a','1fb5a8','6d7685','fff1d6','ff8a2b'))
cl=lambda x,a=0,b=1:max(a,min(b,x))
def ease(x):x=cl(x);return x*x*(3-2*x)
def out(x):x=cl(x);return 1-(1-x)**3
def back(x):x=cl(x);return 1+2.7*(x-1)**3+1.7*(x-1)**2
def lerp(a,b,t):return a+(b-a)*t
def fs(c,col,lw=9,ink=INK,keep=False):
    c.set_source_rgba(*(col if len(col)==4 else (*col,1)));c.fill_preserve()
    if lw:c.set_source_rgb(*ink);c.set_line_width(lw);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke_preserve()
    if not keep:c.new_path()
def rr(c,x,y,w,hh,r):
    r=min(r,w/2,hh/2);c.new_sub_path();c.arc(x+w-r,y+r,r,-P/2,0);c.arc(x+w-r,y+hh-r,r,0,P/2);c.arc(x+r,y+hh-r,r,P/2,P);c.arc(x+r,y+r,r,P,1.5*P);c.close_path()
def el(c,x,y,a,b):c.save();c.translate(x,y);c.scale(a,b);c.new_sub_path();c.arc(0,0,1,0,2*P);c.restore()
def poly(c,p):
    c.move_to(*p[0])
    for q in p[1:]:c.line_to(*q)
    c.close_path()
def line(c,p,col=INK,lw=9):
    c.move_to(*p[0])
    for q in p[1:]:c.line_to(*q)
    c.set_source_rgba(*(col if len(col)==4 else (*col,1)));c.set_line_width(lw);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
def text(c,s,x,y,size,col=(1,1,1),lw=14,font='Anton',al=.5,ink=INK):
    c.select_font_face(font);c.set_font_size(size);e=c.text_extents(s);c.move_to(x-e[4]*al,y);c.text_path(s)
    if lw:c.set_source_rgb(*ink);c.set_line_width(lw);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke_preserve()
    c.set_source_rgba(*(col if len(col)==4 else (*col,1)));c.fill()
class at:   # transform block
    def __init__(s,c,x=0,y=0,sx=1,sy=None,r=0):s.a=(c,x,y,sx,sy if sy is not None else sx,r)
    def __enter__(s):
        c,x,y,sx,sy,r=s.a;c.save();c.translate(x,y);c.rotate(r);c.scale(sx,sy)
    def __exit__(s,*a):s.a[0].restore()
# ---------- faces ----------
def eyes(c,x,y,d,r,look=(0,0),lid=0,mood='n',blink=False):
    for sg in(-1,1):
        cx=x+sg*d
        if blink:line(c,[(cx-r*.8,y),(cx+r*.8,y)],lw=8);continue
        el(c,cx,y,r,r*1.08);fs(c,(1,1,1),7)
        el(c,cx+look[0]*r*.4,y+look[1]*r*.4,r*.45,r*.5);fs(c,INK,0)
        el(c,cx+look[0]*r*.4-r*.15,y+look[1]*r*.4-r*.2,r*.14,r*.14);fs(c,(1,1,1),0)
        if mood=='mad':line(c,[(cx-sg*r*1.15,y-r*.75),(cx+sg*r*1.05,y-r*1.5)],lw=13)
        if mood=='sad':line(c,[(cx-sg*r*.9,y-r*1.6),(cx+sg*r*1.05,y-r*1.2)],lw=11)
        if mood=='up':line(c,[(cx-r*.9,y-r*1.55),(cx,y-r*1.8),(cx+r*.9,y-r*1.55)],lw=11)
def mouth(c,x,y,w,k,t=0):
    if k=='smile':c.move_to(x-w,y);c.curve_to(x-w*.5,y+w*.7,x+w*.5,y+w*.7,x+w,y);c.set_source_rgb(*INK);c.set_line_width(9);c.stroke()
    elif k=='flat':line(c,[(x-w*.7,y),(x+w*.7,y)])
    elif k=='smirk':c.move_to(x-w*.7,y+6);c.curve_to(x-w*.1,y+16,x+w*.5,y+4,x+w*.9,y-16);c.set_source_rgb(*INK);c.set_line_width(9);c.stroke()
    elif k=='laugh':
        o=.8+.25*math.sin(t*26);c.move_to(x-w,y-6);c.curve_to(x-w*.9,y+w*1.3*o,x+w*.9,y+w*1.3*o,x+w,y-6);c.close_path();fs(c,(.45,.08,.1),8)
        el(c,x,y+w*.62*o,w*.45,w*.2);fs(c,(.95,.45,.45),0)
    elif k=='o':el(c,x,y+8,w*.42,w*.55);fs(c,(.45,.08,.1),8)
    elif k=='sad':c.move_to(x-w*.8,y+12);c.curve_to(x-w*.4,y-18,x+w*.4,y-18,x+w*.8,y+12);c.set_source_rgb(*INK);c.set_line_width(9);c.stroke()
def limb(c,p,col,lw=26):line(c,p,INK,lw+13);line(c,p,col,lw)
def helmet(c,x,y,w,col=YEL):
    c.new_sub_path();c.arc(x,y,w*.46,P,2*P);c.close_path();fs(c,col)
    rr(c,x-w*.6,y-8,w*1.2,26,13);fs(c,col);rr(c,x-14,y-w*.5,28,w*.42,12);fs(c,col,7)
def shadow(c,x,w):el(c,x,GY+6,w,16);fs(c,(0,0,0,.18),0)
def brick(c,x,y,s=1,mood='mad',mo='smirk',arms=((-150,-90),(150,-90)),look=(0,0),t=0,blink=False,leg=0,tilt=0,sq=1):
    """feet at (x,y). arms = hand positions relative to the body centre"""
    with at(c,x,y,s,s,tilt):
        for sg in(-1,1):
            limb(c,[(sg*55,-80),(sg*(58+leg*sg*22),-14)],h('394458'),30);rr(c,sg*62+leg*22-38,-26,78,32,14);fs(c,h('5b3a29'),8)
        with at(c,0,-70,1/sq**.5,sq):
            for sg,a in zip((-1,1),arms):
                limb(c,[(sg*118,-120),((sg*118+a[0])/2+sg*24,(-120+a[1]-120)/2+34),(a[0],a[1]-120)],RED,26);el(c,a[0],a[1]-120,25,25);fs(c,CREAM,8)
            rr(c,-130,-235,260,235,20);fs(c,RED,10)
            c.save();rr(c,-125,-230,250,225,16);c.clip()
            for i,yy in enumerate((-175,-117,-59)):
                line(c,[(-130,yy),(130,yy)],h('a83a29'),6)
            for i,(a,b) in enumerate(((-235,-175),(-175,-117),(-117,-59),(-59,0))):
                for xx in((-60,70) if i%2 else (0,)):line(c,[(xx,a),(xx,b)],h('a83a29'),6)
            c.restore()
            eyes(c,0,-150,46,31,look,mood=mood,blink=blink);mouth(c,0,-78,46,mo,t);helmet(c,0,-222,205,ORG)
def bolt(c,x,y,s=1,mood='up',mo='smile',arms=((-120,-70),(120,-70)),look=(0,0),t=0,blink=False,leg=0,tilt=0,sq=1):
    B=h('9fd0ea')
    with at(c,x,y,s,s,tilt):
        for sg in(-1,1):
            limb(c,[(sg*26,-90),(sg*30+leg*22,-14)],h('394458'),24);rr(c,sg*34+leg*22-30,-24,62,30,14);fs(c,h('2b2f3a'),8)
        with at(c,0,-75,1/sq**.5,sq):
            for sg,a in zip((-1,1),arms):
                limb(c,[(sg*52,-120),((sg*52+a[0])/2+sg*20,(-120+a[1]-120)/2+30),(a[0],a[1]-120)],h('7fb8d6'),20);el(c,a[0],a[1]-120,21,21);fs(c,CREAM,8)
            rr(c,-58,-165,116,165,16);fs(c,h('7fb8d6'),10)
            for yy in(-122,-86,-50,-18):line(c,[(-54,yy+12),(54,yy-8)],h('4f8fb3'),9)
            poly(c,[(-105,-255),(-56,-338),(56,-338),(105,-255),(56,-172),(-56,-172)]);fs(c,B,10)
            eyes(c,0,-268,38,29,look,mood=mood,blink=blink);mouth(c,0,-212,36,mo,t);helmet(c,0,-325,150,YEL)
def egg(c,x,y,s=1,st='ok',t=0,look=(0,0),r=0):
    with at(c,x,y,s,s,r):
        if st=='yolk':
            c.move_to(-120,40);c.curve_to(-150,-30,-60,-70,0,-48);c.curve_to(70,-80,150,-20,118,42);c.curve_to(80,80,-80,80,-120,40);fs(c,(1,1,1),9)
            el(c,0,0,52,44);fs(c,h('ffb81c'),8);el(c,-16,-14,12,8);fs(c,(1,1,1,.8),0)
            for a in(-150,140):poly(c,[(a-40,60),(a-22,30),(a,52),(a+20,26),(a+40,60),(a,84)]);fs(c,CREAM,8)
            return
        c.move_to(0,-88);c.curve_to(44,-88,68,-20,68,18);c.curve_to(68,60,38,84,0,84);c.curve_to(-38,84,-68,60,-68,18);c.curve_to(-68,-20,-44,-88,0,-88);c.close_path();fs(c,CREAM,9)
        eyes(c,0,2,25,19,look,mood={'ok':'up','scared':'sad'}.get(st,'up'));mouth(c,0,42,20,{'ok':'smile','scared':'o'}[st],t)
# ---------- props ----------
def wheel(c,x,y,r,a):
    el(c,x,y,r,r);fs(c,h('2b2f3a'),9);el(c,x,y,r*.5,r*.5);fs(c,h('d7dce4'),7)
    for i in range(5):line(c,[(x,y),(x+r*.46*math.cos(a+i*1.2566),y+r*.46*math.sin(a+i*1.2566))],INK,6)
def star(c,x,y,r,n=10,col=YEL,a0=0,k=.55,lw=9):
    poly(c,[(x+(r if i%2==0 else r*k)*math.cos(a0+i*P/n),y+(r if i%2==0 else r*k)*math.sin(a0+i*P/n)) for i in range(2*n)]);fs(c,col,lw)
def puff(c,x,y,r,a=1,col=(1,1,1)):
    for dx,dy,k in((-.6,.1,.6),(.6,.1,.62),(0,-.3,.75),(-.2,.3,.6),(.3,.35,.5)):el(c,x+dx*r,y+dy*r,r*k,r*k);fs(c,(*col,a),0)
def bg(c,sky=('6ec6f5','c9edff'),t=0,scroll=0,ground='5fbf5a',road=True):
    g=C.LinearGradient(0,0,0,GY);g.add_color_stop_rgb(0,*h(sky[0]));g.add_color_stop_rgb(1,*h(sky[1]));c.set_source(g);c.rectangle(-400,-400,W+800,H+800);c.fill()
    el(c,850,330,95,95);fs(c,h('fff0a8'),0)
    for i,(x,y,s) in enumerate(((120,300,1),(640,480,.8),(1130,250,1.1),(1500,430,.9))):
        X=(x+t*9-scroll*.15)%1900-300
        for dx,dy,r in((-70,0,48),(0,-28,66),(72,0,50),(0,14,56)):el(c,X+dx*s,y+dy*s,r*s,r*.8*s);fs(c,(1,1,1,.92),0)
    for i in range(6):el(c,(i*420-scroll*.4)%2520-500,GY+20,330,190+40*(i%2));fs(c,h('8ed67f' if i%2 else '7dcb72'),0)
    c.rectangle(-400,GY,W+800,H);c.set_source_rgb(*h(ground));c.fill()
    if road:
        c.rectangle(-400,GY-6,W+800,150);c.set_source_rgb(*h('4a4f5c'));c.fill();line(c,[(-400,GY-6),(W+400,GY-6)],INK,9);line(c,[(-400,GY+146),(W+400,GY+146)],INK,9)
        for i in range(12):c.rectangle((i*200-scroll)%2400-500,GY+62,105,14);c.set_source_rgb(*h('f5e6a8'));c.fill()
def rays(c,x,y,cols=('ffd84d','ffc21f'),t=0,n=16):
    c.set_source_rgb(*h(cols[0]));c.paint();c.set_source_rgb(*h(cols[1]))
    for i in range(n):
        a=t*.25+i*2*P/n;c.move_to(x,y);c.line_to(x+2600*math.cos(a),y+2600*math.sin(a));c.line_to(x+2600*math.cos(a+P/n),y+2600*math.sin(a+P/n));c.close_path();c.fill()
def pop(c,s,x,y,size,t,t0,col=YEL,r=-.08,lw=22,hold=9):
    if t0<=t<t0+hold:
        with at(c,x,y,max(.01,back((t-t0)/.18)),None,r):text(c,s,0,size*.36,size,col,lw)
# ---------- timing, captions, render ----------
class Ep:
    def __init__(s,name):
        d=json.load(open(f'{name}_t.json'));s.name=name;s.T=d['T'];s.segs=d['segs'];s.F=ImageFont.truetype(FONT,92);s.caps=[];s.cache={}
        for g in s.segs:
            w=g['text'].split();k=[len(x)+1.5+(3.5 if x[-1] in'.,!?' else 0) for x in w];tot=sum(k)-(3.5 if w[-1][-1] in'.,!?' else 0);t=g['start'];b=[]
            for i,(x,q) in enumerate(zip(w,k)):
                e=t+(g['end']-g['start'])*q/tot;b.append((x,t));
                if len(b)==3 or x[-1] in'.,!?' or i==len(w)-1:s.caps.append((b,b[0][1],e+(.12 if i==len(w)-1 else 0)));b=[]
                t=e
    def st(s,i):return next(g['start'] for g in s.segs if g['id']==i)
    def en(s,i):return next(g['end'] for g in s.segs if g['id']==i)
    def word(s,i,frag):   # start time of a word inside a line
        a=s.st(i)
        for b,x,y in s.caps:
            for w,t in b:
                if t>=a-.01 and w.lower().startswith(frag.lower()):return t
    def cap(s,t):
        for n,(b,a,e) in enumerate(s.caps):
            if a<=t<e:
                j=max(i for i,(w,x) in enumerate(b) if x<=t)
                if(n,j) not in s.cache:
                    im=Image.new('RGBA',(W,190),(0,0,0,0));d=ImageDraw.Draw(im);tx=[w.strip('.,').upper() for w,_ in b];ww=[d.textlength(x,font=s.F) for x in tx];x0=(W-sum(ww)-24*(len(tx)-1))/2
                    for i,x in enumerate(tx):d.text((x0,14),x,font=s.F,fill=(255,214,51,255) if i==j else (255,255,255,255),stroke_width=11,stroke_fill=(20,20,30,255));x0+=ww[i]+24
                    s.cache[n,j]=im
                return s.cache[n,j]
    def frame(s,draw,t):
        su=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(su);draw(c,t);a=np.frombuffer(su.get_data(),np.uint8).reshape(H,W,4)[:,:,[2,1,0]].copy()
        q=s.cap(t)
        if q is not None:
            y=1500;r=a[y:y+190].astype(np.uint16);o=np.asarray(q);al=o[:,:,3:].astype(np.uint16);a[y:y+190]=((r*(255-al)+o[:,:,:3].astype(np.uint16)*al)//255).astype(np.uint8)
        return a
    def sheet(s,draw,ts,fn,cols=6):
        fr=[Image.fromarray(s.frame(draw,t)).resize((360,640)) for t in ts];im=Image.new('RGB',(360*cols,640*math.ceil(len(fr)/cols)))
        for i,f in enumerate(fr):im.paste(f,(i%cols*360,i//cols*640))
        im.save(fn)
    def part(s,a):
        draw,i,f0,f1=a;tmp=f'{s.name}_p{i}.tmp.mp4'
        p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset veryfast -crf 17 -threads 1 -pix_fmt yuv420p {tmp}'.split(),stdin=subprocess.PIPE)
        for f in range(f0,f1):p.stdin.write(s.frame(draw,f/FPS).tobytes())
        p.stdin.close();assert p.wait()==0;os.replace(tmp,f'{s.name}_p{i}.mp4')
    def render(s,draw,wav,outp,n=8):
        from multiprocessing import Pool
        N=round(s.T*FPS);cut=[N*i//n for i in range(n+1)]
        with Pool(2) as p:p.map(s.part,[(draw,i,cut[i],cut[i+1]) for i in range(n)],chunksize=1)
        open(f'{s.name}.txt','w').write(''.join(f"file '{s.name}_p{i}.mp4'\n" for i in range(n)))
        subprocess.check_call(f'ffmpeg -y -v error -f concat -i {s.name}.txt -i {wav} -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart tmp_{s.name}.mp4',shell=True);os.replace(f'tmp_{s.name}.mp4',outp)
# ---------- sound ----------
SR=48000
class Snd:
    def __init__(s,T,seed=1):s.N=int(T*SR);s.x=np.zeros(s.N);s.r=np.random.default_rng(seed)
    def f(s,x,b,k='band'):
        from scipy.signal import butter,sosfilt
        return sosfilt(butter(2,b,k,fs=SR,output='sos'),x)
    def add(s,t,a,g=1):
        i=int(t*SR);
        if i<0:a=a[-i:];i=0
        e=min(s.N,i+len(a));s.x[i:e]+=a[:max(0,e-i)]*g
    def q(s,d):return np.arange(int(d*SR))/SR
    def n(s,d):return s.r.normal(0,1,int(d*SR))
    def boom(s,t,g=1):
        q=s.q(1.1);s.add(t,np.tanh(2*np.sin(2*P*(48*q+1.6*(1-np.exp(-q*22)))*1)*np.exp(-q*5))+s.f(s.n(1.1),[200,5000])*np.exp(-q*11)*1.3,g)
    def clang(s,t,g=1,k=1):
        q=s.q(1.3);s.add(t,sum(np.sin(2*P*fr*k*q)*np.exp(-q*d) for fr,d in((523,4),(1187,5),(1630,7),(2371,9),(3120,12)))*.3+s.f(s.n(1.3),[2000,9000])*np.exp(-q*60)*.7,g)
    def crunch(s,t,d=.7,g=1):
        for i in range(int(d*34)):
            q=s.q(.05);s.add(t+s.r.random()**1.3*d,s.f(s.n(.05),[700+s.r.random()*900,5000])*np.exp(-q*70),g*(.4+.6*s.r.random()))
    def whoosh(s,t,d=.6,g=1):q=s.q(d)/d;s.add(t,s.f(s.n(d),[300,2600])*np.sin(P*q**1.7)**2,g)
    def popp(s,t,g=1,f=520):q=s.q(.12);s.add(t,np.sin(2*P*(f*q+900*q*q*2))*np.exp(-q*32),g)
    def splat(s,t,g=1):q=s.q(.35);s.add(t,s.f(s.n(.35),[250,1800])*np.exp(-q*15)*1.4+np.sin(2*P*(260*q-240*q*q))*np.exp(-q*16)*.6,g)
    def ding(s,t,g=1):q=s.q(.9);s.add(t,(np.sin(2*P*1318*q)+.5*np.sin(2*P*1976*q))*np.exp(-q*6),g*.5)
    def motor(s,t,d,g=1,f0=70,f1=190):
        q=s.q(d);ph=2*P*np.cumsum(np.linspace(f0,f1,len(q)))/SR;s.add(t,s.f(np.sign(np.sin(ph))*.5+np.sin(ph*.5)+s.n(d)*.15,900,'low')*np.minimum(1,q*8)*np.minimum(1,(d-q)*40),g*.5)
    def music(s,bpm=124,g=.12,quiet=()):
        b=60/bpm;roots=[0,0,5,7];y=np.zeros(s.N);k=0;t=0
        def nt(m):return 110*2**(m/12)
        while t<s.N/SR:
            r=roots[(k//8)%4];st=k%8;q=s.q(.22)
            def put(a,gg):
                i=int(t*SR);e=min(s.N,i+len(a));y[i:e]+=a[:e-i]*gg
            if st%2==0:put(np.sin(2*P*nt(r)*q)*np.exp(-q*9),.9)
            put(np.sin(2*P*nt(r+[24,28,31,28,36,31,28,31][st])*q)*np.exp(-q*22),.38)
            if st in(2,6):z=s.q(.12);put(s.f(s.n(.12),[1800,8000])*np.exp(-z*40),.35)
            if st in(0,4):z=s.q(.18);put(np.sin(2*P*(52*z+2*(1-np.exp(-z*30))))*np.exp(-z*16),1)
            t+=b/2;k+=1
        for a,e in quiet:y[int(a*SR):int(e*SR)]*=.12
        s.mus=y*g
    def mix(s,voice,fn,fx=.5):
        import soundfile as sf
        from scipy.signal import resample_poly
        v,_=sf.read(voice);v=resample_poly(v,2,1)[:s.N];v=np.pad(v,(0,s.N-len(v)));e=np.convolve(np.abs(v[::480]),np.ones(12)/12,'same');duck=1-.55*np.clip(np.repeat(e,480)[:s.N]*9,0,1);duck=np.pad(duck,(0,s.N-len(duck)),mode='edge')
        x=np.tanh((v*1.05+s.x*fx*(.55+.45*duck)+s.mus*duck)*1.15);sf.write(fn,np.stack([x,x],1)/np.abs(x).max()*.93,SR)
