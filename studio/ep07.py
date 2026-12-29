import sys,engine
from engine import *
import soundfile as sf
E=Ep('ep07');S,N=E.st,E.en
E.caps=[];WT={}
for g in E.segs:
    w=g['text'].split();ts=list(g['words'])
    WT[g['id']]=list(zip(w,ts))
    if 'Taipei' in w:
        k=w.index('oh')-1;w[k:k+3]=['101'];del ts[k+1:k+3]
        k=w.index('Six');w[k:k+3]=['660'];del ts[k+1:k+3]
    b=[]
    for i,(x,t0) in enumerate(zip(w,ts)):
        b.append((x,t0))
        if (len(b)>=3 and x.lower() not in('or','a')) or sum(len(z)+1 for z,_ in b)+(len(w[i+1]) if i<len(w)-1 else 0)>19 or x[-1] in'.!?' or (x[-1]==',' and len(b)>1) or i==len(w)-1:
            e=ts[i+1] if i<len(w)-1 else g['end']+.12;E.caps.append((b,b[0][1],e));b=[]
def W_(i,n):return WT[i][n][1]
V,_=sf.read('ep07_voice.wav')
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
def sky(c,t,cols=SKY,clouds=True):
    g=C.LinearGradient(0,0,0,1400);g.add_color_stop_rgb(0,*h(cols[0]));g.add_color_stop_rgb(1,*h(cols[1]));c.set_source(g);c.paint()
    if clouds:
        el(c,890,330,95,95);fs(c,h('fff0a8'),0)
        for i in range(4):puff(c,(i*370+t*14)%1500-200,420+120*(i%2),85,.9)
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
def hills(c,dx=0,y=1330):
    for i in range(7):el(c,(i*330-dx)%2310-500,y+30,270,180+50*(i%2));fs(c,h('8ed67f' if i%2 else '7dcb72'),0)
F=lambda i,n:W_(i,n)-.05
GOLD='f0b429'
CUT=[('cold',0),('rise',S('want')-.08),('stack',S('k1')-.06),('wind',S('wind')-.08),('sick',S('k2')-.06),('idea',S('b1')-.07),('shock',S('k3')-.07),('lag',S('lag')-.1),('real',S('real')-.15),('relax',S('k4')-.1)]
C0=dict(CUT);DRP=S('lag')+.35;SMALL=F('lag',15);LEAN=F('k4',2)
# ---- two-body simulation: tower top x + hanging ball y, ball released at DRP ----
WN=4.6
def _sim():
    dt=1/600;x,vx=165.,0.;y,vy=165.,0.;X=[];Y=[];mu=.05;f=.95;z=.13
    for i in range(int(8/dt)):
        r=y-x;dr=vy-vx;q=(WN*f)**2*r+2*z*WN*f*dr
        ax=-WN*WN*x+mu*q;ay=-q;vx+=ax*dt;vy+=ay*dt;x+=vx*dt;y+=vy*dt
        if i%20==0:X.append(x);Y.append(y)
    return X,Y
SX,SY=_sim()
def sim(t):
    i=cl((t-C0['lag'])*30,0,len(SX)-2);k=int(i);f=i-k;return lerp(SX[k],SX[k+1],f),lerp(SY[k],SY[k+1],f)
def tower(c,x,y,w,hh,n,bend,t,ball=None,eggst='ok',col='d9705a',lean=0,cut=0,egg_f=None,shaft=True):
    """n floors of height hh, top displaced by `bend`; cut=number of open floors under the roof. returns roof pose"""
    Ht=n*hh
    def pos(k):
        f=k/n;return x+bend*f**1.7+lean*k*hh,y-k*hh*(1-.5*lean*lean),math.atan((bend*1.7*f**.7/Ht if k else 0)+lean)
    for k in range(n):
        X,Y,r=pos(k);X2,Y2,r2=pos(k+1);ww=w*(1-.18*k/n)
        with at(c,(X+X2)/2,Y,1,1,(r+r2)/2):
            op=k>=n-cut-1 and k<n-1 and cut
            rr(c,-ww/2,-hh-3,ww,hh+5,4);fs(c,h('3a3f5c') if op else h(col),10)
            if op:
                c.rectangle(-ww/2+12,-hh-6,ww-24,hh+12);fs(c,h('3a3f5c'),0)
            else:
                for q in(-1,0,1):
                    xx=q*ww*.29;rr(c,xx-ww*.1,-hh*.78,ww*.2,hh*.56,5);fs(c,h('ffe08a') if (k*7+q*3)%5 else h('bfe6f7'),6)
            if k==egg_f:rr(c,-ww*.3,-hh*.95,ww*.6,hh*.86,8);fs(c,h('cdeffb'),8);egg(c,0,-hh*.42,hh*.0052,eggst,t,(cl(bend/90,-1,1),0))
    X,Y,r=pos(n)
    ww=w*.86
    with at(c,X,Y,1,1,r):rr(c,-ww/2-16,-26,ww+32,34,6);fs(c,h('8a93a3'),10)
    if ball is not None:
        ax,ay,_=pos(n-.8);L_=hh*(cut-.55);bx=cl(X+ball,X-w*.25,X+w*.25);by=ay+L_
        R_=min(w*.2,hh*.95)
        for q in(-1,1):line(c,[(ax+q*w*.16,ay),(bx+q*R_*.5,by-R_*.6)],INK,11);line(c,[(ax+q*w*.16,ay),(bx+q*R_*.5,by-R_*.6)],h('c3cad4'),5)
        gold(c,bx,by,R_)
        return X,Y-26*math.cos(r),r,bx,by
    return X,Y-26*math.cos(r),r
def gold(c,x,y,R):
    el(c,x,y,R,R);fs(c,h(GOLD),max(6,R*.09));c.save();el(c,x,y,R*.96,R*.96);c.clip()
    for q in(-.55,-.2,.15,.5):line(c,[(x-R,y+q*R),(x+R,y+q*R)],h('c98a14'),max(3,R*.05))
    c.restore();el(c,x-R*.35,y-R*.4,R*.22,R*.14);fs(c,(1,1,1,.85),0)
def gust(c,t,k=1,sp=1700):
    for i in range(13):
        y=150+i*95+30*math.sin(i*3);l=200+90*(i%3);X=(t*sp*(1+.2*(i%3))+i*371)%2100-650
        c.move_to(X,y);c.curve_to(X+l*.4,y-24,X+l*.7,y+22,X+l,y);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgba(1,1,1,.7*k);c.set_line_width(9);c.stroke()
def leaf(c,t):
    for i in range(7):
        x=(t*(1100+i*90)+i*410)%1700-300;y=300+i*140+70*math.sin(t*6+i)
        with at(c,x,y,1,1,t*7+i):el(c,0,0,18,9);fs(c,h('b8c46a'),5)
def city(c,dx=0,y=1330,col=('a9c9dd','8fb6cf')):
    r=np.random.default_rng(3)
    for lay in(0,1):
        for i in range(12):
            w=90+r.random()*70;hh=140+r.random()*(260-90*lay);x=i*120-140-dx*(1+lay)*.5;c.rectangle(x,y-hh,w,hh);fs(c,h(col[lay]),0)
            for q in range(int(hh//46)):c.rectangle(x+16,y-hh+18+q*46,w-32,14);c.set_source_rgba(1,1,1,.28);c.fill()
def sinkbase(c,x,y,w,t):pass
def draw(c,t):
    j=max(i for i,(a,b) in enumerate(CUT) if b<=t);n,a=CUT[j];b=CUT[j+1][1] if j+1<len(CUT) else E.T;u=t-a;p=u/(b-a);tk=talk(t);bl=(t%2.6)<.1
    if n=='cold':
        q=.16*math.sin((t+.35)*4.6);sky(c,t,('6f8fb8','cfdcea'));city(c,0,1330,('9db4c9','86a0b8'))
        c.rectangle(-20,1330,1200,700);fs(c,h('5fbf5a'),0);line(c,[(-20,1330),(1100,1330)],INK,11);c.rectangle(-20,1420,1200,700);fs(c,h('9a6a45'),0)
        bd=235*math.sin((t+.35)*4.6);X,Y,r=tower(c,540,1332,300,62,11,bd,t,egg_f=7,eggst='scared')
        with at(c,X,Y,1,1,r):brick(c,0,0,1.15,'sad',('o',.8),((-170,-190+20*math.sin(t*19)),(170,-190-20*math.sin(t*19))),(cl(-bd/150,-1,1),.5),t)
        gust(c,t,.9,2300);leaf(c,t)
        pop(c,'HELP!',850,1120,190,t,0,YEL,r=-.08,hold=1.6)
    elif n=='rise':
        k=out(u/1.5);nf=3+int(k*17);z=lerp(1.25,.86,k);fr=(3+k*17)%1
        c.save();c.translate(540,1330);c.scale(z,z);c.translate(-540,-1330);sky(c,t);city(c);c.rectangle(-500,1330,2200,900);fs(c,h('5fbf5a'),0);line(c,[(-500,1330),(1700,1330)],INK,11)
        c.rectangle(-500,1420,2200,900);fs(c,h('9a6a45'),0)
        sh=5*math.sin(t*50)
        X,Y,r=tower(c,540+sh,1332,250,46,nf,10*math.sin(t*20)*k,t,egg_f=2)
        brick(c,X,Y-14-30*abs(math.sin(t*13)),.72,'up','laugh',((-150,-210),(150,-210)),(0,.4),t)
        for q in(-1,1):puff(c,540+q*(170+30*math.sin(t*15)),1325,70,.85,h('e4cfb2'))
        c.restore()
        m=int(lerp(30,900,k));pop(c,f'{m} M',850,1130,110,t,a,(1,1,1),r=.05)
        pop(c,'TALLEST EVER',540,170,150,t,F('want',4),YEL,r=-.03)
    elif n=='stack':
        cy=(t*620)%1500;sky(c,t,('3f9fe0','bfe8ff'),False)
        for i in range(6):puff(c,(i*330)%1200-40,((i*410+t*760)%2300)-200,130+30*(i%2),.92)
        w=560
        off=(t*300)%130
        for i in range(-1,8):
            y=1120+i*130+off;rr(c,540-w/2,y,w,134,6);fs(c,h('d9705a'),13)
            for q in(-1,0,1):rr(c,540+q*170-48,y+30,96,76,8);fs(c,h('ffe08a') if (i+q)%3 else h('bfe6f7'),9)
        rr(c,540-w/2-30,1112,w+60,44,8);fs(c,h('8a93a3'),13)
        s_=abs(math.sin(t*8));brick(c,540,1118-34*s_,1.7,'up',('laugh' if tk<.12 else ('smile',tk)),((-160,-170-60*s_),(160,-170-60*s_)),(0,-.6),t,sq=1-.06*(1-s_))
        pop(c,'TALLER!',540,300,240,t,S('k1'),YEL,r=-.05,hold=F('k1',1)-S('k1'));pop(c,'TALLER!!',540,300,270,t,F('k1',1),h('ff8a72'),r=.04,hold=F('k1',2)-F('k1',1));pop(c,'PERFECT!',540,300,240,t,F('k1',3),(1,1,1),r=-.03)
    elif n=='wind':
        st=F('wind',4);am=ease((t-st)/.5)*lerp(110,215,cl((t-st)/4));bd=am*(math.sin((t-st)*WN-1.2)*.92+.25) if t>st else 0
        sky(c,t,('6f8fb8','cfdcea'));city(c,0,1330,('9db4c9','86a0b8'));c.rectangle(-20,1330,1200,700);fs(c,h('5fbf5a'),0);line(c,[(-20,1330),(1100,1330)],INK,11);c.rectangle(-20,1420,1200,700);fs(c,h('9a6a45'),0)
        X,Y,r=tower(c,520,1332,220,46,16,bd,t,egg_f=11,eggst='scared' if t>st+.6 else 'ok')
        brick(c,X,Y,.66,'up' if t<st+.4 else 'sad','smile' if t<st+.4 else 'o',((-150,-60),(150,-60)) if t<st+.4 else ((-160,-190),(160,-190)),(cl(-bd/100,-1,1),0),t,tilt=r*1.0)
        if t>F('wind',2):gust(c,t,ease((t-F('wind',2))/.4));leaf(c,t)
        pop(c,'WIND',540,170,240,t,F('wind',2),(1,1,1),r=-.04,hold=F('wind',9)-F('wind',2));pop(c,'IT BENDS',540,170,200,t,F('wind',11),YEL,r=.03,hold=F('wind',13)-F('wind',11));pop(c,'SWINGS BACK',540,170,180,t,F('wind',13),YEL,r=-.03,hold=F('wind',15)-F('wind',13));pop(c,'AGAIN',540,170,230,t,F('wind',15),h('ff8a72'),r=.05,hold=F('wind',17)-F('wind',15));pop(c,'AND AGAIN',540,170,230,t,F('wind',17),h('ff6a52'),r=-.05)
    elif n=='sick':
        q=.24*math.sin(t*WN);c.save();c.translate(540,1500);c.rotate(q);c.translate(-540,-1500);sky(c,t,('6f8fb8','cfdcea'));
        rr(c,150,1300,780,800,8);fs(c,h('d9705a'),14);rr(c,110,1290,860,54,8);fs(c,h('8a93a3'),13)
        for i in(-1,0,1):rr(c,540+i*230-65,1400,130,110,10);fs(c,h('ffe08a'),10)
        egg(c,800,1225,.85,'scared',t,(math.sin(t*WN),0))
        brick(c,430,1294,1.75,'sad',('sad' if tk<.12 else ('o',tk)),((-58,-10),(150,-70)),(.8*math.cos(t*7),.8*math.sin(t*7)),t,sq=1-.05*math.sin(t*9));c.restore();gust(c,t,.8)
        pop(c,'NOT FEELING GOOD',540,250,128,t,F('k2',1),h('b7e08a'),r=.05*math.sin(t*5))
    elif n=='idea':
        rays(c,540,1000,('7ee0d2','66d3c4'),t*2);k=back((t-F('b1',2)-.05)/.35);sw=.16*math.sin(t*4.5)
        if t>F('b1',2):
            bx=740+300*math.sin(sw);by=lerp(-300,900,k)
            for q in(-1,1):line(c,[(740+q*70,-50),(bx+q*70,by-130)],INK,20);line(c,[(740+q*70,-50),(bx+q*70,by-130)],h('c3cad4'),9)
            gold(c,bx,by,230)
        rr(c,-20,1364,W+40,50,8);fs(c,h('8a93a3'),13);c.rectangle(-20,1414,W+40,600);fs(c,h('6d7685'),0)
        bolt(c,250,1370,1.55,'up',('smile',tk) if tk>.12 else 'laugh',((-120,-190-40*abs(math.sin(t*11))),(150,-170)),(.8,-.4),t,bl)
        pop(c,'GIANT BALL!',540,300,190,t,F('b1',3),(1,1,1),r=-.04)
    elif n=='shock':
        c.rectangle(0,0,W,H);fs(c,h('3a3f5c'),0)
        for i in range(8):line(c,[(0,i*170+60),(W,i*170+60)],h('474d6e'),8)
        for q in(120,960):rr(c,q-45,-30,90,1400,6);fs(c,h('565d82'),12)
        rr(c,-20,1330,W+40,70,8);fs(c,h('8a93a3'),14);c.rectangle(-20,1400,W+40,600);fs(c,h('b5503f'),0)
        for i in(0,1,2):rr(c,130+i*300,1440,220,140,10);fs(c,h('ffe08a'),11)
        k=ease(u/.5);sw=26*math.sin(t*3);by=lerp(-250,760,k)
        for q in(-1,1):line(c,[(720+q*80,-50),(720+sw+q*80,by-140)],INK,20);line(c,[(720+q*80,-50),(720+sw+q*80,by-140)],h('c3cad4'),9)
        gold(c,720+sw,by,260)
        m=t>F('k3',3);brick(c,290,1334,1.5,'sad' if not m else 'mad',('o',max(.25,tk)),((-150,-210),(150,-210)) if not m else ((-120,-60),(190,-150-30*math.sin(t*20))),(.8,-.6),t,bl)
        pop(c,'IN MY TOWER?!',540,250,165,t,F('k3',3),h('ff8a72'),r=-.04)
    elif n=='lag':
        x_,y_=sim(t);k=ease((t-F('lag',15)+.1)/.5);sky(c,t,('6f8fb8','cfdcea') if k<.5 else ('6ec6f5','c9edff'));city(c,0,1330);c.rectangle(-20,1330,1200,700);fs(c,h('5fbf5a'),0);line(c,[(-20,1330),(1100,1330)],INK,11);c.rectangle(-20,1420,1200,700);fs(c,h('9a6a45'),0)
        X,Y,r,bx,by=tower(c,540,1332,330,54,13,x_,t,ball=(y_-x_)*.45,cut=5,egg_f=5,eggst='scared' if t<SMALL else 'ok')
        brick(c,X,Y,.7,'sad' if t<F('lag',12) else 'up','o' if t<F('lag',12) else 'smile',((-150,-60),(150,-60)) if t>F('lag',12) else ((-160,-190),(160,-190)),(0,.7),t,tilt=r)
        gust(c,t,.65)
        if F('lag',1)<t<F('lag',14)+.5:
            d=SX[min(len(SX)-1,int((t-C0['lag'])*30)+1)]-x_
            if abs(d)>1.2:
                with at(c,X+(290 if d>0 else -290),Y+160,1 if d>0 else -1,1):arrow(c,40,0,.9,YEL)
            if t>F('lag',7) and abs(y_-x_)>14:
                sg=1 if y_>x_ else -1
                with at(c,bx+sg*250,by,sg,1):arrow(c,40,0,.8,h('8ff0c4'))
        # shrinking swing trace
        if t>F('lag',2):
            c.save();rr(c,60,1405,960,86,20);fs(c,(.1,.12,.2,.85),0);i1=int((t-C0['lag'])*30);pts=[(80+920*i/170,1448-SX[i]*.21) for i in range(0,min(i1,170))]
            if len(pts)>1:line(c,pts,YEL if t<SMALL else h('8ff0c4'),9)
            c.restore()
        pop(c,'TOWER SWINGS',540,180,140,t,F('lag',2),YEL,r=-.02,hold=F('lag',7)-F('lag',2));pop(c,'BALL LAGS',540,180,170,t,F('lag',8),h('8ff0c4'),r=.02,hold=F('lag',12)-F('lag',8));pop(c,'PULLS IT BACK',540,180,150,t,F('lag',12),h('8ff0c4'),r=-.02,hold=SMALL-F('lag',12));pop(c,'SMALLER...',540,180,170,t,F('lag',18),(1,1,1),r=.02)
    elif n=='real':
        z=lerp(1,1.12,p);c.save();c.translate(540,900);c.scale(z,z);c.translate(-540,-900);sky(c,t,('ff9d6c','ffe3b0'));c.translate(0,150);city(c,u*12,1330,('c98f86','a8737a'));c.rectangle(-200,1330,1500,900);fs(c,h('4d8f63'),0);line(c,[(-200,1330),(1300,1330)],INK,11)
        rr(c,330,1180,420,156,8);fs(c,h('4f8f8a'),12)
        sw=5*math.sin(t*3)
        for i in range(7):
            y=1180-i*112;w=250;f=sw*(i/7)**1.6
            poly(c,[(540-w*.42+f,y),(540-w*.56+f,y-104),(540+w*.56+f,y-104),(540+w*.42+f,y)]);op=i==6;fs(c,h('24394a') if op else h('5fa8a0'),11)
            if not op:
                for q in(-2,-1,0,1,2):rr(c,540+q*42-13+f,y-80,26,56,3);fs(c,h('d8f4ee'),0)
        f=sw;rr(c,540-60+f,300,120,96,6);fs(c,h('4f8f8a'),11);poly(c,[(540-22+f,300),(540+22+f,300),(540+f,130)]);fs(c,h('8fd0c6'),10)
        hot=ease((t-F('real',8))/.3);bx=540+f-9*math.sin(t*3)
        if hot>0:el(c,540+f,455,120+10*math.sin(t*8),120+10*math.sin(t*8));c.set_source_rgba(*YEL,.4*hot);c.fill()
        for q in(-1,1):line(c,[(540+q*36+f,404),(bx+q*18,440)],INK,7)
        gold(c,bx,462,40);c.restore()
        if t>F('real',6):
            k=back((t-F('real',6))/.25)
            with at(c,835,930,k):   # magnifier with the ball
                el(c,0,0,200,200);fs(c,h('24394a'),18);c.save();el(c,0,0,190,190);c.clip()
                sx=16*math.sin(t*3)
                for q in(-1,1):line(c,[(q*70,-200),(q*50+sx,-70)],h('c3cad4'),10)
                gold(c,sx,30,120);c.restore();egg(c,-105,120,.55,'ok',t,(.6,-.6))
            line(c,[(640,680),(725,775)],INK,14)
        pop(c,'TAIPEI 101',540,170,180,t,S('real')+.1,(1,1,1),r=-.04,hold=F('real',8)-S('real')-.1)
        if t>F('real',8):v=int(660*ease((t-F('real',8))/.6));pop(c,f'{v} TONS',540,170,200,t,F('real',8),YEL,r=0)
    elif n=='relax':
        q=ease((t-LEAN)/1.6)*.17;c.save();c.translate(540,1500);c.rotate(q);c.translate(-540,-1500);sky(c,t);rr(c,150,1300,780,900,8);fs(c,h('d9705a'),14);rr(c,110,1290,860,54,8);fs(c,h('8a93a3'),13)
        for i in(-1,0,1):rr(c,540+i*230-65,1400,130,110,10);fs(c,h('ffe08a'),10)
        sl=ease((t-LEAN-.2)/1.5)*140
        with at(c,760+sl,1185,1,1,.4*sl/140*3):rr(c,-38,-55,76,105,10);fs(c,(1,1,1),10);c.new_sub_path();c.arc(48,-5,24,-P/2,P/2);c.set_source_rgb(*INK);c.set_line_width(12);c.stroke()
        rr(c,690,1238,250,20,6);fs(c,h('8a5a3c'),9);line(c,[(720,1258),(720,1292)],INK,14);line(c,[(910,1258),(910,1292)],INK,14)
        w_=t>LEAN;brick(c,390,1294,1.7,'up' if not w_ else 'sad',('smile',tk) if tk>.12 else ('smile' if not w_ else 'o'),((-60,-20),(150,-160)) if not w_ else ((-160,-150),(170,-120)),(.7 if w_ else 0,.3 if w_ else 0),t,bl,tilt=-q*.7);c.restore()
        pop(c,'PERFECT.',540,280,210,t,F('k4',1),h('8ff0c4'),r=-.03,hold=LEAN-F('k4',1));pop(c,'LEANING?!',540,280,210,t,F('k4',6),h('ff6a52'),r=.17)
    elif n=='vote':
        ta,tb=F('vote',6),F('vote',13);tc=F('vote',18);ln=lerp(.07,.15,ease(p*1.2))+.004*math.sin(t*9);sky(c,t,('39406b','b79ab0'),False)
        for i in range(6):puff(c,(i*230+t*40)%1400-160,170+50*(i%2),150,.85,h('4a4f78'))
        city(c,0,1230,('6f6b8c','5d5a7c'));gy=1230
        c.rectangle(-20,gy,1200,800);fs(c,h('9a6a45'),0);c.rectangle(-20,gy+160,1200,700);fs(c,h('7f5439'),0)
        c.move_to(560,gy);c.curve_to(560,gy+150,900,gy+170,1100,gy+120);c.line_to(1100,gy);c.close_path();fs(c,h('6b4a3a'),0)
        r=np.random.default_rng(8)
        for i in range(16):el(c,r.random()*1080,gy+70+r.random()*300,16+r.random()*18,12);fs(c,h(('b98a63','5a3a28')[i%2]),6)
        c.rectangle(-20,gy,1200,34);fs(c,h('5fbf5a'),0);line(c,[(-20,gy),(1100,gy)],INK,11)
        ka=ease((t-ta)/.4)*(1 if t<tb or t>tc else .0) if True else 0
        with at(c,500,gy+46,1,1,ln):rr(c,-160,-8,320,56,8);fs(c,h('8a93a3'),12)
        X,Y,rt=tower(c,500,gy+40,235,42,13,0,t,lean=ln,egg_f=9,eggst='scared')
        brick(c,X,Y,.62,'sad','o',((-160,-190+20*math.sin(t*16)),(160,-190-20*math.sin(t*16))),(.9,.3),t,tilt=ln)
        if t>ta and (t<tb or t>tc):
            # dig under the high (left) side
            el(c,330,gy+95,95*ka,48*ka);fs(c,h('3a2418'),9)
            q=math.sin(t*9);bolt(c,190,gy+4,.72,'mad','flat',((-60,-60),(120,-40+30*q)),(.8,.4),t)
            with at(c,285,gy-60+20*q,1,1,.6+.3*q):rr(c,-7,-60,14,110,5);fs(c,h('8a5a3c'),7);poly(c,[(-24,50),(24,50),(16,100),(0,112),(-16,100)]);fs(c,h('c3cad4'),8)
        if t>tb:
            kb=ease((t-tb)/.4);tx,ty=X-60,Y+40;ex,ey=lerp(tx,60,kb),lerp(ty,gy,kb)
            for d in(0,70):line(c,[(tx,ty+d),(ex+d*.6,ey)],INK,15);line(c,[(tx,ty+d),(ex+d*.6,ey)],h('c3cad4'),7)
        if t<ta:pop(c,'IT IS SINKING!',540,320,160,t,F('vote',3),h('ff6a52'),r=.05,hold=F('vote',4)-F('vote',3)+.05);pop(c,'YOU DECIDE',540,320,190,t,F('vote',4)+.05,YEL,r=-.04)
        card(c,200,400,back((t-ta)/.22) if t>ta else 0,'A','2f86d6','DIG',.86,-.04+.02*math.sin(t*6));card(c,885,400,back((t-tb)/.22) if t>tb else 0,'B','ff6247','PULL',.86,.04+.02*math.sin(t*6+1))
        if t>tc:pop(c,'COMMENT A OR B',540,190,120,t,tc,(1,1,1),r=0)
def sound():
    s=Snd(E.T,17);beat=np.zeros(s.N);t=0;n=0;st=60/128/2
    def put(t,a,g):
        i=int(t*SR);e=min(s.N,i+len(a))
        if e>i:beat[i:e]+=a[:e-i]*g
    while t<E.T:
        dark=C0['wind']<t<C0['idea'] or t>LEAN;r=([0,1,-4,-2] if dark else [0,9,5,7])[(n//16)%4];sc=[0,3,7,10,12,10,7,3] if dark else [0,4,7,9,12,9,7,4]
        z=s.q(.28)
        if n%2==0:put(t,np.sin(2*P*55*2**(r/12)*z)*np.exp(-z*9)+.3*np.sin(2*P*110*2**(r/12)*z)*np.exp(-z*11),.85)
        if n%8==4:put(t,s.f(s.n(.14),[1200,7000])*np.exp(-s.q(.14)*30),.4)
        z=s.q(.18);put(t,np.sin(2*P*220*2**((r+sc[(n*3)%8])/12)*z)*np.exp(-z*17),.32)
        z=s.q(.05);put(t,s.f(s.n(.05),[6000,13000])*np.exp(-z*90),.18 if n%2 else .08);t+=st;n+=1
    g=np.ones(s.N);g[int(LEAN*SR):]=.12;s.mus=beat*.17*g
    def snd(n,t,g=1,d=None,f0=0):
        x=load(n)[int(f0*SR):];x=x[:int(d*SR)] if d else x;k=min(len(x),2400);x=x.copy();x[-k:]*=np.linspace(1,0,k);s.add(t,x,g)
    def rumble(t,d,g):q=s.q(d);s.add(t,(s.f(s.n(d),[30,140])*2.2+s.f(s.n(d),[200,700])*.3)*np.minimum(1,q*8)*np.minimum(1,(d-q)*5),g)
    snd('vent',0,1.1,2.9);snd('bois',.1,.8,2.4,.4);s.boom(0,.8);R0=C0['rise'];rumble(R0,1.7,.7);s.boom(R0,.8)
    for i in range(17):s.popp(R0+.1+1.5*(i/17)**1.5,.4,320+32*i)
    s.ding(F('want',4),.7);s.popp(S('k1'),.8);s.popp(F('k1',1),.9,700);s.ding(F('k1',3),.8)
    w0=F('wind',2);snd('vent',w0-.1,1.1,3.2);snd('vent',w0+2.6,1.0,3.4);snd('vent',C0['lag'],.55,3)
    for q in(F('wind',11),F('wind',13),F('wind',15),F('wind',17)):snd('bois',q,.55,1.3,.6);s.whoosh(q-.1,.6,.7)
    snd('bois',S('k2')+.2,.5,1.8,.6);s.whoosh(F('b1',2),.45,.8);s.clang(F('b1',3),.6,.6);s.boom(F('b1',3),.9)
    s.clang(S('k3')+.35,.55,.5);s.boom(S('k3')+.38,.7);s.popp(F('k3',3),.6)
    for i in range(6):s.whoosh(C0['lag']+.1+i*.68,.6,.8*.72**i);snd('bois',C0['lag']+.2+i*.68,.4*.7**i,1.4,.5)
    s.ding(F('lag',12),.5);s.ding(F('lag',18),.9)
    s.whoosh(C0['real'],.7,.6);s.popp(F('real',6),.7);nb=F('real',8)
    for i in range(10):s.popp(nb+i*.06,.4,480+60*i)
    s.boom(nb+.6,1);s.clang(nb+.6,.5,.5)
    s.ding(F('k4',1),.7);snd('bois',LEAN+.1,.7,2.0,.5);rumble(LEAN,1.7,.6);s.clang(LEAN+1.3,.2,2.4)
    v=np.pad(V,(0,max(0,s.N-len(V))))[:s.N];e=np.convolve(np.abs(v[::480]),np.ones(14)/14,'same');du=1-.6*np.clip(np.repeat(e,480)[:s.N]*9,0,1);du=np.pad(du,(0,s.N-len(du)),mode='edge')
    x=np.tanh((v*1.15+s.x*.42*(.5+.5*du)+s.mus*du)*1.1);sf.write('ep07_mix.wav',np.stack([x,x],1)/np.abs(x).max()*.9,SR)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='t':
        ts=[float(x) for x in sys.argv[2:]]
        if not ts:
            for i,(n,a) in enumerate(CUT):
                b=CUT[i+1][1] if i+1<len(CUT) else E.T;k=6 if b-a>4.6 else 3 if b-a>2 else 2;ts+=[a+(b-a)*(q+.6)/k for q in range(k)]
        E.sheet(draw,ts,'sheet.jpg',cols=8)
    if m in'sr':sound()
    if m=='r':E.render(draw,'ep07_mix.wav','ep07.mp4')
