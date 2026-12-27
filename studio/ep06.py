import sys,engine
from engine import *
import soundfile as sf
E=Ep('ep06');S,N=E.st,E.en
E.caps=[];WT={}
for g in E.segs:
    w=g['text'].split();ts=list(g['words'])
    WT[g['id']]=list(zip(w,ts))
    if 'hundred' in w:
        k=w.index('two');w[k:k+3]=['200,000'];del ts[k+1:k+3]
    b=[]
    for i,(x,t0) in enumerate(zip(w,ts)):
        b.append((x,t0))
        if (len(b)>=3 and x.lower() not in('or','a')) or sum(len(z)+1 for z,_ in b)+(len(w[i+1]) if i<len(w)-1 else 0)>19 or x[-1] in'.!?' or (x[-1]==',' and len(b)>1) or i==len(w)-1:
            e=ts[i+1] if i<len(w)-1 else g['end']+.12;E.caps.append((b,b[0][1],e));b=[]
def W_(i,n):return WT[i][n][1]
V,_=sf.read('ep06_voice.wav')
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
WL=980
F=lambda i,n:W_(i,n)-.05
def wy(x,t,k=1):return k*(13*math.sin(x*.011+t*2.6)+7*math.sin(x*.023-t*3.4))
def sea(c,t,wl=WL,k=1,floor=1720,deep=True):
    p=[(-300,H+300)]+[(x,wl+wy(x,t,k)) for x in range(-300,1420,30)]+[(1390,H+300)]
    g=C.LinearGradient(0,wl,0,floor);g.add_color_stop_rgb(0,*h('48b4e6'));g.add_color_stop_rgb(1,*h('1d5f9e'));poly(c,p);c.set_source(g);c.fill();line(c,p[1:-1],INK,11)
    line(c,[(x,y+20) for x,y in p[1:-1]],(1,1,1,.5),7)
    if deep:
        for i in range(5):
            x=i*260-60+30*math.sin(t+i);poly(c,[(x,wl+30),(x+90,wl+30),(x+10,floor),(x-150,floor)]);c.set_source_rgba(1,1,1,.06);c.fill()
        c.move_to(-300,floor+20);c.curve_to(200,floor-50,500,floor+50,1400,floor-20);c.line_to(1400,H+300);c.line_to(-300,H+300);c.close_path();fs(c,h('e2c07f'),11)
        for i,x in enumerate((70,960,1020)):
            for q in range(3):c.move_to(x+q*18,floor+20);c.curve_to(x+q*18+30*math.sin(t*2+q),floor-60,x+q*18-30*math.sin(t*2+q+i),floor-110,x+q*18+24*math.sin(t*2+i),floor-170-q*20);c.set_source_rgb(*h('2f9a6b'));c.set_line_width(13);c.stroke()
        for i in range(3):
            x=(i*430+t*(60+20*i))%1400-160;y=wl+330+i*130
            with at(c,x,y,1,1,.06*math.sin(t*5+i)):poly(c,[(-38,0),(-74,-26),(-74,26)]);fs(c,h(('ff9d3c','ffd84d','ff7a8c')[i]),8);el(c,0,0,46,28);fs(c,h(('ff9d3c','ffd84d','ff7a8c')[i]),9);el(c,22,-7,7,7);fs(c,INK,0)
def bubbles(c,x,y,t,n=9,sp=420,sd=1):
    r=np.random.default_rng(sd)
    for i in range(n):
        q=(t*(.7+.5*r.random())+r.random())%1;R=8+r.random()*16;X=x+(r.random()-.5)*200+14*math.sin(t*6+i);Y=y-q*sp
        if Y>WL+20:el(c,X,Y,R,R);fs(c,(1,1,1,.45),5,(1,1,1))
def splash(c,x,y,t,t0,s=1,n=20):
    u=t-t0
    if u<0 or u>1.1:return
    r=np.random.default_rng(4)
    for i in range(n):
        a=-P*(.2+.6*r.random());v=s*(700+900*r.random());X=x+math.cos(a)*v*u;Y=y+math.sin(a)*v*u+1700*u*u
        if Y<y+20:R=(12+r.random()*20)*s;el(c,X,Y,R,R);fs(c,h('bfe9fb'),7)
def varrow(c,x,y,s,up,col,label=None,lx=0,ls=60):
    with at(c,x,y,1,1,-P/2 if up else P/2):arrow(c,70*s,0,s,col)
    if label:text(c,label,x+lx,y,ls,(1,1,1),13)
def hull(c,x,yb,wb,wt,hh,t,rot=0,old=None,leak=False,tint=0):
    """cut-away boat; (x,yb)=outside bottom centre"""
    with at(c,x,yb,1,1,rot):
        poly(c,[(-wt,-hh),(-wb,0),(wb,0),(wt,-hh)]);fs(c,h('f0d3a0'),0)
        for i in range(1,int(hh/58)+1):
            y=-i*58
            if -y<hh:q=wb+(wt-wb)*(-y/hh);line(c,[(-q,y),(q,y)],h('d9b277'),6)
        p=[(-wt,-hh),(-wb,0),(wb,0),(wt,-hh)];line(c,p,INK,50);line(c,p,h('b5562f'),32)
        if old:
            for sg in(-1,1):
                a=old/hh;q0=wb+(wt-wb)*a;p=[(sg*q0,-old),(sg*wt,-hh)];line(c,p,INK,50);line(c,p,YEL,32)
        for sg in(-1,1):rr(c,sg*wt-34,-hh-16,68,28,10);fs(c,h('7a3a20'),10)
def displaced(c,x,wl,wb,wt,hh,dr,t,a=1):
    """highlight of the water volume the hull pushes away"""
    q=wb+(wt-wb)*dr/hh;poly(c,[(x-q-26,wl),(x-wb-26,wl+dr+26),(x+wb+26,wl+dr+26),(x+q+26,wl)]);c.set_source_rgba(*YEL,.55*a);c.fill()
def capt(c,x,y,s):
    with at(c,x,y,s):rr(c,-112,-60,224,62,18);fs(c,(1,1,1),10);rr(c,-104,-8,208,24,8);fs(c,h('24406e'),9);c.move_to(-60,16);c.curve_to(-20,44,20,44,60,16);c.close_path();fs(c,INK,6);el(c,0,-28,15,15);fs(c,YEL,6)
JUMP=F('k1',4);HIT=N('k1')+.06;PUSH=F('nope',6);SMALL=F('nope',5)
PB=F('boat',10);PW=F('boat',7)
EG0=F('eggs',3);EGT=[EG0]+[F('eggs',7)+.17*i for i in range(5)]
SINK=F('b2',2);RISE=F('walls',3);DEEP=F('walls',8);DRY=F('walls',15)
TON=F('ship',10)
CUT=[('hook',0),('dock',S('k1')-.06),('sink',HIT+.28),('forces',F('nope',6)-.1),('call',S('b1')-.08),('boat',S('boat')-.08),('capt',S('k2')-.1),('eggs',S('eggs')-.1),('under',S('b2')-.1),('walls',S('walls')-.1),('ship',S('ship')-.12),('wet',S('k3')-.12),('vote',S('vote')-.1)]
SEATS=[(150,.62),(-215,.55),(225,.52),(-160,.5),(85,.5),(-250,.46)]
def crew(c,x,y,t,rot,n=0,bs=.92,mood='up',mo='smile',cap=True,tk=0,eggs_st='ok',arms=((-150,-60),(150,-90)),look=(0,0),drop=False,ys=None):
    """Brick + n eggs inside the boat, y = floor level"""
    with at(c,x,y,1,1,rot):
        for i in range(n):
            ex,es=SEATS[i];u=t-EGT[i] if drop else 9
            if u<0:continue
            f=cl(u/.28);yy=lerp(-900,-84*es,f*f);sq=1
            egg(c,ex,yy-(6*abs(math.sin(t*8+i)) if f>=1 else 0),es,eggs_st if f>=1 else 'ok',t,look)
def draw(c,t):
    j=max(i for i,(a,b) in enumerate(CUT) if b<=t);n,a=CUT[j];b=CUT[j+1][1] if j+1<len(CUT) else E.T;u=t-a;p=u/(b-a);tk=talk(t);bl=(t%2.6)<.1
    bob=9*math.sin(t*2.6);rk=.03*math.sin(t*2.1)
    if n=='hook':
        sky(c,t)
        with at(c,900,1130,1,1,.2*math.sin(t*3)):poly(c,[(-50,40),(0,-90),(50,40)]);fs(c,h('6d7685'),11)
        sea(c,t,1150);z=1+.1*p
        q=ease(u/.35);y=lerp(300,930,q)+20*math.sin(t*5)
        line(c,[(540,-50),(540,y-480)],INK,20);line(c,[(540,-50),(540,y-480)],h('c3cad4'),8)
        c.move_to(540,y-480);c.curve_to(540,y-400,600,y-400,590,y-455);c.set_source_rgb(*INK);c.set_line_width(24);c.stroke_preserve();c.set_source_rgb(*h('8a94a5'));c.set_line_width(12);c.stroke()
        brick(c,540,y,1.6,'sad','o',((-150,-200-30*math.sin(t*18)),(150,-200+30*math.sin(t*18))),(0,.9),t,leg=1.6*math.sin(t*16),tilt=.1*math.sin(t*6))
        pop(c,'CAN HE FLOAT?',540,230,170,t,F('hook',1),YEL,r=-.04)
    elif n=='dock':
        sky(c,t);sea(c,t,1150)
        for x in(60,330):rr(c,x,1010,40,700,6);fs(c,h('7a5232'),11)
        rr(c,-40,975,520,58,8);fs(c,h('b07a4a'),12)
        for i in range(5):line(c,[(60+i*100,980),(60+i*100,1028)],h('7a5232'),7)
        jt=HIT-.42
        if t<jt:brick(c,250,978,1.45,'up',('smile',tk) if tk>.12 else 'smirk',((-150,-60),(150,-190 if t<JUMP else -230)),(.5,0),t,bl,sq=1-.14*ease((t-jt+.2)/.2))
        elif t<HIT:
            f=(t-jt)/(HIT-jt);x=lerp(250,750,f);y=lerp(978,1330,f)-560*4*f*(1-f)*.7;brick(c,x,y,1.45,'up','laugh',((-170,-220),(170,-220)),(.2,.5),t,leg=1,tilt=.5*f)
        splash(c,750,1150,t,HIT,1.5,30)
        if t>=HIT:pop(c,'SPLASH!',600,520,230,t,HIT,(1,1,1),r=-.06)
        else:pop(c,'WATCH THIS!',540,280,180,t,JUMP,YEL,r=-.04)
    elif n=='sink':
        c.save();sky(c,t);sea(c,t,300,1,1500);f=cl(u/1.25);y=lerp(620,1520,f**.8)
        bubbles(c,540,y-300,t,14,700);brick(c,540,y,1.6,'n' if f<1 else 'mad','o' if f<1 else 'flat',((-160,-210),(160,-210)) if f<1 else ((-60,-20),(60,-20)),(0,-.6 if f<1 else 0),t,bl,tilt=.12*math.sin(t*4)*(1-f))
        if f>=1:[puff(c,540+q*260,1510,80*max(.2,1-(u-1.25)),max(0,.8-(u-1.25)),h('e2c07f')) for q in(-1,1)]
        c.restore();pop(c,'NOPE.',540,190,250,t,S('nope'),h('ff8a72'),r=-.05,hold=F('nope',3)-S('nope'));pop(c,'HEAVY',280,430,165,t,F('nope',3),(1,1,1),r=-.05);pop(c,'+ SMALL',765,430,155,t,SMALL,YEL,r=.05)
    elif n=='forces':
        sky(c,t);sea(c,t,560,1,1500);x,y=540,1200+14*math.sin(t*3)
        k=ease(u/.4);rr(c,x-150*1.35-20*k,y-300*1.35-20*k,300*1.35+40*k,310*1.35+40*k,40);c.set_source_rgba(*YEL,.45*k);c.fill()
        bubbles(c,x,y-330,t,8,400);brick(c,x,y,1.35,'mad','flat',((-60,-20),(60,-20)),(0,-.2),t,bl)
        k=back((t-F('nope',9))/.25)
        if t>F('nope',9):
            varrow(c,185,1000,.95*k,True,h('8ff0c4'));text(c,'WATER',185,1130,74,h('8ff0c4'),14)
        k=back((u-.15)/.25)
        if k>0:varrow(c,895,970,1.75*k,False,h('ff6a52'));text(c,'WEIGHT',895,1240 if k>0 else 0,80,h('ff8a72'),14)
        pop(c,'NOT ENOUGH WATER',540,330,130,t,F('nope',10),(1,1,1),r=-.02)
    elif n=='call':
        rays(c,540,1000,('7ee0d2','66d3c4'),t*2);k=back((u-.15)/.3)
        hull(c,690,1330-60*(1-k),200,280,250,t,.04*math.sin(t*10));bolt(c,235,1370,1.7,'up',('smile',tk) if tk>.12 else 'laugh',((-120,-200-40*abs(math.sin(t*11))),(170,-90)),(.8,.1),t,bl)
        rr(c,-20,1364,W+40,50,8);fs(c,h('b07a4a'),13);c.rectangle(-20,1414,W+40,600);fs(c,h('2f86b3'),0)
        pop(c,'A BOAT!',600,360,240,t,F('b1',5),YEL,r=-.05)
    elif n=='boat':
        wl=1010;hh=300;wb,wt=290,370;land=S('boat')+.35;f=cl((t-a)/(land-a));dr=0 if t<land else 135+22*math.sin((t-land)*9)*math.exp(-(t-land)*2.2);yb=lerp(620,wl,f*f)+dr+bob*.5
        c.save();z=lerp(1,1.08,p);c.translate(540,1000);c.scale(z,z);c.translate(-540,-1000);sky(c,t);sea(c,t,wl,1,1700)
        hull(c,540,yb,wb,wt,hh,t,rk*.6)
        if t>PW-.6:displaced(c,540,wl,wb,wt,hh,dr,t,ease((t-PW+.6)/.3)*(.8+.2*math.sin(t*8)))
        brick(c,540,yb-14,1.0,'n' if t<land+.6 else 'up','o' if t<land+.6 else 'smile',((-150,-60),(150,-60)),(0,.5),t,bl,tilt=rk*.6)
        splash(c,300,wl,t,land,1,14);splash(c,780,wl,t,land,1,14)
        k=ease((t-PW+.1)/.4)
        if k>0 and t<PB+.4:
            for sg in(-1,1):
                with at(c,540+sg*(430+40*math.sin(t*6)),wl+120,sg,1):arrow(c,40,0,.9*k,YEL)
        k=back((t-PB-.45)/.25)
        if t>PB+.45:
            for i,x in enumerate((330,540,750)):varrow(c,x,1300+14*math.sin(t*9+i),1.05*k,True,h('8ff0c4'))
        c.restore();pop(c,'MORE WATER PUSHED',540,280,118,t,PW,YEL,r=-.02,hold=PB+.4-PW);pop(c,'WATER PUSHES BACK',540,280,118,t,PB+.45,h('8ff0c4'),r=.02)
    elif n=='capt':
        rays(c,540,1000,('ffb45c','ffa040'),t*2);sea(c,t,1240,1.5,2100,False);yb=1330+bob*2;r_=rk*2.2
        hull(c,540,yb,360,450,300,t,r_);wh=t*3
        brick(c,480,yb-14,1.6,'up',('laugh' if tk<.12 else ('smile',tk)),((-150,-190-20*abs(math.sin(t*9))),(190,-60)),(.3,-.1),t,bl,tilt=r_)
        with at(c,800,yb-170,1,1,wh):
            for i in range(6):q=i*P/3;line(c,[(0,0),(125*math.cos(q),125*math.sin(q))],INK,27);line(c,[(0,0),(125*math.cos(q),125*math.sin(q))],h('8a5a3c'),14)
            el(c,0,0,86,86);c.set_source_rgb(*INK);c.set_line_width(34);c.stroke_preserve();c.set_source_rgb(*h('b07a4a'));c.set_line_width(19);c.stroke();el(c,0,0,22,22);fs(c,YEL,8)
        if t>F('k2',2):
            k=ease((t-F('k2',2))/.25);capt(c,480+(300*r_),lerp(200,yb-14-1.6*375,k),1.65)
        pop(c,'FLOATING!',540,250,200,t,F('k2',1),(1,1,1),r=-.04,hold=F('k2',2)-F('k2',1));pop(c,'CAPTAIN BRICK',540,220,160,t,F('k2',4),YEL,r=-.03)
    elif n in('eggs','under','walls'):
        wl=1010;wb,wt0,hh0=330,410,290;grow=ease((t-RISE)/.75) if n=='walls' else 0
        hh=hh0+190*grow;wt=wb+(wt0-wb)*hh/hh0;kdr=sum(ease((t-q-.2)/.3)*(1.6 if i==0 else 1) for i,q in enumerate(EGT))/6.6
        dr=130+128*kdr
        if n=='under':dr=258+22*ease((t-SINK)/.6)
        if n=='walls':dr=280-22*ease(u/.4)+75*ease((t-DEEP)/.7)
        yb=wl+dr+bob*.4;r_=rk*(.5 if n!='under' else 1.3);z={'eggs':lerp(1,1.05,p),'under':1.1,'walls':lerp(1.02,.96,p)}[n]
        c.save();c.translate(540,1000);c.scale(z,z);c.translate(-540,-1000);sky(c,t);sea(c,t,wl,1 if n!='under' else 1.5,1700)
        hull(c,540,yb,wb,wt,hh,t,r_,old=hh0 if grow>0 else None)
        ne=6;drop=n=='eggs';sad=n=='under'
        crew(c,540,yb-16,t,r_,ne,eggs_st='scared' if sad else 'ok',drop=drop,look=(0,.8) if sad else (0,-.2))
        brick(c,520,yb-14,.92,'sad' if sad else ('n' if n=='eggs' and t>EGT[1] else 'up'),'o' if sad or (n=='eggs' and t>EGT[1]) else 'smile',((-150,-60),(150,-60)) if n!='under' else ((-150,-220),(150,-220)),(0,.8) if sad else (0,-.9 if n=='eggs' else 0),t,bl,tilt=r_);capt(c,520,yb-14-.92*(290 if False else 372),.95)
        crew(c,540,yb-16,t,r_,0)
        if n=='walls':
            # sea level outside vs dry inside
            k=ease((t-DEEP)/.3)
            if k>0:line(c,[(30,wl),(1050,wl)],(1,1,1,.55*k),6);varrow(c,95,wl+230,1.0*k,False,YEL);varrow(c,985,wl+230,1.0*k,False,YEL)
        if n=='under':
            for sg in(-1,1):
                X=540+sg*wt
                for i in range(9):
                    q=(t*2.2+i/9)%1;el(c,X-sg*(q*150),wl-14-60*q+230*q*q,24,20);fs(c,h('8fd8f5'),7)
            for i,x in enumerate((250,430,650,830)):pass
        c.restore()
        if n=='under':
            bolt(c,890,1012-560+30*math.sin(t*5),.0001)
            # Bolt in a lifebuoy next to the boat
            x,y=900,1330
            with at(c,905,1120+14*math.sin(t*4),1,1,.08*math.sin(t*5)):
                bolt(c,0,40,.95,'sad',('o',max(.15,tk)),((-140,-210+30*math.sin(t*20)),(140,-210-30*math.sin(t*20))),(-.8,-.2),t)
                rr(c,-120,-30,240,80,40);fs(c,(1,1,1),12);rr(c,-60,-26,50,72,6);fs(c,h('ff5a45'),0);rr(c,20,-26,50,72,6);fs(c,h('ff5a45'),0)
        if n=='eggs':
            pop(c,'+1 EGG',540,270,190,t,EGT[0],(1,1,1),r=-.04,hold=EGT[1]-EGT[0])
            if t>=EGT[1]:k=sum(t>=q for q in EGT);pop(c,f'+{k} EGGS!',540,270,210,t,EGT[k-1],YEL,r=.03)
        if n=='under':pop(c,'TOO HEAVY!',540,250,200,t,S('b2'),h('ff6a52'),r=-.04)
        if n=='walls':
            pop(c,'HIGHER WALLS',540,250,170,t,RISE,YEL,r=-.03,hold=DEEP-RISE);pop(c,'SITS DEEPER',540,250,180,t,DEEP,(1,1,1),r=.02,hold=DRY-DEEP-.05);pop(c,'STILL DRY!',540,250,200,t,DRY-.05,h('8ff0c4'),r=-.03)
    elif n=='ship':
        z=lerp(1.0,1.07,p);c.save();c.translate(540,1000);c.scale(z,z);c.translate(-540,-1000);sky(c,t,('5cb8ee','ffe9c4'));wl=1130;sea(c,t,wl,.8,1800)
        x=-60+u*26;y=bob*.4
        c.save();c.translate(x,y)
        poly(c,[(40,900),(1130,900),(1060,1330),(110,1330),(60,1200)]);fs(c,h('c0392b'),0);poly(c,[(40,900),(1130,900),(1097,1100),(52,1100)]);fs(c,h('24406e'),0);poly(c,[(40,900),(1130,900),(1060,1330),(110,1330),(60,1200)]);fs(c,(1,1,1,0),14)
        line(c,[(54,1100),(1096,1100)],(1,1,1),7)
        r=np.random.default_rng(12);cs=('ff5a45','ffc928','3fd0c3','6aa8ff','f4f4f4','ff9d3c','8f7be0')
        for q in range(10):
            if q==2:continue
            for k in range(4 if q%3 else 5):rr(c,90+q*100,836-k*62,96,60,4);fs(c,h(cs[int(r.integers(7))]),8);[line(c,[(90+q*100+w,846-k*62),(90+q*100+w,886-k*62)],(0,0,0,.18),5) for w in(24,48,72)]
        rr(c,296,470,84,430,6);fs(c,(1,1,1),11)
        for k in range(4):rr(c,310,500+k*70,56,26,5);fs(c,h('9fd8f0'),6)
        rr(c,262,440,152,48,8);fs(c,h('e8edf5'),10)
        c.restore()
        c.save();pp=[(-300,H+300)]+[(X,wl+wy(X,t,.8)) for X in range(-300,1420,30)]+[(1390,H+300)];poly(c,pp);c.set_source_rgba(*h('3b9fd6'),.42);c.fill();line(c,pp[1:-1],INK,9);c.restore()
        hull(c,900,1185+bob,75,100,92,t,rk)
        egg(c,900,1105+bob,.62,'ok',t,(-.4,-.9))
        k=back((t-TON+.8)/.3)
        if t>TON-.8:
            for i,X in enumerate((270,540,810)):varrow(c,X,1410+10*math.sin(t*8+i),.9*k,True,h('8ff0c4'))
        c.restore()
        pop(c,'STEEL SHIP',540,240,180,t,F('ship',2),(1,1,1),r=-.03,hold=TON-F('ship',2))
        if t>TON:
            v=int(200000*ease((t-TON)/.6));pop(c,f'{v:,}+ TONS',540,240,170,t,TON,YEL,r=0)
    elif n=='wet':
        yb=1420;sky(c,t);sea(c,t,1040,1,2200,False);hull(c,540,yb,420,520,640,t,rk*.4);w_=yb-20-lerp(26,120,ease(p))
        brick(c,540,yb-16,1.7,'n' if t<F('k3',2) else 'sad',('o',tk) if tk>.12 else 'flat',((-150,-60),(150,-60)),(0,.95 if t>F('k3',2) else -.1),t,bl)
        capt(c,540,yb-16-1.7*372,1.75)
        pp=[(130,yb-16),(130,w_)]+[(x,w_+wy(x,t*1.6,.8)) for x in range(140,945,25)]+[(945,yb-16)];poly(c,pp);c.set_source_rgba(*h('48b4e6'),.72);c.fill();line(c,pp[2:-1],INK,9)
        for i in range(5):q=(t*1.3+i/5)%1;el(c,330+i*110,yb-30-90*q*ease(p),8,8);fs(c,(1,1,1,.7),4)
        pop(c,'WET FEET?',540,270,200,t,F('k3',5),h('8fd8f5'),r=-.04)
    elif n=='vote':
        wl=1080;ta,tb=F('vote',5),F('vote',10);sky(c,t,('39406b','8d86ad'),False)
        for i in range(6):puff(c,(i*230+t*40)%1400-160,170+50*(i%2),150,.9,h('4a4f78'))
        sea(c,t,wl,1.5,1760);hh=480;wb=330;wt=420;dr=lerp(330,385,p);yb=wl+dr+bob;r_=.05+.03*math.sin(t*2.4)
        hull(c,540,yb,wb,wt,hh,t,r_)
        crew(c,540,yb-16,t,r_,6,eggs_st='scared',look=(.8,.5));brick(c,500,yb-14,.92,'sad','o',((-150,-200+20*math.sin(t*15)),(150,-60)),(.9,.5),t,bl,tilt=r_)
        with at(c,500,yb-14,1,1,r_):capt(c,0,-.92*372,.95)
        hx,hy=540+342,yb-150;star(c,hx,hy,40,7,h('1d3550'),.3,.6,8)
        for i in range(16):
            q=(t*2.4+i/16)%1;el(c,hx-20-250*q,hy-70*q+260*q*q,20+8*(i%2),17);fs(c,h('8fd8f5'),6)
        with at(c,540,yb-16,1,1,r_):
            lv=lerp(40,110,p);poly(c,[(-wb+8,0),(-wb-6,-lv)]+[(x,-lv+wy(x,t*1.6,.7)) for x in range(-330,331,30)]+[(wb+6,-lv),(wb-8,0)]);c.set_source_rgba(*h('48b4e6'),.7);c.fill()
        bolt(c,170,0,.0001)
        card(c,270,520,back((t-ta)/.22) if t>ta else 0,'A','2f86d6','PLUG IT',.98,-.04+.02*math.sin(t*6));card(c,810,520,back((t-tb)/.22) if t>tb else 0,'B','ff6247','THROW IT',.98,.04+.02*math.sin(t*6+1))
        if t<ta:pop(c,'A HOLE!',540,440,250,t,F('vote',2),YEL,r=-.05)
        if t>N('vote')+.05:pop(c,'COMMENT A OR B',540,800,120,t,N('vote')+.05,(1,1,1),r=0)
def sound():
    s=Snd(E.T,11);beat=np.zeros(s.N);t=0;n=0;st=60/120/2
    def put(t,a,g):
        i=int(t*SR);e=min(s.N,i+len(a))
        if e>i:beat[i:e]+=a[:e-i]*g
    while t<E.T:
        dark=t>S('k3')-.1 or S('b2')-.1<t<RISE;r=([0,-4,3,-2] if dark else [0,5,7,5])[(n//16)%4];sc=[0,3,7,12,7,3,8,7] if dark else [0,7,4,7,12,7,4,9]
        z=s.q(.3)
        if n%4==0:put(t,np.sin(2*P*62*2**(r/12)*z)*np.exp(-z*8)+.35*np.sin(2*P*124*2**(r/12)*z)*np.exp(-z*10),.95)
        if n%4==2:put(t,s.f(s.n(.1),[1800,8000])*np.exp(-s.q(.1)*42),.28)
        z=s.q(.22);f=248*2**((r+sc[n%8])/12);put(t,(np.sin(2*P*f*z)+.3*np.sin(2*P*3*f*z)*np.exp(-z*20))*np.exp(-z*15),.3);t+=st;n+=1
    g=np.ones(s.N);g[int(HIT*SR):int((S('nope')+.4)*SR)]=.1;s.mus=beat*.17*g
    def snd(n,t,g=1,d=None,f0=0):
        x=load(n)[int(f0*SR):];x=x[:int(d*SR)] if d else x;k=min(len(x),2400);x=x.copy();x[-k:]*=np.linspace(1,0,k);s.add(t,x,g)
    def bub(t,d,g,n=14):
        for i in range(n):
            q=s.q(.09);f=300+500*s.r.random();s.add(t+d*i/n+.02*s.r.random(),np.sin(2*P*(f*q+2600*q*q))*np.exp(-q*36),g*(.5+.5*s.r.random()))
    x=s.f(s.n(E.T),[150,700])*.10*(.6+.4*np.sin(np.arange(s.N)/SR*1.6));s.x[:len(x)]+=x[:s.N]
    s.whoosh(0,.45,.9);s.clang(.02,.35);s.popp(F('hook',1),.6)
    s.popp(JUMP,.5);s.whoosh(HIT-.45,.5,.9);snd('plouf',HIT-.03,1.8);s.boom(HIT,1.1);bub(HIT+.3,1.5,.7,20);s.boom(HIT+.28+1.25,.6)
    s.popp(F('nope',3),.5);s.popp(SMALL,.5,700);s.boom(PUSH+.1,.6);bub(PUSH,2,.3,12);s.popp(F('nope',9),.5)
    s.whoosh(S('b1'),.35,.6);s.ding(F('b1',5),.8)
    snd('plouf',S('boat')+.32,1.3);s.whoosh(PW,.5,.7);s.boom(PB+.45,.7);s.ding(PB+.45,.7);bub(PB+.4,1,.3,8)
    s.ding(F('k2',1),.6);s.popp(F('k2',2)+.2,.7);snd('bois',S('k2')+.2,.45,1.6,.5);s.ding(F('k2',4),.8)
    for i,q in enumerate(EGT):s.popp(q+.26,.9,480+90*i);s.splat(q+.28,.25)
    s.boom(S('b2'),.8);snd('plouf',SINK,1.0);bub(SINK,1.2,.4)
    for i in range(5):s.clang(RISE+i*.15,.16,.8+.1*i);s.popp(RISE+i*.15,.6,300+70*i)
    s.whoosh(DEEP,.7,.7);s.ding(DRY,.9)
    q=s.q(1.5);horn=(np.sign(np.sin(2*P*87*q))+np.sign(np.sin(2*P*110*q)))*.5;s.add(S('ship')-.05,s.f(horn,700,'low')*np.minimum(1,q*9)*np.minimum(1,(1.5-q)*4),.75)
    for i in range(10):s.popp(TON+i*.06,.4,500+60*i)
    s.boom(TON+.6,.8);s.ding(TON+.62,.8)
    bub(S('k3'),2.4,.4,16);s.popp(F('k3',5),.5)
    s.boom(S('vote')-.05,.8);z=int((E.T-S('vote'))*SR);h_=s.f(s.r.normal(0,1,z),[900,5000])*.22;s.add(S('vote'),h_,.7);s.popp(F('vote',5),.8);s.popp(F('vote',10),.8,700);s.ding(N('vote')+.05,.6)
    v=np.pad(V,(0,max(0,s.N-len(V))))[:s.N];e=np.convolve(np.abs(v[::480]),np.ones(14)/14,'same');du=1-.6*np.clip(np.repeat(e,480)[:s.N]*9,0,1);du=np.pad(du,(0,s.N-len(du)),mode='edge')
    x=np.tanh((v*1.15+s.x*.42*(.5+.5*du)+s.mus*du)*1.1);sf.write('ep06_mix.wav',np.stack([x,x],1)/np.abs(x).max()*.9,SR)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='t':
        ts=[float(x) for x in sys.argv[2:]]
        if not ts:
            for i,(n,a) in enumerate(CUT):
                b=CUT[i+1][1] if i+1<len(CUT) else E.T;k=4 if b-a>2.9 else 2 if b-a<1.9 else 3;ts+=[a+(b-a)*(q+.6)/k for q in range(k)]
        E.sheet(draw,ts,'sheet.jpg',cols=9)
    if m in'sr':sound()
    if m=='r':E.render(draw,'ep06_mix.wav','ep06.mp4')
