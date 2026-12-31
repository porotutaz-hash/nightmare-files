import sys,engine
from engine import *
import soundfile as sf
E=Ep('ep09');S,N=E.st,E.en
E.caps=[];WT={}
for g in E.segs:
    w=g['text'].split();ts=list(g['words'])
    WT[g['id']]=list(zip(w,ts))
    b=[]
    for i,(x,t0) in enumerate(zip(w,ts)):
        b.append((x,t0))
        if (len(b)>=3 and x.lower() not in('or','a')) or sum(len(z)+1 for z,_ in b)+(len(w[i+1]) if i<len(w)-1 else 0)>19 or x[-1] in'.!?' or (x[-1]==',' and len(b)>1) or i==len(w)-1:
            e=ts[i+1] if i<len(w)-1 else g['end']+.12;E.caps.append((b,b[0][1],e));b=[]
def W_(i,n):return WT[i][n][1]
V,_=sf.read('ep09_voice.wav')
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
def egg2(c,x,y,s,st,t,look,hand,r=0,feet=True,run=0):
    """egg with feet at (x,y) and both hands on the rope at `hand` (world)"""
    if feet:
        for sg in(-1,1):
            f=sg*24*s+(math.sin(run+sg*1.57)*26*s if run else 0);line(c,[(x+sg*18*s,y-26*s),(x+f,y-6*s)],INK,10*s+6);rr(c,x+f-17*s,y-14*s,38*s,17*s,8*s);fs(c,h('5b3a29'),6)
    egg(c,x,y-104*s,s,st,t,look,r)
    if hand:
        for q in(0,1):
            hx,hy=hand[0]-q*30*s,hand[1];limb(c,[(x+34*s,y-(84-q*18)*s),(hx,hy)],CREAM,11*s);el(c,hx,hy,14*s,14*s);fs(c,CREAM,6)
def dust(c,x,y,t,k=1,n=5):
    for i in range(n):
        q=(t*1.7+i/n)%1;puff(c,x-q*230*k,y-20-q*70-12*(i%2),24+58*q,.85*(1-q),h('e4cfa8'))
CUT=[('hook',0),('smell',S('k1')-.06),('hinge',S('n1')-.08),('edge',S('n2')-.1),('runup',S('k2')-.08),('bonk',N('k2')+.06),('floor',S('n3')-.02),('tip',S('b1')-.07),('trouble',S('n4')-.1),('inside',S('k3')-.1),('party',S('n5')-.1),('gift',N('n5')+.12),('oops',S('k4')-.12)]
C0=dict(CUT);HIT=C0['bonk']+.42;PUSH=F('n4',4);OPEN=F('n4',7)
HX,DY,DW=250,900,560
def cake(c,x,y,s,t):
    with at(c,x,y,s):
        el(c,0,10,150,30);fs(c,(1,1,1),9);rr(c,-110,-90,220,100,18);fs(c,h('f7a8c4'),10);rr(c,-110,-90,220,40,18);fs(c,(1,1,1),10)
        for q in(-60,0,60):
            rr(c,q-7,-150,14,62,4);fs(c,h('6aa8ff'),6);k=1+.15*math.sin(t*20+q);el(c,q,-166,9*k,17*k);fs(c,YEL,5)
def hat(c,x,y,s,col):
    with at(c,x,y,s):poly(c,[(-38,0),(38,0),(0,-92)]);fs(c,h(col),8);el(c,0,-94,13,13);fs(c,(1,1,1),6)
def plan(c,t,ang=0,rattle=0,dark=False):
    """floor plan: room above the wall, garden below. The door is hinged on the left and opens into the room"""
    c.rectangle(-300,-300,1700,DY+300);fs(c,h('e9c08a'),0)
    for i in range(-3,8):
        line(c,[(-300,i*150),(1400,i*150)],h('d3a56c'),7)
        for j in range(5):line(c,[(j*300+(i%2)*150-60,i*150),(j*300+(i%2)*150-60,i*150+150)],h('d3a56c'),7)
    c.rectangle(-300,DY,1700,1400);fs(c,h('5fbf5a'),0)
    rr(c,HX-30,DY,DW+60,1200,10);fs(c,h('cfd3da'),0)
    for i in range(6):line(c,[(HX-30,DY+110+i*150),(HX+DW+30,DY+110+i*150)],h('b3b9c4'),7)
    r=np.random.default_rng(3)
    for i in range(18):
        x=r.random()*200-20 if i%2 else 860+r.random()*200;y=DY+90+r.random()*800;line(c,[(x-9,y-16),(x,y),(x+9,y-18)],h('3f9146'),7)
    for a,b in((-300,HX-16),(HX+DW+8,1400)):rr(c,a,DY-32,b-a,64,6);fs(c,h('8a93a3'),12)
    with at(c,HX,DY,1,1,-ang+rattle*.012*math.sin(t*60)):
        rr(c,-6,-21,DW,42,9);fs(c,h('a8663a'),12);line(c,[(20,-6),(DW-40,-6)],h('c98350'),8);el(c,DW-46,34,17,17);fs(c,YEL,8);el(c,DW-46,-34,17,17);fs(c,YEL,8)
    el(c,HX,DY,30,30);fs(c,h('394458'),11);el(c,HX,DY,10,10);fs(c,h('c3cad4'),0)
def onDoor(d,ang):return HX+d*math.cos(ang),DY-d*math.sin(ang)
def eggpush(c,t,ang=0,st='ok',d=505,s=1.05):
    x,y=onDoor(d,ang);x-=30*math.sin(ang);y-=26
    j=3*math.sin(t*40);egg2(c,x+j,y,s,st,t,(-.3,.7),None,r=-.05-ang*.35)
    for q in(-1,1):limb(c,[(x+j+q*62*s,y-86*s),(x+j+q*78*s,y-40*s),(x+j+q*50*s,y+4)],CREAM,12*s);el(c,x+j+q*50*s,y+4,15*s,15*s);fs(c,CREAM,6)
def brickpush(c,t,x,s=1.12,mood='mad',mo=None,feet=None,push=1):
    y=feet or DY+392*s-14;j=4*math.sin(t*46)*push;brick(c,x+j,y,s,mood,mo or ('o',.55),((-95,-192),(95,-192)),(0,-.8),t,leg=.35*math.sin(t*9),sq=1-.02*math.sin(t*30))
    for i in range(3):
        z=(t*1.8+i*.33)%1;el(c,x+(-1)**i*(160+60*z)*s,y-250*s-90*z,9,14);fs(c,h('6ec6f5'),6)
def cam(c,z,cx,cy):c.translate(540,960);c.scale(z,z);c.translate(-cx,-cy)
def draw(c,t):
    j=max(i for i,(a,b) in enumerate(CUT) if b<=t);n,a=CUT[j];b=CUT[j+1][1] if j+1<len(CUT) else E.T;u=t-a;p=u/(b-a);tk=talk(t);bl=(t%2.6)<.1
    if n=='hook':
        # one clear picture: cut-away wall, egg inside, Brick outside, big faces, no title
        j=5*math.sin(t*46);sky(c,t);c.rectangle(-20,-20,440,1360);fs(c,h('f6d7a0'),0)
        for i in range(4):line(c,[(i*110+30,0),(i*110+30,1330)],h('efc985'),9)
        rr(c,20,770,250,30,8);fs(c,h('b57a48'),10);cake(c,140,758,.8,t)
        c.rectangle(-20,1330,440,700);fs(c,h('b57a48'),0);c.rectangle(420,1330,800,700);fs(c,h('5fbf5a'),0);line(c,[(-20,1330),(1100,1330)],INK,11)
        rr(c,385,-40,80,500,6);fs(c,h('8a93a3'),13)
        with at(c,j*.5,0):
            rr(c,390,462,70,868,8);fs(c,h('a8663a'),13);line(c,[(412,500),(412,1290)],h('c98350'),9)
            for x in(376,474):el(c,x,1010,19,19);fs(c,YEL,9)
        egg2(c,205,1334,1.75,'ok' if t<F('hook',8) else ('scared' if t<F('hook',10) else 'ok'),t,(.85,-.25),None)
        for q in(0,1):limb(c,[(285,1195-q*30),(382+j*.5,1150-q*80)],CREAM,18);el(c,382+j*.5,1150-q*80,22,22);fs(c,CREAM,8)
        brick(c,775+j,1334,2.0,'mad',('o',.55+.3*abs(math.sin(t*9))),((-150,-30),(-146,55)),(-.8,.1),t,tilt=-.09,leg=-.3)
        for i in range(3):
            z=(t*1.6+i*.33)%1;el(c,800+i*90,640-130*z,11,17);fs(c,h('6ec6f5'),7)
    elif n=='smell':
        c.rectangle(0,0,W,H);fs(c,h('8fd0c6'),0)
        for i in range(8):line(c,[(0,i*170+40),(W,i*170+40)],h('7cc2b7'),7)
        rr(c,330,150,560,1210,14);fs(c,h('a8663a'),15)
        for yy in(230,760):rr(c,400,yy,420,440,12);fs(c,h('b9764a'),10)
        el(c,835,800,30,30);fs(c,YEL,10)
        for yy in(300,1130):rr(c,300,yy,64,120,8);fs(c,h('394458'),10)
        c.rectangle(-20,1360,1200,700);fs(c,h('cfd3da'),0);line(c,[(-20,1360),(1100,1360)],INK,11)
        q=abs(math.sin(t*13));brick(c,470,1366,1.75,'mad',('o',max(.2,tk)),((-150,-150-60*q),(160,-150-60*(1-q))),(.5,-.6),t,bl,tilt=.03*math.sin(t*26))
        with at(c,560,330,1,1,.03*math.sin(t*26)-.05):rr(c,-205,-62,410,124,14);fs(c,h('fff1d6'),12);text(c,'NOT YET, BRICK!',0,24,68,h('d9503a'),0)
        k=back((t-F('k1',3))/.25)
        if k>0:
            for i,(x,y,r_) in enumerate(((640,920,16),(700,850,24))):el(c,x,y,r_*k,r_*k);fs(c,(1,1,1),8)
            el(c,800,640,215*k,170*k);fs(c,(1,1,1),12);cake(c,800,710,1.0*k,t)
        pop(c,'BAM! BAM!',250,560,105,t,a+.05,YEL,r=-.12,hold=.9)
    elif n=='hinge':
        z=lerp(1,1.35,ease((t-F('n1',5))/1.2));c.save();cam(c,z,lerp(540,430,ease((t-F('n1',5))/1.2)),lerp(960,960,p));plan(c,t,.012,1);cake(c,905,500,.8,t);eggpush(c,t);brickpush(c,t,360)
        if t>F('n1',11):
            g=1+.08*math.sin(t*12);el(c,HX,DY,78*g,78*g);c.set_source_rgb(*h('ff6a52'));c.set_line_width(15);c.stroke()
        c.restore();pop(c,'10X STRONGER',540,200,170,t,F('n1',2),h('ff8a72'),r=-.03,hold=F('n1',6)-F('n1',2));pop(c,'HINGE!',300,560,170,t,F('n1',11),h('ff6a52'),r=-.06)
    elif n=='edge':
        c.rectangle(0,0,W,H);fs(c,h('24314d'),0)
        for i in range(12):line(c,[(0,i*170),(W,i*170)],(1,1,1,.07),5);line(c,[(i*120,0),(i*120,H)],(1,1,1,.07),5)
        x0,x1,y=130,950,900;rr(c,x0-10,y-28,x1-x0+20,56,12);fs(c,h('a8663a'),13);el(c,x0,y,40,40);fs(c,h('c3cad4'),12);text(c,'HINGE',x0+40,y-80,70,(1,1,1),14)
        bx=x0+(x1-x0)*.067;s_=8*math.sin(t*14)
        with at(c,bx+20,y+160+s_,1,1,-P/2):arrow(c,70,0,1.1,h('ff6a52'))
        brick(c,190,1420,.95,'mad','sad',((-95,-190),(95,-190)),(0,-.8),t)
        ka=ease((t-F('n2',0))/.7)
        rr(c,x0,y+70,(bx-x0+20),26,8);fs(c,h('ff6a52'),7)
        rr(c,x0,y-190,max(30,(x1-x0-40)*ka),34,10);fs(c,h('8ff0c4'),9)
        with at(c,890,y-190-s_+60,1,1,P/2):arrow(c,70,0,1.1,h('8ff0c4'))
        egg2(c,890,650,1.25,'ok',t,(-.4,.7),None)
        pop(c,'X1',430,1190,190,t,a+.15,h('ff8a72'),r=-.04);k=(t-F('n2',8))/.2
        if k>0:
            with at(c,440,490,back(k),None,-.05):text(c,'X15',0,95,270,h('8ff0c4'),28)
        pop(c,'FAR FROM THE HINGE',540,190,105,t,F('n2',2),(1,1,1),r=0)
    elif n=='runup':
        rays(c,540,1000,('ff9d6c','ff8a52'),t*1.5);c.rectangle(-20,1330,1200,700);fs(c,h('cfd3da'),0);line(c,[(-20,1330),(1100,1330)],INK,11)
        w=t>F('k2',2);brick(c,540+(20*math.sin(t*30) if w else 0),1334,2.0,'mad',('flat',tk) if tk>.1 else 'sad',((-160,-20),(160,-60)),(.6,0),t,bl,leg=.5*math.sin(t*28) if w else 0,tilt=.1 if w else 0)
        if w:dust(c,420,1330,t,1.3,7)
        pop(c,'RUN-UP!',540,290,220,t,F('k2',4),YEL,r=-.05)
    elif n=='bonk':
        v=t-HIT;jx,jy=jolt(t,HIT,40);c.save();c.translate(jx,jy);plan(c,t,.05*math.exp(-max(0,v)*9) if v>0 else 0,1);cake(c,905,500,.8,t);eggpush(c,t)
        if v<0:
            k=(u/.42)**2;yy=lerp(1950,DY+300,k);brick(c,360,yy,1.12,'mad','laugh',((-150,-30),(150,-30)),(0,-.8),t,leg=math.sin(t*40))
            for i in range(4):line(c,[(230+i*85,yy+60),(230+i*85,yy+230)],(1,1,1),11)
        else:
            q=math.exp(-v*7);brick(c,360,DY+330+40*(1-q),1.12,'sad','o',((-170,-60),(170,-60)),(.6*math.cos(t*30),.6*math.sin(t*30)),t,sq=1-.45*q)
            star(c,360,DY+30,200*q+20,9,YEL,t*2,.6,11)
        c.restore();pop(c,'BONK!',620,560,270,t,HIT,YEL,r=-.08)
    elif n=='floor':
        plan(c,t,0,0);cake(c,905,500,.8,t);eggpush(c,t)
        with at(c,250,DY+300,1,1,-P/2+.05*math.sin(t*3)):brick(c,-130,240,1.1,'sad','sad',((-160,-40),(160,-40)),(.6*math.cos(t*9),.6*math.sin(t*9)),t)
        for i in range(4):q=t*4+i*1.57;star(c,250+150*math.cos(q),DY+120+40*math.sin(q),27,5,YEL,q,.5,7)
        pop(c,'STILL SHUT.',540,200,190,t,S('n3'),(1,1,1),r=-.03)
    elif n=='tip':
        rays(c,540,1000,('7ee0d2','66d3c4'),t*2);c.rectangle(-20,1330,1200,700);fs(c,h('5fbf5a'),0);line(c,[(-20,1330),(1100,1330)],INK,11)
        bolt(c,330,1334,1.8,'up',('smile',tk) if tk>.12 else 'laugh',((-120,-60),(170,-150+20*math.sin(t*12))),(.9,-.1),t,bl)
        with at(c,790+26*math.sin(t*9),1010,1.5):arrow(c,60,0,1.15,YEL)
        pop(c,'OTHER SIDE!',540,280,190,t,F('b1',3),(1,1,1),r=-.04)
    elif n=='trouble':
        k=ease((t-F('n4',2))/(PUSH-F('n4',2)+.3));x=lerp(360,720,k);an=.02 if t<PUSH+.3 else lerp(.02,.30,ease((t-PUSH-.3)/(F('n4',9)-PUSH)))
        g=N('n4')+.02
        if t>g:an=lerp(.30,1.25,ease((t-g)/.3))
        dx,dy=onDoor(470,an);plan(c,t,an,1);cake(c,905,500,.8,t)
        eggpush(c,t,an,'scared' if an>.05 or t>PUSH else 'ok')
        brickpush(c,t,min(x,dx),feet=DY+392*1.12-14-(DY-dy)*.85*(1 if t>PUSH else 0),mood='mad' if t<PUSH else 'up',mo=('o',.5) if t<PUSH else 'laugh')
        pop(c,'SAME DOOR',540,190,170,t,S('n4'),(1,1,1),r=-.03,hold=F('n4',2)-S('n4'));pop(c,'SAME BRICK',540,190,170,t,F('n4',2),(1,1,1),r=.03,hold=PUSH-F('n4',2));pop(c,'NEW SPOT!',540,190,190,t,PUSH,YEL,r=-.04,hold=OPEN-PUSH)
    elif n=='gift':
        rays(c,540,1050,('7ee0d2','66d3c4'),t*1.6);c.rectangle(-20,1430,1200,700);fs(c,h('b57a48'),0);line(c,[(-20,1430),(1100,1430)],INK,11)
        k=back(u/.3);rr(c,190,1230,700,200,16);fs(c,h('ff5a45'),14);rr(c,500,1230,80,200,4);fs(c,YEL,11)
        with at(c,540,1230-330*k,1):
            # toy ice bridge with a toy truck on it, coming out of the box
            poly(c,[(-390,60),(-300,-10),(300,-10),(390,60),(300,60),(215,140),(-215,140),(-300,60)]);fs(c,h('bfe9ff'),13);line(c,[(-250,14),(-120,14)],(1,1,1),9);line(c,[(60,14),(200,14)],(1,1,1),9)
            line(c,[(-20,-8),(4,30),(-14,60),(12,100)],INK,8)
            rr(c,-120,-130,190,90,12);fs(c,h('2f86d6'),11);rr(c,70,-105,90,65,12);fs(c,h('5aa6e8'),11)
            for q in(-75,105):wheel(c,q+6*math.sin(t*20),-34,30,t*6)
        bolt(c,150,1440,1.0,'up','laugh',((-110,-170),(120,-170)),(.6,-.5),t);hat(c,150,1062,.9,'ff5a45')
        egg2(c,945,1440,1.1,'ok',t,(-.7,-.6),None);hat(c,945,1240,.85,'6aa8ff')
        text(c,'NEXT',540,270,150,(1,1,1),24);text(c,'ICE BRIDGE VS TRUCK',540,440,118,YEL,26)
        kk=back((u-.4)/.25)
        if kk>0:
            with at(c,540,570,max(.01,kk)*(1+.03*math.sin(t*9))):rr(c,-360,-52,720,104,52);fs(c,h('e2392f'),12);text(c,'SUBSCRIBE TO SEE WHO WINS',0,22,60,(1,1,1),0)
    elif n in('inside','party','oops'):
        lit=n!='inside';c.rectangle(0,0,W,H);fs(c,h('f6d7a0') if lit else h('2a2f4a'),0)
        for i in range(8):line(c,[(i*160,0),(i*160,1330)],h('efc985') if lit else h('333958'),9)
        c.rectangle(-20,1330,1200,700);fs(c,h('b57a48') if lit else h('1f2338'),0);line(c,[(-20,1330),(1100,1330)],INK,11)
        # doorway on the left
        rr(c,40,560,330,775,8);fs(c,h('bfe6f7'),14);c.rectangle(48,1180,314,150);fs(c,h('5fbf5a'),0)
        if n=='inside':
            poly(c,[(60,1330),(360,1330),(860,1700),(120,1700)]);fs(c,(1,1,1,.13),0)
            s_=abs(math.sin(t*10));brick(c,400,1334-26*s_,1.75,'up',('laugh' if tk<.12 else ('smile',tk)),((-160,-180-30*s_),(160,-180-30*s_)),(.6,-.2),t,sq=1-.04*(1-s_))
            for i,(x,y) in enumerate(((800,1160),(930,1180),(1010,1110))):
                if (t*1.3+i*.4)%2>.2:
                    for q in(-1,1):el(c,x+q*20,y,14,17);fs(c,(1,1,1),0);el(c,x+q*20,y+2,6,8);fs(c,INK,0)
            pop(c,'I WIN!',600,320,230,t,F('k3',1),YEL,r=-.05,hold=F('k3',3)-F('k3',1));pop(c,'CAKE?',600,320,230,t,F('k3',5),(1,1,1),r=.04)
        else:
            for i in range(9):
                x=i*135;poly(c,[(x,300+40*math.sin(i*.8)),(x+112,300+40*math.sin(i*.8+.8)),(x+56,415+40*math.sin(i*.8+.4))]);fs(c,h(('ff5a45','ffc928','3fd0c3','6aa8ff')[i%4]),8)
            for i,(x,y,co) in enumerate(((470,620,'ff5a45'),(985,600,'6aa8ff'),(900,700,'ffc928'))):
                yy=y+14*math.sin(t*2+i);line(c,[(x,yy+80),(x+8*math.sin(t*2),yy+260)],INK,6);el(c,x,yy,62,78);fs(c,h(co),10);el(c,x-20,yy-26,12,18);fs(c,(1,1,1,.8),0)
            rr(c,560,1120,500,40,10);fs(c,h('fff1d6'),11);line(c,[(600,1160),(600,1330)],INK,20);line(c,[(1020,1160),(1020,1330)],INK,20);cake(c,810,1108,1.25,t)
            hp=abs(math.sin(t*8))*16*(n=='party')
            bolt(c,985,1500-hp,1.0,'up','laugh' if n=='party' else 'flat',((-120,-170),(120,-170)) if n=='party' else ((-100,-30),(100,-30)),(-.8,-.2),t);hat(c,985,1122-hp,.9,'ff5a45')
            for i,x in enumerate((600,745)):
                y_=1500-hp*(1 if i else .6);egg2(c,x,y_,1.05,'ok',t,(-.9,-.2),None);hat(c,x,y_-192,.8,('6aa8ff','ffc928')[i])
            if n=='party':
                text(c,'HAPPY BIRTHDAY',540,190,140,h('ff5a45'),22)
                brick(c,215,1334,1.35,'sad','o',((-150,-60),(150,-60)),(.8,-.1),t,bl);confetti(c,t,a-.4,46);pop(c,'BRICK!',640,520,170,t,F('n5',5),YEL,r=-.05)
            else:
                k=ease((t-F('k4',4))/.9);x=lerp(215,60,k);c.save();c.rectangle(-50,0,1200,H);c.clip();brick(c,x,1334,1.35,'sad',('sad',tk) if tk>.12 else 'sad',((-60,-30),(60,-30)),(.8,.3) if k<.2 else (.8,-.2),t,bl,leg=.4*math.sin(t*12) if 0<k<1 else 0);c.restore()
def sound():
    s=Snd(E.T,19);beat=np.zeros(s.N);t=0;n=0;st=60/126/2
    def put(t,a,g):
        i=int(t*SR);e=min(s.N,i+len(a))
        if e>i:beat[i:e]+=a[:e-i]*g
    while t<E.T:
        r=[0,3,5,7][(n//16)%4];sc=[0,7,12,7,4,7,9,7];z=s.q(.28)
        if n%2==0:put(t,np.sin(2*P*55*2**(r/12)*z)*np.exp(-z*9)+.3*np.sin(2*P*110*2**(r/12)*z)*np.exp(-z*11),.85)
        if n%8==4:put(t,s.f(s.n(.14),[1200,7000])*np.exp(-s.q(.14)*30),.4)
        z=s.q(.18);put(t,np.sin(2*P*220*2**((r+sc[(n*3)%8])/12)*z)*np.exp(-z*17),.32)
        z=s.q(.05);put(t,s.f(s.n(.05),[6000,13000])*np.exp(-z*90),.18 if n%2 else .08);t+=st;n+=1
    g=np.ones(s.N)
    for x,y in((HIT,C0['tip']),(N('k3'),C0['party']+.1),(C0['oops'],E.T)):g[int(x*SR):int(y*SR)]=.1
    s.mus=beat*.17*g
    def snd(n,t,g=1,d=None,f0=0):
        x=load(n)[int(f0*SR):];x=x[:int(d*SR)] if d else x;k=min(len(x),2400);x=x.copy();x[-k:]*=np.linspace(1,0,k);s.add(t,x,g)
    def knock(t,g=1):q=s.q(.3);s.add(t,(np.sin(2*P*110*q)+.5*np.sin(2*P*173*q))*np.exp(-q*26)+s.f(s.n(.3),[300,1800])*np.exp(-q*60)*.7,g)
    snd('bois',0,.7,2.6,.5);knock(.02,.9);knock(.5,.6);knock(1.0,.6);s.popp(F('hook',11),.8,700)
    for i in range(7):knock(C0['smell']+.02+i*.24,.8)
    s.popp(F('k1',3),.6,600);snd('bois',C0['hinge'],.45,2,.6);s.ding(F('n1',2),.6);s.boom(F('n1',11),.6)
    s.whoosh(C0['edge'],.6,.6);s.ding(F('n2',8),1);s.popp(F('n2',8),.7,640)
    for i in range(8):s.popp(F('k2',2)+i*.13,.3,260)
    s.whoosh(C0['bonk'],.42,1.2);s.boom(HIT,1.2);knock(HIT,1.3);s.clang(HIT,.35,.6);s.ding(HIT+.25,.35);s.popp(F('b1',3),.7,700)
    snd('bois',PUSH+.2,.9,2.4,.4);s.whoosh(N('n4'),.4,1);knock(N('n4')+.3,1.2);s.ding(F('k3',1),.7)
    s.boom(C0['party'],.6);s.ding(C0['party'],1);s.crunch(C0['party'],.5,.5)
    for i,f in enumerate((392,392,440,392,523,494)):   # original little fanfare
        q=s.q(.22);s.add(C0['party']+.1+i*.13,(np.sign(np.sin(2*P*f*(1+.5*(i%2))*q)))*.12*np.exp(-q*9),1)
    gf=C0['gift'];s.popp(gf+.05,.9,500);s.ding(gf+.12,.8);s.whoosh(gf,.4,.7);s.popp(gf+.45,.6,700)
    s.popp(C0['oops']+.1,.5,300);s.popp(C0['oops']+.24,.5,300);s.popp(C0['oops']+.38,.5,300);snd('bois',F('k4',4),.4,1,.5)
    v=np.pad(V,(0,max(0,s.N-len(V))))[:s.N];e=np.convolve(np.abs(v[::480]),np.ones(14)/14,'same');du=1-.6*np.clip(np.repeat(e,480)[:s.N]*9,0,1);du=np.pad(du,(0,s.N-len(du)),mode='edge')
    x=np.tanh((v*1.15+s.x*.42*(.5+.5*du)+s.mus*du)*1.1);sf.write('ep09_mix.wav',np.stack([x,x],1)/np.abs(x).max()*.9,SR)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='t':
        ts=[float(x) for x in sys.argv[2:]]
        if not ts:
            for i,(n,a) in enumerate(CUT):
                b=CUT[i+1][1] if i+1<len(CUT) else E.T;k=3 if b-a>2 else 2;ts+=[a+(b-a)*(q+.6)/k for q in range(k)]
        E.sheet(draw,ts,'sheet.jpg',cols=8)
    if m in'sr':sound()
    if m=='r':E.render(draw,'ep09_mix.wav','ep09.mp4')
