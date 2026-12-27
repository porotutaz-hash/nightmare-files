import sys,engine
from engine import *
import soundfile as sf
E=Ep('ep05');S,N=E.st,E.en
E.caps=[];WT={}
for g in E.segs:
    w=g['text'].split();ts=list(g['words'])
    WT[g['id']]=list(zip(w,ts))
    if 'hundred' in w:
        k=w.index('two');w[k:k+4]=['267'];del ts[k+1:k+4]
    b=[]
    for i,(x,t0) in enumerate(zip(w,ts)):
        b.append((x,t0))
        if (len(b)>=3 and x.lower() not in('or','a')) or x[-1] in'.!?' or (x[-1]==',' and len(b)>1) or i==len(w)-1:
            e=ts[i+1] if i<len(w)-1 else g['end']+.12;E.caps.append((b,b[0][1],e));b=[]
def W_(i,n):return WT[i][n][1]
V,_=sf.read('ep05_voice.wav')
ENV=np.array([np.sqrt((V[i*1600:(i+1)*1600]**2).mean()) if (i+1)*1600<=len(V) else 0 for i in range(int(E.T*30)+2)])
def talk(t):return cl(ENV[min(len(ENV)-1,int(t*30))]*5.5)
_m=engine.mouth
def mouth2(c,x,y,w,k,t=0):
    if isinstance(k,tuple):
        o=k[1]
        if o<.12:_m(c,x,y,w,k[0],t);return
        el(c,x,y+6,w*(.55+.2*o),w*(.14+.62*o));fs(c,(.45,.08,.1),8)
        if o>.4:el(c,x,y+6+w*.3*o,w*.35,w*.2*o);fs(c,(.95,.45,.45),0)
    else:_m(c,x,y,w,k,t)
engine.mouth=mouth2
def mix(a,b,k):return tuple(p+(q-p)*k for p,q in zip(h(a),h(b)))
def jolt(t,t0,a=34):
    u=t-t0;return (0,0) if u<0 or u>.7 else (a*math.exp(-u*6)*math.sin(u*75),a*.7*math.exp(-u*6)*math.cos(u*62))
def arrow(c,x,y,s=1,col=YEL):poly(c,[(x-150*s,y-26*s),(x-60*s,y-26*s),(x-60*s,y-62*s),(x+10*s,y),(x-60*s,y+62*s),(x-60*s,y+26*s),(x-150*s,y+26*s)]);fs(c,col,11)
def confetti(c,t,t0,n=46):
    r=np.random.default_rng(6);u=t-t0
    if u<0:return
    for i in range(n):
        x=r.random()*W+60*math.sin(t*3+i);y=-150-r.random()*900+u*(900+r.random()*500);
        with at(c,x,y,1,math.cos(t*9+i),t*4+i):rr(c,-14,-9,28,18,3);fs(c,h(('ffc928','ff5a45','3fd0c3','6aa8ff','ffffff')[i%5]),0)
def card(c,x,y,k,L_,col,sub,s=1,r=0):
    if k>0:
        with at(c,x,y,k*s,None,r):rr(c,-190,-190,380,380,60);fs(c,h(col),18);text(c,L_,0,92,300,(1,1,1),0);text(c,sub,0,166,58,(1,1,1),0)
def load(n,g=1):
    x,r=sf.read(f'sfx/{n}.wav');x=x if x.ndim==1 else x.mean(1);x=x/np.abs(x).max()
    return x*g
SR=48000
SKY=('6ec6f5','c9edff')
def shake(t,k=1):return k*(34*math.sin(t*31)+16*math.sin(t*47+1))
def home(c,x,y,s=1,shear=0,crack=0,eg='ok',t=0,look=(0,0),r=0,door=True):
    """Brick's proper house, base centre at (x,y); 520 wide, 610 high"""
    with at(c,x,y,s,s,r):
        c.save();c.transform(C.Matrix(1,0,-shear/400,1,0,0))
        rr(c,120,-600,70,150,6);fs(c,h('b34a38'),11);rr(c,108,-618,94,34,8);fs(c,h('8a94a5'),10)
        rr(c,-240,-400,480,400,8);fs(c,h('d9705a'),13)
        c.save();rr(c,-234,-394,468,388,4);c.clip()
        for i in range(8):
            yy=-50*i;line(c,[(-240,yy-50),(240,yy-50)],h('b34a38'),6)
            for q in range(-4,5):xx=q*96+(48 if i%2 else 0);line(c,[(xx,yy),(xx,yy-50)],h('b34a38'),6)
        c.restore()
        poly(c,[(-300,-385),(0,-560),(300,-385)]);fs(c,h('4f5f86'),14)
        for q in(-1,1):line(c,[(q*190,-405),(0,-516)],h('6d7fae'),9)
        rr(c,-190,-205,110,200,10);fs(c,h('7a4a2c'),11);el(c,-104,-100,9,9);fs(c,YEL,5)
        rr(c,-20,-300,210,190,14);fs(c,h('cdeffb'),13)
        c.save();rr(c,-20,-300,210,190,14);c.clip()
        if eg:egg(c,85,-178+(6*math.sin(t*20) if eg=='scared' else 5*math.sin(t*4)),1.05,eg,t,look)
        c.restore();rr(c,-20,-300,210,190,14);fs(c,(1,1,1,0),13);rr(c,-36,-116,242,26,8);fs(c,CREAM,9)
        if crack>0:
            for pts in(((-240,-330),(-170,-300),(-195,-250),(-90,-225),(-110,-160)),((240,-60),(170,-75),(150,-40),(60,-70),(30,-20)),((-40,-400),(-60,-350),(-20,-330),(-45,-300)),((240,-250),(215,-220),(232,-180),(200,-150))):
                m=cl(crack)*(len(pts)-1);p=[pts[0]]
                for i in range(1,len(pts)):
                    f=cl(m-i+1)
                    if f>0:p.append((lerp(pts[i-1][0],pts[i][0],f),lerp(pts[i-1][1],pts[i][1],f)))
                if len(p)>1:line(c,p,INK,15)
        c.restore()
def soil(c,y,dx=0,lay=True,grass='5fbf5a'):
    """cut-away ground, shifted sideways by dx"""
    c.save();c.translate(dx,0)
    c.rectangle(-500,y,2100,1500);fs(c,h('9a6a45'),0)
    if lay:
        c.rectangle(-500,y+230,2100,1500);fs(c,h('7f5439'),0);c.rectangle(-500,y+480,2100,1500);fs(c,h('66432f'),0)
        r=np.random.default_rng(8)
        for i in range(26):el(c,-400+r.random()*1900,y+90+r.random()*560,18+r.random()*24,13+r.random()*12);fs(c,h(('b98a63','5a3a28','c9a07a')[i%3]),6)
    c.rectangle(-500,y,2100,46);fs(c,h(grass),0);line(c,[(-500,y),(1600,y)],INK,11)
    for i in range(30):line(c,[(-460+i*70,y),(-450+i*70,y-20)],h('3f9146'),8)
    c.restore()
def sky(c,t,cols=SKY,clouds=True):
    g=C.LinearGradient(0,0,0,1400);g.add_color_stop_rgb(0,*h(cols[0]));g.add_color_stop_rgb(1,*h(cols[1]));c.set_source(g);c.paint()
    if clouds:
        el(c,890,330,95,95);fs(c,h('fff0a8'),0)
        for i in range(4):puff(c,(i*370+t*14)%1500-200,420+120*(i%2),85,.9)
def hills(c,dx=0,y=1330):
    for i in range(7):el(c,(i*330-dx)%2310-500,y+30,270,180+50*(i%2));fs(c,h('8ed67f' if i%2 else '7dcb72'),0)
def ball(c,x,y,r,a=0):
    el(c,x,y,r,r);fs(c,h('c3cad4'),9);el(c,x-r*.3,y-r*.35,r*.25,r*.18);fs(c,(1,1,1,.9),0);line(c,[(x+r*.55*math.cos(a),y+r*.55*math.sin(a)),(x+r*.8*math.cos(a),y+r*.8*math.sin(a))],INK,7)
def slab(c,x,y,w,hh=44,col='9aa3b2'):rr(c,x-w/2,y,w,hh,8);fs(c,h(col),11)
RB=330 # bowl radius of curvature (px)
def bowl(c,x,y,w,s=1):
    """steel dish, lowest inner point at (x,y)"""
    e=lambda u:RB*s-math.sqrt((RB*s)**2-u*u)
    p=[(x+u,y-e(u)) for u in np.linspace(-w,w,17)]
    poly(c,p+[(x+w+24*s,p[-1][1]),(x+w+24*s,y+42*s),(x-w-24*s,y+42*s),(x-w-24*s,p[0][1])]);fs(c,h('8fa0b8'),11);line(c,p,h('eef3f8'),7)
def rise(d,s=1):return RB*s-math.sqrt((RB*s)**2-d*d)
def tornado(c,x,y,s,t):
    for i in range(13):
        f=i/12;w=(28+230*f**1.3)*s;yy=y-880*s*f;xx=x+math.sin(t*7+f*5)*46*s*(.4+f)
        el(c,xx,yy,w,34*s+22*s*f);fs(c,mix('6d7486','a4adbf',(i%2)*.7+.1),9)
        a=t*13+i;el(c,xx+w*.6*math.cos(a),yy+8*s,w*.22,9*s);fs(c,(1,1,1,.55),0)
    for i in range(9):
        a=t*6+i*.7;q=(i*.13+t*.35)%1
        with at(c,x+(120+260*q)*s*math.cos(a),y-(60+780*q)*s,s,s,t*8+i):rr(c,-26,-13,52,26,4);fs(c,h(('d9705a','8a5a3c','7dbb5a')[i%3]),7)
def wave(c,y,t,k=1,col='2f86d6',x1=1200):
    p=[(-60,H+60)]
    for i in range(41):x=-60+(x1+60)*i/40;p.append((x,y+math.sin(x*.012+t*5)*34*k+math.sin(x*.027-t*7)*14*k))
    p.append((x1,H+60));poly(c,p);fs(c,h(col),12)
def crewquake(c,t):
    j=shake(t,.7);c.translate(j,abs(j)*.25)
F=lambda i,n:W_(i,n)-.05
JMP=F('quake',1);STAY=F('quake',5);CRK=F('quake',13);FALLT=CRK+.42
MOV=F('balls',10);NOT=F('balls',13);ONB=F('balls',7)
CUT=[('hook',0),('lay',S('k1')-.06),('diag',S('quake')-.08),('rubble',S('k2')-.12),('idea',S('b1')-.08),('put',S('balls')-.06),('iso',S('balls')+2.12),('roll',S('k3')-.12),('leave',S('wind')-.08),('dish',S('b2')-.08),('swing',S('bowl')-.06),('sfo',S('real')-.1),('proud',S('k4')-.1),('vote',S('vote')-.1)]
def gshift(t,t0):   # diagram: ground jumps, then keeps rocking
    u=t-t0
    return 0 if u<0 else 95*math.sin(cl(u/.12)*P/2)*math.cos(max(0,u-.12)*7.5)
def draw(c,t):
    j=max(i for i,(a,b) in enumerate(CUT) if b<=t);n,a=CUT[j];b=CUT[j+1][1] if j+1<len(CUT) else E.T;u=t-a;p=u/(b-a);tk=talk(t);bl=(t%2.6)<.1
    if n=='hook':
        c.save();sh=shake(t);z=1.08+.12*p;c.translate(540,1000);c.scale(z,z);c.translate(-540+sh*.4,-1000+8*math.sin(t*40))
        sky(c,t,('f0a35c','ffe0ae'));hills(c);soil(c,1330,sh)
        g=ease((t-.25)/.8);poly(c,[(40+sh,1325),(80+sh+40*g,1325),(40+sh+30*g,1500),(90+sh,1700),(20+sh,1510)]);fs(c,h('2a1a18'),10)
        home(c,560+sh,1332,1.12,shear=-sh*2.6,crack=.55*ease((t-.5)/1.4),eg='scared',t=t,look=(math.sin(t*9)*.8,0))
        for i in range(8):
            q=(t*1.5+i*.31)%1;x=330+i*70
            with at(c,x+sh,760+q*560,1,1,q*9+i):rr(c,-17,-10,34,20,3);fs(c,h('d9705a'),7)
        for q in(-1,1):puff(c,560+q*360,1330,80+20*math.sin(t*13+q),.8,h('e4cfb2'))
        c.restore();pop(c,'EARTHQUAKE!',540,300,190,t,.06,YEL,r=-.04+.02*math.sin(t*37))
    elif n=='lay':
        sky(c,t);hills(c);soil(c,1330,0);k=out(u/2.5);nb=int(k*40)
        for i in range(nb+1):
            r_,q=divmod(i,5);x=500+q*112+(0 if r_%2 else 34);y=1330-(r_+1)*58;f=1 if i<nb else ease((k*40)%1);y0=lerp(200,y,f)
            rr(c,x-54,y0,106,54,6);fs(c,h('d9705a' if (i*7)%3 else 'c9604a'),8)
        q=abs(math.sin(t*11));brick(c,250,1345,1.35,'mad' if t<W_('k1',1) else 'up',('smile',tk) if tk>.12 else 'smirk',((-150,-30),(165,-60-120*q)),(.8,-.1),t,bl)
        with at(c,250+1.35*165,1345-1.35*(190+60+120*q),1.3,1.3,.4-.8*q):poly(c,[(-10,-10),(80,-34),(80,14)]);fs(c,h('c3cad4'),8);rr(c,-60,-20,54,20,8);fs(c,h('8a5a3c'),7)
        pop(c,'BRICKS!',560,330,210,t,F('k1',1),h('ff8a72'),r=-.05,hold=F('k1',2)-F('k1',1));pop(c,'LOTS OF BRICKS!',540,330,150,t,F('k1',2),YEL,r=-.03)
    elif n=='diag':
        g=gshift(t,JMP);lag=gshift(t-.16,JMP);jj=jolt(t,JMP,26);fl=ease((t-FALLT)/.35)
        c.save();z=1+.08*p;c.translate(540+jj[0]*.4,1000+jj[1]);c.scale(z,z);c.translate(-540,-1000)
        sky(c,t);hills(c);soil(c,1290,g)
        if fl<1:home(c,540+g,1292,1.05*(1),shear=(lag-g)*(1.1+.6*(t>STAY))-160*fl,crack=ease((t-CRK)/.3),eg='scared' if t>JMP else 'ok',t=t,look=(-cl(g/60,-1,1),0))
        if fl>0:
            r=np.random.default_rng(2)
            for i in range(24):
                v=t-FALLT;x=540+(r.random()-.5)*460;y=min(1290-r.random()*110,850+r.random()*250+1700*v*v);
                with at(c,x+(x-540)*v*.8,y,1,1,v*5*(r.random()-.5)):rr(c,-46,-25,92,50,5);fs(c,h('d9705a' if i%3 else '4f5f86'),9)
            for q in(-1,0,1):puff(c,540+q*250,1230,190*fl,.9,h('e4cfb2'))
        c.restore()
        if t>JMP:
            sg=1 if math.cos(max(0,t-JMP-.12)*7.5)>0 else -1
            with at(c,540+g,1420,sg*1.5,1.5):arrow(c,50,0,.72)
        pop(c,'GROUND MOVES',540,270,150,t,JMP,YEL,r=-.03,hold=STAY-JMP)
        pop(c,'HEAVY HOUSE STAYS',540,270,122,t,STAY,(1,1,1),r=.02,hold=CRK-STAY)
        pop(c,'CRACK!',540,300,250,t,CRK,h('ff6a52'),r=-.07)
    elif n=='rubble':
        sky(c,t,('f0a35c','ffe0ae'));hills(c);soil(c,1330)
        r=np.random.default_rng(5)
        for i in range(44):
            f=i/44;x=700+(r.random()-.5)*600*(1-f*.75);y=1310-f*270
            with at(c,x,y,1,1,(r.random()-.5)*1.4):rr(c,-52,-28,104,56,6);fs(c,h(('d9705a','c9604a','e0806a','4f5f86')[i%4 if i%7==0 else i%3]),9)
        egg(c,700,985-40*abs(math.sin(t*7)),1.0,'ok',t,(-.6,.2));helmet(c,700,935-40*abs(math.sin(t*7)),130,YEL)
        for i in range(3):puff(c,520+i*190,1300-60*u,70+30*u,.55-.2*u,h('e4cfb2'))
        brick(c,265,1345,1.4,'sad',('o',max(.2,tk)),((-130,-230+16*math.sin(t*20)),(130,-230-16*math.sin(t*20))),(.6,.1),t,sq=1-.05*math.sin(t*18))
        for i in range(4):
            q=(t*1.8+i*.25)%1;x=265+(-1 if i%2 else 1)*(70+130*q);y=1110-90*q+260*q*q;el(c,x,y,12,17);fs(c,h('8fd9f5'),6)
    elif n=='idea':
        rays(c,540,1000,('7ee0d2','66d3c4'),t*2);sl=ease((t-F('b1',4)-.1)/.35);dx=150*math.sin((t-F('b1',4))*7)*sl
        slab(c,540+dx,1330,640,46)
        for q in(-200,0,200):ball(c,540+dx*.5+q,1420,44,dx/60)
        rr(c,-20,1464,W+40,60,8);fs(c,h('6d7685'),14);c.rectangle(-20,1524,W+40,500);fs(c,h('4f5766'),0)
        bolt(c,540-dx*.15+dx,1332,1.95,'up',('smile',tk) if tk>.12 else 'smile',((-150,-90-60*sl),(130,-150-70*abs(math.sin(t*8)))),(.2,-.2),t,bl,tilt=-dx/900)
        pop(c,'LET IT SLIDE!',540,300,190,t,F('b1',4),YEL,r=-.04)
    elif n in('put','iso'):
        g=0 if t<MOV else 130*math.sin((t-MOV)*8.5)*ease((t-MOV)/.12);hx=g*.05
        c.save();z=lerp(1.0,1.07,cl(p));c.translate(540,1000);c.scale(z,z);c.translate(-540,-1000)
        sky(c,t);hills(c,g*.2);soil(c,1340,g);slab(c,540+g,1300,760,52,'8a93a3')
        dr=0 if n=='iso' else (1-ease((t-ONB)/.3))*330
        for q in(-190,0,190):ball(c,540+q+(g+hx)/2,1262-(0 if n=='iso' else (1-back((u-.2-(q+190)*.0012)/.3))*900),38,(hx-g)/76)
        slab(c,540+hx,1180-dr,600,44);home(c,540+hx,1182-dr,1.0,shear=hx*.2,eg='ok',t=t,look=(0,-.3))
        c.restore()
        if n=='put':
            k=ease((u-.1)/.3);bolt(c,lerp(-200,150,k),1345,1.05,'up','smile',((-100,-40),(140,-160-40*math.sin(t*12))),(.8,-.3),t)
            pop(c,'STEEL BALLS',540,270,170,t,F('balls',6),(1,1,1),r=-.03)
        if t>MOV:
            sg=1 if math.cos((t-MOV)*8.5)>0 else -1
            with at(c,540+g,1428,sg*1.5,1.5):arrow(c,50,0,.68)
        pop(c,'GROUND: MOVES',540,230,140,t,MOV,YEL,r=-.02)
        pop(c,"HOUSE: NOPE",540,400,140,t,NOT,h('8ff0c4'),r=.02)
    elif n=='roll':
        sky(c,t);dx=900*max(0,u-1.0)**1.5*.45+40*u;hills(c,0);soil(c,1330)
        slab(c,690,1290,1300,46,'8a93a3');X=700+dx
        for q in(-170,0,170):ball(c,X+q-dx*.3,1256,34,dx/40)
        slab(c,X,1182,540,40);home(c,X,1184,.92,shear=-20,eg='ok' if u<1.1 else 'scared',t=t,look=(-.8,0),r=.02*math.sin(t*6))
        for i in range(9):
            y=500+i*85;x=(t*1500+i*377)%1700-400;line(c,[(x,y),(x+240,y-8)],(1,1,1,.75),9)
        far=t>W_('k3',2)-.05
        brick(c,225,1345,1.45,'sad' if far else 'n',('o',max(.15,tk)),((-140,-60),(185,-110 if far else -10)),(.9,-.1),t,bl)
        pop(c,'UH...',400,330,190,t,S('k3'),(1,1,1),r=-.05,hold=W_('k3',2)-S('k3')-.05)
    elif n=='leave':
        sc=1500*u;sky(c,t);sl=.13
        hills(c,sc*.3,1250);c.save();c.translate(540,1330);c.rotate(sl);c.translate(-540,-1330)
        soil(c,1330,0,False);c.rectangle(-600,1376,2400,1400);fs(c,h('9a6a45'),0)
        for i in range(5):
            x=(i*520-sc)%2600-600;rr(c,x-13,1180,26,150,4);fs(c,h('8a5a3c'),9);el(c,x,1130,85,100);fs(c,h('4fae58'),11)
        X=640+50*math.sin(t*2);b_=10*abs(math.sin(t*15))
        for q in(-170,0,170):ball(c,X+q,1294,34,t*22)
        slab(c,X,1218-b_,540,42);home(c,X,1220-b_,.95,shear=36,eg='scared' if t<F('wind',8) else 'ok',t=t,look=(.8,0),r=-.03+.02*math.sin(t*11))
        run=t*19;brick(c,165+20*math.sin(t*4),1330-22*abs(math.sin(run)),1.0,'mad','o',((-150,-120+50*math.sin(run)),(165,-130-20*math.sin(run))),(.9,0),t,leg=2*math.sin(run),tilt=.12)
        c.restore()
        for i in range(12):
            y=150+i*105;x=(t*2300+i*431)%1900-500;line(c,[(x,y),(x+330,y+30)],(1,1,1,.6),9)
        pop(c,'NEW PROBLEM',540,270,170,t,S('wind'),h('ff8a72'),r=-.03,hold=F('wind',2)-S('wind'));pop(c,'BYE, HOUSE!',540,270,190,t,F('wind',8),YEL,r=-.05)
    elif n=='dish':
        rays(c,540,1000,('ffd84d','ffc21f'),t*2);q=u*6;d=170*math.cos(q)*math.exp(-u*.9)
        s=1.5;bowl(c,690,1290,250,s);RR=RB*s-62;th=math.asin(cl(d/RR,-1,1));ball(c,690+RR*math.sin(th),1290-RB*s+RR*math.cos(th),62,d/62)
        rr(c,-20,1352,W+40,50,8);fs(c,h('8a5a3c'),13);c.rectangle(-20,1402,W+40,600);fs(c,h('6b4630'),0)
        bolt(c,205,1356,1.5,'up',('smile',tk) if tk>.12 else 'laugh',((-110,-180-30*abs(math.sin(t*10))),(160,-110)),(.8,.2),t,bl)
        pop(c,'BOWLS!',540,330,250,t,S('b2')+1.05,(1,1,1),r=-.05)
    elif n=='swing':
        up=F('bowl',3);pull=F('bowl',8);mid=F('bowl',14)
        if t<up:d=0
        elif t<pull:d=120*ease((t-up)/.7)
        elif t<mid:d=120*math.cos(ease((t-pull)/(mid-pull))*P/2)
        else:d=26*math.sin((t-mid)*9)*math.exp(-(t-mid)*3)*-1
        zoom=1.0+.05*p;c.save();c.translate(540,1000);c.scale(zoom,zoom);c.translate(-540,-1000);sky(c,t);hills(c,0,1300);soil(c,1330)
        yb=1300;R_=rise(d)
        for q in(-185,185):bowl(c,540+q,yb,150)
        for q in(-185,185):
            RR=RB-36;th=math.asin(cl(d/RR,-1,1));ball(c,540+q+RR*math.sin(th),yb-RB+RR*math.cos(th),36,d/36)
        top=yb-72-R_;slab(c,540+d,top-40,620,40);home(c,540+d,top-38,.98,eg='ok',t=t,look=(cl(d/80,-1,1),0))
        c.restore()
        if t>=pull and t<mid+.1:
            k=back((t-pull)/.2);yy=560+30*math.sin(t*9)
            with at(c,960,900,k,k,P/2):arrow(c,60,0,1.5,h('8ff0c4'))
        pop(c,'UP THE SIDE',540,270,170,t,F('bowl',6),(1,1,1),r=-.03,hold=pull-F('bowl',6));pop(c,'GRAVITY',540,270,210,t,pull,h('8ff0c4'),r=.02,hold=mid-pull);pop(c,'BACK HOME!',540,270,190,t,mid,YEL,r=-.03)
    elif n=='sfo':
        g=0;q2=F('real',5);nb=F('real',10);qk=t>nb;gx=60*math.sin(t*9)*ease((t-nb)/.2);z=lerp(1.0,1.1,p)
        c.save();c.translate(540,1000);c.scale(z,z);c.translate(-540,-1000);sky(c,t,('5cb8ee','e3f5ff'))
        px=-300+u*330;py=640-u*70
        with at(c,px,py,1.1,1.1,-.16):
            poly(c,[(-190,-8),(-235,-88),(-190,-88),(-140,-20)]);fs(c,h('ff5a45'),10);rr(c,-200,-34,390,68,34);fs(c,(1,1,1),11)
            for i in range(7):rr(c,-120+i*36,-14,18,20,5);fs(c,h('6aa8ff'),0)
            poly(c,[(-30,12),(50,12),(-50,100),(-92,100)]);fs(c,h('c3cad4'),10)
        for i in range(5):el(c,i*280-20,1160,220,130+30*(i%2));fs(c,h('9cc7a4' if i%2 else '86b892'),0)
        soil(c,1330,gx,True,'9aa3b2')
        hx=gx*.12
        rr(c,60+hx,960,960,230,8);fs(c,h('bfe6f7'),12)
        for i in range(1,10):line(c,[(60+hx+i*96,962),(60+hx+i*96,1188)],h('5d7f95'),7)
        line(c,[(62+hx,1075),(1018+hx,1075)],h('5d7f95'),7)
        c.move_to(-10+hx,930);c.curve_to(180+hx,850,330+hx,800,540+hx,800);c.curve_to(750+hx,800,900+hx,850,1090+hx,930);c.curve_to(900+hx,905,720+hx,880,540+hx,880);c.curve_to(360+hx,880,180+hx,905,-10+hx,930);c.close_path();fs(c,(1,1,1),13)
        for i in range(4):x=190+hx+i*234;line(c,[(x,885),(x,1185)],INK,30);line(c,[(x,885),(x,1185)],(1,1,1),16)
        slab(c,540+hx,1186,1010,40)
        hot=ease((t-F('real',7))/.3)
        for i in range(6):
            x=115+i*170
            with at(c,x+gx,1318,.36,.36):bowl(c,0,0,150)
            if hot>0:
                el(c,x+gx,1275,82,82);c.set_source_rgba(*YEL,.55*hot*(.7+.3*math.sin(t*9+i)));c.fill()
                with at(c,x+gx,1318,.36,.36):bowl(c,0,0,150)
            rr(c,x+hx-15,1226,30,62,8);fs(c,h('6d7685'),9);el(c,x+hx*.5+gx*.5,1296,20,18);fs(c,h('eef3f8'),8)
        c.restore()
        pop(c,'REAL AIRPORT',540,250,160,t,F('real',2),(1,1,1),r=-.03,hold=nb-F('real',2))
        if t>=nb:
            v=int(267*ease((t-nb)/.7));pop(c,str(v),540,260,290,t,nb,YEL,r=0)
    elif n=='proud':
        dk=ease((t-F('k4',4))/.8);sky(c,t,('6ec6f5','c9edff'),dk<.3)
        if dk>0:
            g=C.LinearGradient(0,0,0,1400);g.add_color_stop_rgba(0,*h('39406b'),dk);g.add_color_stop_rgba(1,*h('8d86ad'),dk*.9);c.set_source(g);c.paint()
            for i in range(6):puff(c,i*230-60,330-170*(1-dk)+40*(i%2),170,dk*.9,h('4a4f78'))
        hills(c);soil(c,1330);slab(c,760,1285,560,42);home(c,760,1287,.86,eg='ok' if dk<.5 else 'scared',t=t,look=(-.3,-.9 if dk>.4 else 0))
        brick(c,290,1348,1.6,'up' if dk<.8 else 'n',('laugh' if tk<.12 else ('smile',tk)) if dk<.85 else 'flat',((-150,-60),(150,-60)),(.1,0 if dk<.7 else -.9),t,tilt=-.05+.03*math.sin(t*16)*(dk<.8))
        if dk>.75 and math.sin(t*23)>.2:c.set_source_rgba(1,1,1,.35);c.paint()
    elif n=='vote':
        ta,tb=F('vote',4),F('vote',8);ka=ease((t-ta)/.4);kb=ease((t-tb)/.4)
        sky(c,t,('39406b','8d86ad'),False)
        for i in range(6):puff(c,(i*230+t*50)%1400-160,230+50*(i%2),170,.9,h('4a4f78'))
        hills(c,0,1330);soil(c,1330);s=8*math.sin(t*22)*(t>ta)
        if kb>0:tornado(c,lerp(1350,860,kb),1330,.98,t)
        slab(c,540+s,1287,440,42);home(c,540+s,1289,.72,eg='scared',t=t,look=(-.9 if t<tb else .9,0),r=.02*math.sin(t*9))
        if ka>0:
            c.save();c.rectangle(-60,0,60+lerp(0,470,ka)+30*math.sin(t*3),1338);c.clip();wave(c,1120,t,1.6,'3c97e0');wave(c,1210,t+2,1.4,'2f86d6');wave(c,1310,t+4,1.2,'2470b8');c.restore()
            for i in range(6):el(c,lerp(0,470,ka)+30*math.sin(t*3)-20+26*math.sin(i*2+t*6),1120+i*38,30,24);fs(c,(1,1,1,.95),7)
        brick(c,250,1350 if t<ta else 1350,.0001)
        card(c,270,560,back((t-ta)/.22) if t>ta else 0,'A','2f86d6','FLOOD',1.02,-.04+.02*math.sin(t*6));card(c,810,560,back((t-tb)/.22) if t>tb else 0,'B','ff6247','TORNADO',1.02,.04+.02*math.sin(t*6+1))
        if t<ta:pop(c,"WHAT'S NEXT?",540,480,190,t,S('vote'),YEL,r=-.04)
        if t>N('vote')+.05:pop(c,'COMMENT A OR B',540,830,130,t,N('vote')+.05,(1,1,1),r=0)
def sound():
    s=Snd(E.T,7);beat=np.zeros(s.N);t=0;n=0;st=60/126/2
    def put(t,a,g):
        i=int(t*SR);e=min(s.N,i+len(a))
        if e>i:beat[i:e]+=a[:e-i]*g
    while t<E.T:
        dark=t<S('k1')-.1 or t>S('vote')-.1;r=([0,0,-4,-2] if dark else [0,5,-3,7])[(n//16)%4];sc=[0,3,7,12,7,3,8,7] if dark else [0,4,7,12,16,12,7,4]
        z=s.q(.3)
        if n%2==0:put(t,np.sin(2*P*58*2**(r/12)*z)*np.exp(-z*8)+.35*np.sin(2*P*116*2**(r/12)*z)*np.exp(-z*10),.9)
        if n%4==2:put(t,s.f(s.n(.12),[1500,7000])*np.exp(-s.q(.12)*38),.3)
        z=s.q(.2);put(t,np.sin(2*P*233*2**((r+sc[n%8])/12)*z)*np.exp(-z*18),.32)
        z=s.q(.05);put(t,s.f(s.n(.05),[5000,12000])*np.exp(-z*90),.2 if n%2 else .1);t+=st;n+=1
    g=np.ones(s.N)
    for a,b in((CRK-.05,S('b1')-.1),(F('k4',4),S('vote')-.1)):g[int(a*SR):int(b*SR)]=.12
    s.mus=beat*.17*g
    def snd(n,t,g=1,d=None,f0=0):
        x=load(n)[int(f0*SR):];x=x[:int(d*SR)] if d else x;k=min(len(x),2400);x=x.copy();x[-k:]*=np.linspace(1,0,k);s.add(t,x,g)
    def rumble(t,d,g):
        q=s.q(d);s.add(t,(s.f(s.n(d),[30,140])*2.2+s.f(s.n(d),[200,700])*.35)*(.75+.25*np.sin(2*P*5*q))*np.minimum(1,q*12)*np.minimum(1,(d-q)*5),g)
    rumble(0,S('k1'),1.1);s.boom(0,1.1);s.crunch(.3,1.6,.6)
    for i in range(14):s.popp(S('k1')+.1+i*.2,.35,330+25*(i%4))
    s.boom(JMP,1.1);rumble(JMP,CRK-JMP,.8);s.crunch(CRK,.5,1.4);s.boom(CRK,1);s.crunch(FALLT,.8,1.6);s.boom(FALLT+.1,1.4)
    s.whoosh(S('b1')-.1,.4,.6);s.whoosh(F('b1',4),.5,.9);s.ding(S('b1'),.6)
    for q in range(3):s.clang(S('balls')+.35+q*.12,.3,1.6)
    s.boom(ONB+.28,.8);s.popp(ONB+.28,.6);rumble(MOV,S('k3')-MOV-.1,.75);s.ding(NOT,.8)
    snd('vent',S('k3')-.1,.9);snd('vent',S('wind')-.1,1.1,3.2);rumble(S('wind'),3.1,.35)
    for i in range(3):s.clang(S('k3')+1.2+i*.28,.16,1.4)
    s.clang(S('b2')+.1,.4,1.2);s.clang(S('b2')+.62,.3,1.3);s.ding(S('b2')+1.05,.7)
    s.whoosh(F('bowl',3),.7,.7);s.whoosh(F('bowl',8),.8,.8);s.ding(F('bowl',14),.9);s.popp(F('bowl',14),.6)
    s.whoosh(S('real')-.1,1.3,.6);s.popp(F('real',2),.5);nb=F('real',10);rumble(nb,2.3,.35)
    for i in range(12):s.popp(nb+i*.06,.4,500+50*i)
    s.ding(nb+.72,.9);snd('tonnerre',F('k4',4)+.2,1.0,2.6)
    s.boom(S('vote')-.05,.7);s.whoosh(F('vote',4)-.1,.6,1.1);snd('plouf',F('vote',4),.9);s.whoosh(F('vote',8)-.1,.7,1.2);snd('vent',F('vote',8)-.1,1,2.2);s.ding(N('vote')+.05,.6)
    v=np.pad(V,(0,max(0,s.N-len(V))))[:s.N];e=np.convolve(np.abs(v[::480]),np.ones(14)/14,'same');du=1-.6*np.clip(np.repeat(e,480)[:s.N]*9,0,1);du=np.pad(du,(0,s.N-len(du)),mode='edge')
    x=np.tanh((v*1.15+s.x*.42*(.5+.5*du)+s.mus*du)*1.1);sf.write('ep05_mix.wav',np.stack([x,x],1)/np.abs(x).max()*.9,SR)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='t':
        ts=[float(x) for x in sys.argv[2:]]
        if not ts:
            for i,(n,a) in enumerate(CUT):
                b=CUT[i+1][1] if i+1<len(CUT) else E.T;k=4 if b-a>3 else 2 if b-a<1.9 else 3;ts+=[a+(b-a)*(q+.6)/k for q in range(k)]
        E.sheet(draw,ts,'sheet.jpg',cols=9)
    if m in'sr':sound()
    if m=='r':E.render(draw,'ep05_mix.wav','ep05.mp4')
