import sys,engine
from engine import *
import soundfile as sf
E=Ep('ep04');S,N=E.st,E.en
E.caps=[];WT={}
for g in E.segs:
    w=g['text'].split();ts=list(g['words'])
    WT[g['id']]=list(zip(w,ts))
    if 'nineteen' in w:
        k=w.index('nineteen');w[k:k+2]=['1950,'];ts.pop(k+1)
    b=[]
    for i,(x,t0) in enumerate(zip(w,ts)):
        b.append((x,t0))
        if (len(b)>=3 and x.lower() not in('or','a')) or x[-1] in'.!?' or (x[-1]==',' and len(b)>1) or i==len(w)-1:
            e=ts[i+1] if i<len(w)-1 else g['end']+.12;E.caps.append((b,b[0][1],e));b=[]
def W_(i,n):return WT[i][n][1]
V,_=sf.read('ep04_voice.wav')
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
CALM=S('b2')-.15
CX=540;L=1500
GAPX=int(CX-L)+76*20-38;BX,OX,EX=GAPX-205,GAPX+330,GAPX+125
def amp(t):return 1 if t<CALM else max(.03,1-(t-CALM)*3)
def ph(t):return t*4.3
def wave(x,t):return 62*amp(t)*math.sin(ph(t))*math.cos((x-BX)/1300*2*P)
def dy(x,t):return GY+75*(1-((x-CX)/L)**2)+wave(x,t)
def sway(t):return amp(t)*.075*math.sin(ph(t)*.5+.6)
def cabley(x,top=1080,low=400):u=(x-CX)/L;return GY-low-(top-low)*u*u
def storm(t):return 1-ease((t-CALM)/.9)
def mix(a,b,k):return tuple(p+(q-p)*k for p,q in zip(h(a),h(b)))
def canyon(c,t,px=0,k=None):
    k=storm(t) if k is None else k
    g=C.LinearGradient(0,0,0,H);[g.add_color_stop_rgb(p,*mix(a,b,k)) for p,a,b in((0,'ff9d5c','39406b'),(.42,'ffd9a0','7f7fa6'),(.7,'c98a86','6a5a7d'),(1,'4b3158','2a2140'))];c.set_source(g);c.paint()
    el(c,790,430,120,120);fs(c,(*h('fff3c4'),1-.85*k),0)
    r=np.random.default_rng(4)
    for i in range(6):
        if k>0:puff(c,(i*260+t*150)%1700-300,190+90*(i%3),170,.55*k,h('4a4f78'))
    for col,co2,base,am,kk in(('d98c74','7c6488',900,150,.05),('b3666a','62506f',1080,190,.1),('824a63','46385a',1290,240,.18)):
        for sd in(-1,1):
            p=[(540+sd*900,H+50)]
            for i in range(9):
                f=i/8;xx=540+sd*(700-f*(560 if col!='824a63' else 400))-px*kk;yy=base-am*(1-f)+f*f*900+(30 if i%2 else -20);p+=[(xx,yy),(xx-sd*46,yy+6)]
            p.append((540+sd*60,H+50));poly(c,p);fs(c,mix(col,co2,k),0)
    c.move_to(470,H);c.curve_to(520,1820,470,1760,540,1690);c.curve_to(600,1760,560,1830,640,H);c.close_path();fs(c,mix('8fd3e8','6f93b8',k),0)
    for i in range(5):puff(c,(i*290+t*(26+160*k))%1500-200,1780+30*(i%2),130,.13)
def gusts(c,t,k=1):
    r=np.random.default_rng(9)
    for i in range(16):
        y=r.random()*1450+60;sp=1500+r.random()*1100;x=(t*sp+r.random()*2600)%2600-700;l=180+r.random()*280
        c.move_to(x,y);c.curve_to(x+l*.4,y-20,x+l*.7,y+22,x+l,y+4*math.sin(t*5+i));c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgba(1,1,1,.5*k);c.set_line_width(7);c.stroke()
    for i in range(7):
        x=(t*(900+i*90)+i*410)%1700-300;y=300+i*150+70*math.sin(t*6+i)
        with at(c,x,y,1,1,t*7+i):el(c,0,0,17,8);fs(c,(*h('b8c46a'),k),5 if k>.6 else 0)
def rope(c,p,lw=14,col='7d6a5a'):line(c,p,INK,lw+9);line(c,p,h(col),lw)
def bridge(c,t,hold=None):
    xs=list(range(int(CX-L),int(CX+L)+1,60))
    for sd in(-1,1):
        X=CX+sd*L
        poly(c,[(X-sd*10,GY+10),(X+sd*2000,GY-30),(X+sd*2000,GY+2600),(X+sd*260,GY+2600),(X+sd*120,GY+900),(X-sd*30,GY+420)]);fs(c,mix('6e3f4e','4a3350',storm(t)),14)
        poly(c,[(X-sd*20,GY-10),(X+sd*2000,GY-60),(X+sd*2000,GY+60),(X-sd*8,GY+70)]);fs(c,h('7dbb5a'),12)
        rr(c,X+sd*70-45,GY-1130,90,1130,12);fs(c,h('8a5a3c'),13);rr(c,X+sd*70-62,GY-1160,124,54,12);fs(c,h('a87148'),12)
    rope(c,[(x,cabley(x)+.35*wave(x,t)) for x in xs],16)
    for i,x in enumerate(range(200,960,170)):   # frayed wires
        y=cabley(x)+.35*wave(x,t);s=-1 if i%2 else 1;c.move_to(x,y);c.curve_to(x+30*s,y-20,x+60*s,y-60,x+(50+14*math.sin(t*9+i))*s,y-88);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgb(*INK);c.set_line_width(13);c.stroke_preserve();c.set_source_rgb(*h('a8937c'));c.set_line_width(6);c.stroke()
    for x in xs[1::2]:q=(x,cabley(x)+.35*wave(x,t));line(c,[q,(x,dy(x,t))],INK,13);line(c,[q,(x,dy(x,t))],h('a08b74'),6)
    for sd in(-1,1):
        p=[]
        for i in range(14):
            f=i/13;p.append((CX+sd*(L-f*170)+sd*math.sin(t*(1.7+3*amp(t))+f*3)*(16+60*storm(t))*f,GY-1000+f*1150))
        rope(c,p,18,'9b8672')
    if hold:rope(c,hold,20,'9b8672')
    for i,x in enumerate(range(int(CX-L),int(CX+L),76)):
        if abs(x+38-GAPX)<40:continue
        a=math.atan((dy(x+76,t)-dy(x,t))/76)
        with at(c,x+38,dy(x+38,t),1,1,a+(.03 if i%3==0 else 0)):rr(c,-35,0,70,34,6);fs(c,h('b07a4a' if i%2 else 'c08a56'),8);line(c,[(-20,14),(14,14)],h('8a5a35'),4)
def jolt(t,t0,a=34):
    u=t-t0;return (0,0) if u<0 or u>.7 else (a*math.exp(-u*6)*math.sin(u*75),a*.7*math.exp(-u*6)*math.cos(u*62))
def sweat(c,x,y,t):
    for i in range(3):
        s=(t*1.3+i*.33)%1;X=x+(-1 if i%2 else 1)*(120+40*s);Y=y-60-90*s+190*s*s
        c.move_to(X,Y-16);c.curve_to(X+14,Y+4,X+10,Y+16,X,Y+16);c.curve_to(X-10,Y+16,X-14,Y+4,X,Y-16);c.close_path();fs(c,(*h('8fd9f5'),1-s*.6),5)
def shot(c,t,z,cx,cy,bk=None,bo=None,eg=None,j=(0,0),hold=None,over=None,under=None):
    canyon(c,t,cx-540)
    c.save();c.translate(540+j[0],960+j[1]);c.rotate(sway(t));c.scale(z,z);c.translate(-cx,-cy)
    if under:under(c)
    bridge(c,t,hold);lean=-sway(t)*1.2
    if eg:x,st=eg;egg(c,x,dy(x,t)-66,.78,st,t)
    if bk is not None:brick(c,BX,dy(BX,t)+4,1,t=t,**{'tilt':lean,**bk})
    if bo is not None:bolt(c,OX,dy(OX,t)+4,1.02,t=t,**{'tilt':lean,**bo})
    if over:over(c)
    c.restore()
    if storm(t)>0:gusts(c,t,storm(t))
def plaque(c,x,y,s,r=0):
    with at(c,x,y,s,None,r):
        rr(c,-330,-210,660,420,34);fs(c,h('c9973e'),16);rr(c,-296,-176,592,352,22);fs(c,h('e8bb5c'),8)
        for a in(-300,300):
            for b in(-180,180):el(c,a,b,14,14);fs(c,h('8a6424'),6)
        text(c,'BUILT BY',0,-88,76,h('6b4a16'),0);text(c,'BRICK',0,122,190,h('6b4a16'),0)
def card(c,x,y,k,L_,col,sub,s=1,r=0):
    if k>0:
        with at(c,x,y,k*s,None,r):rr(c,-190,-190,380,380,60);fs(c,h(col),18);text(c,L_,0,92,300,(1,1,1),0);text(c,sub,0,166,58,(1,1,1),0)
def bolts_fly(c,x,y,t,t0):
    u=t-t0
    if 0<=u<1.1:
        for i,(a,b) in enumerate(((-420,-900),(260,-1050),(520,-760))):
            with at(c,x+a*u,y+b*u+1500*u*u,1,1,u*14+i):rr(c,-9,-6,18,44,5);fs(c,h('9aa3b2'),7);poly(c,[(-22,-12),(-12,-26),(12,-26),(22,-12),(12,2),(-12,2)]);fs(c,h('c3cad4'),7)

def fallbg(c,t,sp=2600):
    g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,*h('4a4f80'));g.add_color_stop_rgb(1,*h('2a2140'));c.set_source(g);c.paint()
    for sd in(-1,1):
        for k,(col,w,f) in enumerate((('62506f',330,.45),('46385a',210,1))):
            p=[(540+sd*900,-300)]
            off=(t*sp*f)%400
            for i in range(-1,8):y=i*400-off;p+=[(540+sd*(540-w),y),(540+sd*(540-w+70),y+190),(540+sd*(540-w-26),y+210)]
            p.append((540+sd*900,H+400));poly(c,p);fs(c,h(col),12 if k else 0)
    r=np.random.default_rng(3)
    for i in range(26):
        x=r.random()*W;y=(r.random()*2400-t*(sp*1.7+r.random()*900))%2500-300;line(c,[(x,y),(x,y+130+r.random()*220)],(1,1,1,.28),6)
def catcher(c,x,y,s,t,eg=None,mood='up',mo='smile',rope_top=True,arm=0):
    """Brick on the rope, upside-down helmet held out as a basket"""
    if rope_top:rope(c,[(x-150*s,-300),(x-152*s+8*math.sin(t*6),y-300*s),(x-150*s,y-120*s)],20,'9b8672')
    hx,hy=x+205*s,y-150*s+arm
    brick(c,x,y,s,mood,mo,((-150,-110),(150,-55+arm/s)),(.8,.2),t,leg=.8*math.sin(t*5))
    if eg:egg(c,hx,hy-62*s,.62*s,eg,t)
    with at(c,hx,hy,s,-s):
        c.new_sub_path();c.arc(0,0,92,P,2*P);c.close_path();fs(c,ORG);rr(c,-120,-8,240,26,13);fs(c,ORG)
def frame_square(c,x,y,s,k,tri=False,cols=('c3cad4','c3cad4')):
    d=150*s*k
    if tri:p=[(x-170*s,y),(x+170*s,y),(x,y-300*s)]
    else:
        hh=math.sqrt(max(1,(300*s)**2-d*d*2.9));p=[(x-150*s,y),(x+150*s,y),(x+150*s+d*1.7,y-hh),(x-150*s+d*1.7,y-hh)]
    q=p+[p[0]]
    line(c,q,INK,46*s);line(c,q,h(cols[0]),30*s)
    for a in p:el(c,*a,27*s,27*s);fs(c,h('6d7685'),9);el(c,*a,9*s,9*s);fs(c,INK,0)
    return p
def arrow(c,x,y,s=1,col=YEL):poly(c,[(x-150*s,y-26*s),(x-60*s,y-26*s),(x-60*s,y-62*s),(x+10*s,y),(x-60*s,y+62*s),(x-60*s,y+26*s),(x-150*s,y+26*s)]);fs(c,col,11)
def house(c,x,y,s,k=0,t=0):
    """Brick's house: everything crooked. k = collapse 0..1"""
    with at(c,x,y,s,s,.05*math.sin(t*5)*(1-k)-.05):
        c.save();c.transform(C.Matrix(1,0,.16+.04*math.sin(t*4)-.5*k,1-.62*k,0,0))
        rr(c,-230,-400,460,400,10);fs(c,h('d9705a'),14)
        for i in range(7):
            line(c,[(-226,-52-i*56),(226,-52-i*56)],h('b34a38'),7)
            for q in(-140,-10,120):line(c,[(q+(40 if i%2 else 0),-i*56),(q+(40 if i%2 else 0),-52-i*56)],h('b34a38'),7)
        with at(c,-50,-2,1,1,.1):rr(c,-55,-190,110,190,8);fs(c,h('7a4a2c'),12);el(c,34,-90,9,9);fs(c,YEL,5)
        with at(c,120,-270,1,1,-.22):rr(c,-58,-58,116,116,6);fs(c,h('9fd8f0'),12);line(c,[(0,-58),(0,58)],INK,9);line(c,[(-58,0),(58,0)],INK,9)
        with at(c,-140,-290,1,1,.3):rr(c,-44,-44,88,88,6);fs(c,h('9fd8f0'),12)
        with at(c,30,-390,1,1,.13):poly(c,[(-310,0),(-30,-230),(290,0)]);fs(c,h('5b4a6e'),14)
        with at(c,190,-520,1,1,.3+.1*math.sin(t*7)):rr(c,-34,-90,68,120,6);fs(c,h('b34a38'),11)
        c.restore()
def confetti(c,t,t0,n=46):
    r=np.random.default_rng(6);u=t-t0
    if u<0:return
    for i in range(n):
        x=r.random()*W+60*math.sin(t*3+i);y=-150-r.random()*900+u*(900+r.random()*500);
        with at(c,x,y,1,math.cos(t*9+i),t*4+i):rr(c,-14,-9,28,18,3);fs(c,h(('ffc928','ff5a45','3fd0c3','6aa8ff','ffffff')[i%5]),0)
def bridge1950(c,t,u):
    g=C.LinearGradient(0,0,0,H);[g.add_color_stop_rgb(p,*h(k)) for p,k in((0,'5cb8ee'),(.65,'cdeefd'),(1,'cdeefd'))];c.set_source(g);c.paint()
    el(c,860,560,90,90);fs(c,h('fff0a8'),0)
    for i in range(4):puff(c,(i*330+t*26)%1600-250,560+50*(i%2),95,.8)
    for i in range(6):el(c,i*230-60,1290,220,120+40*(i%3));fs(c,h('4d8f63' if i%2 else '3f7c55'),0)
    c.rectangle(0,1290,W,H);fs(c,h('2f86b3'),0)
    for i in range(12):line(c,[((i*190-t*60)%1300-150,1330+i*40),((i*190-t*60)%1300-50,1330+i*40)],(1,1,1,.35),7)
    G='8fbf9f';TX=(170,910)
    for x in TX:
        for d in(-42,42):rr(c,x+d-17,560,34,800,6);fs(c,h(G),10)
        for y in(620,760,900):
            line(c,[(x-40,y),(x+40,y+120)],INK,19);line(c,[(x+40,y),(x-40,y+120)],INK,19);line(c,[(x-40,y),(x+40,y+120)],h(G),9);line(c,[(x+40,y),(x-40,y+120)],h(G),9)
        rr(c,x-90,1330,180,90,14);fs(c,h('b9b2a4'),11)
    cab=lambda x:610+(1-((x-540)/370)**2)*330 if 170<=x<=910 else 610+(abs(x-540)-370)*1.7
    line(c,[(x,cab(x)) for x in range(-20,1101,20)],INK,20);line(c,[(x,cab(x)) for x in range(-20,1101,20)],h(G),10)
    for x in range(-10,1100,45):line(c,[(x,cab(x)),(x,1030)],INK,5)
    tr=W_('real',9)-.05;hot=ease((t-tr)/.3)
    y0,y1=1030,1130;xs=list(range(-60,1150,90))
    for i,x in enumerate(xs[:-1]):
        a,b=((x,y1),(x+45,y0));d=(x+90,y1)
        if hot>0:poly(c,[a,b,d]);c.set_source_rgba(*YEL,hot*(.9 if (i+int(t*6))%2 else .55));c.fill()
        line(c,[a,b,d],INK,19);line(c,[a,b,d],mix(G,'fff3c4',hot),10)
    for y in(y0,y1):line(c,[(-20,y),(W+20,y)],INK,26);line(c,[(-20,y),(W+20,y)],h(G),14)
    for i in range(4):
        x=(t*210+i*340)%1400-160;rr(c,x,y0-46,104,34,10);fs(c,h(('e2492f','ffc928','3f78e0','f4f4f4')[i]),8);rr(c,x+22,y0-72,56,30,9);fs(c,h('cfe9f5'),8);[(el(c,x+q,y0-12,12,12),fs(c,INK,0)) for q in(24,80)]
FALL=0;MADE=W_('soft',8)-.08;LAND=W_('soft',10)-.02
CUT=[('fall',0),('b1',S('b1')-.06),('leap',S('k1')-.05),('hard',S('soft')-.12),('catch',MADE),('k2',S('k2')-.1),('tie',S('tri')-.1),('push',S('push')-.08),('b2',S('b2')-.1),('real',S('real')-.1),('k3',S('k3')-.1),('house',S('b3')-.08)]
CRASH=E.T-.62
def anchorpt(t):return CX+40,dy(CX+40,t)
def draw(c,t):
    j=max(i for i,(a,b) in enumerate(CUT) if b<=t);n,a=CUT[j];b=CUT[j+1][1] if j+1<len(CUT) else E.T;u=t-a;p=u/(b-a);tk=talk(t);bl=(t%2.6)<.1
    if n=='fall':
        fallbg(c,t);s=1.9-.25*p;egg(c,540+50*math.sin(t*4),850+40*math.sin(t*6),s,'scared',t,(0,.9),-.5+t*2.6)
        q=W_('hook',4)-.05
        if t<q:pop(c,'THE EGG!',540,300,220,t,0,YEL,r=-.05)
        else:
            v=max(0,3-(t-q)*.95);pop(c,f'{v:.1f}s',540,300,300,t,q,h('ff6a52'),r=0)
    elif n=='b1':
        gy=lambda c:egg(c,GAPX,dy(GAPX,t)+330+700*u,.6,'scared',t,(0,-.8),u*5)
        ex=lerp(OX-60,BX+190,ease((u-.35)/.5))
        shot(c,t,lerp(1.02,1.12,p),GAPX+60,GY-150,dict(mood='sad',mo='o',look=(.5,.9),arms=((-150,-60),(165,-90-60*ease((u-.4)/.4)))),dict(mood='sad',mo=('o',max(.2,tk)),arms=((-190,-120),(150,-60)),look=(-.8,.2)),hold=[(OX+260,GY-900),(OX+160,GY-420),((ex+OX)/2+90,GY-330-90*math.sin(cl((u-.35)/.5)*P)),(ex,GY-190)],under=gy)
    elif n=='leap':
        rays(c,540,1000,('5a63a8','4a5296'),t*3);k=ease(u/.35)
        x,y=lerp(180,560,k),lerp(700,1230,k)-260*math.sin(cl(u/1.2)*P)+90*u
        rope(c,[(x-200,-60),(x-190,y-600),(x-165,y-330)],22,'9b8672')
        for i in range(12):
            an=-2.2+i*.13;q=(t*3+i*.37)%1;line(c,[(x-300-500*q,y-500-300*q+i*50),(x-420-560*q,y-560-340*q+i*50)],(1,1,1,.5),8)
        brick(c,x,y,1.75,'mad',('laugh',tk) if tk<.12 else ('o',tk),((-120,-250),(190,-120)),(.7,.5),t,leg=1.8*math.sin(t*9),tilt=.38)
        if t>N('k1')-.02:pop(c,'GO BRICK!',540,330,170,t,N('k1')-.02,YEL,r=-.05)
    elif n=='hard':
        rays(c,540,900,('ff7a5c','ff6247'),t);hit=W_('soft',5)-.1;y=lerp(250,1190,cl((t-a)/(hit-a))**2)
        rr(c,-20,1290,W+40,80,8);fs(c,h('8a93a3'),16);c.rectangle(-20,1370,W+40,600);fs(c,h('6d7685'),0)
        if t<hit:
            egg(c,540,y,1.5,'scared',t,(0,.9))
            for q in(-150,150,0):line(c,[(540+q,y-190-abs(q)*.2),(540+q,y-330)],(1,1,1,.7),13)
        else:
            jj=jolt(t,hit,30);c.save();c.translate(*jj);egg(c,540,1215,2.0,'yolk',t);c.restore()
            if t<hit+.28:star(c,540,1150,330*back((t-hit)/.1),12,YEL,.2)
        pop(c,'HARD CATCH',540,240,170,t,W_('soft',2)-.05,(1,1,1),r=-.03)
        if t>=hit:pop(c,'CRACK!',540,560,220,t,hit,YEL,r=.06)
    elif n=='catch':
        fallbg(c,t,lerp(1700,120,ease((t-LAND)/1.4)));dn=max(0,t-LAND);dr=330*(1-math.exp(-dn*1.5));by=1010+dr
        if t<LAND:
            yy=lerp(120,by-1.45*212,cl((t-MADE)/(LAND-MADE))**1.4);catcher(c,430,by,1.45,t,None,'mad','flat');egg(c,430+205*1.45,yy,.9,'scared',t,(0,.9))
        else:catcher(c,430,by,1.45,t,'ok' if dn>.5 else 'scared','up' if dn>.5 else 'mad','smile' if dn>.5 else 'flat',arm=70*(1-math.exp(-dn*3)))
        for i in range(3):
            if dn>.1:arrow_y=560+((t*1.1+i/3)%1)*420;poly(c,[(955-34,arrow_y),(955+34,arrow_y),(955,arrow_y+44)]);fs(c,(1,1,1,.8),7)
        pop(c,'SOFT CATCH',540,240,170,t,W_('soft',11)-.05,h('8ff0c4'),r=-.03)
        if t>W_('soft',13)-.1:
            with at(c,540,400,back((t-W_('soft',13)+.1)/.2)):rr(c,-370,-52,740,104,52);fs(c,(1,1,1),12);text(c,'MORE TIME = LESS FORCE',0,28,76,INK,0)
    elif n=='k2':
        canyon(c,t);w=.13*math.sin(t*3.2)
        with at(c,560,-200,1,1,w):catcher(c,-60,1560,1.5,t,'ok','up',('smile',max(.1,tk)))
        gusts(c,t,.7);pop(c,'GOT HIM!',620,330,190,t,S('k2')+.05,YEL,r=.05,hold=.75)
    elif n=='tie':
        tr=W_('tri',12)-.1;hot=ease((t-tr)/.25);z=lerp(.60,.66,p)
        A=lambda:anchorpt(t);cl_=(CX-L+330,GY+800);k=ease((t-a)/.6)
        def und(c):
            ax,ay=A();cx_,cy_=cl_;crn=(CX-L+20,GY+40)
            if hot>0:poly(c,[(ax,ay+20),cl_,crn]);c.set_source_rgba(*YEL,.62*hot+.12*math.sin(t*12)*hot);c.fill()
        def ov(c):
            ax,ay=A();e=(lerp(ax,cl_[0],k),lerp(ay+20,cl_[1],k));sl=(1-ease((t-a-.6)/.4))*70
            rope(c,[(ax,ay+20),((ax+e[0])/2,(ay+e[1])/2+sl),e],30,'b59a80')
            el(c,ax,ay+18,34,34);fs(c,h('9aa3b2'),12)
            if k>.9:el(c,cl_[0],cl_[1],44,44);fs(c,h('9aa3b2'),13);el(c,cl_[0],cl_[1],16,16);fs(c,INK,0)
            if hot>0:
                q=[(ax,ay+20),cl_,(CX-L+20,GY+40),(ax,ay+20)];line(c,q,INK,44);line(c,q,YEL,26)
        c.save();canyon(c,t);c.restore()
        c.save();c.translate(540,960);c.rotate(sway(t)*.7);c.scale(z,z);c.translate(-(CX-560),-(GY+60))
        bridge(c,t);und(c);ov(c)
        brick(c,CX+130,dy(CX+130,t)+4,1.0,'up','smile',((-150,-60),(150,-190)),(-.5,.2),t);egg(c,CX-90,dy(CX-90,t)-66,.8,'ok',t)
        c.restore()
        bolt(c,190,1395,.98,'mad' if t<tr else 'up',('flat' if t<tr else 'smile'),((60,-60),(110,-90-70*abs(math.sin(t*9)))) if t<tr else ((-110,-190),(110,-190)),(.7,-.5),t)
        c.rectangle(0,1395,330,H);fs(c,h('4a3350'),12)
        gusts(c,t,.6);pop(c,'B: TIE IT DOWN',540,250,150,t,W_('tri',2)-.1,h('8ff0c4'),r=-.02,hold=max(.1,tr-W_('tri',2)+.1));pop(c,'TRIANGLE!',540,250,210,t,tr,YEL,r=-.03)
    elif n=='push':
        c.rectangle(0,0,W,H);fs(c,h('16304a'),0)
        for i in range(0,W+1,90):line(c,[(i,0),(i,H)],(1,1,1,.05),3)
        for i in range(0,H+1,90):line(c,[(0,i),(W,i)],(1,1,1,.05),3)
        f=W_('push',4)-.05;t2=S('push')+1.76-.08;hd=W_('push',9)-.05
        k=ease((t-f)/.35);wob=(.06*math.sin(t*22)*math.exp(-(t-f-.3)*4) if t>f+.3 else 0)
        frame_square(c,540,700,1.05,cl(k*1.02+wob*k,0,1.05),cols=('ff8a72','') if t>f else ('c3cad4',''))
        push1=ease((t-S('push'))/.5);arrow(c,lerp(130,330,push1)+150*k*1.0,430+150*k,1.1)
        line(c,[(90,760),(990,760)],INK,12);line(c,[(90,1330),(990,1330)],INK,12)
        if t>f:text(c,'FOLDS',820,300,140,h('ff6a52'),20)
        if t>=t2:
            sh=5*math.sin(t*60)*(t<hd+.1);frame_square(c,540+sh,1270,1.12,0,True,cols=('ffd84d',''))
            pr=ease((t-t2)/.4);arrow(c,lerp(150,395,pr)+8*math.sin(t*40),1100,1.1)
            if t>hd:text(c,'HOLDS',850,960,140,h('8ff0c4'),20)
    elif n=='b2':
        z=lerp(.98,1.08,p);up=((-150,-200-30*abs(math.sin(t*9))),(150,-200-30*abs(math.sin(t*9))))
        shot(c,t,z,GAPX+60,GY-230,dict(mood='up',mo='laugh',arms=((-160,-60),(160,-190))),dict(mood='up',mo=('laugh' if tk<.12 else ('smile',tk)),arms=up),eg=(EX,'ok'));confetti(c,t,W_('b2',3)-.1)
        pop(c,'IT WORKS!',540,360,200,t,W_('b2',3)-.05,YEL,r=-.04)
    elif n=='real':
        c.save();z=1.0+.05*p;c.translate(540,960);c.scale(z,z);c.translate(-540,-960);bridge1950(c,t,u);c.restore()
        k=back((t-W_('real',6)+.05)/.2)
        if k>0 and t>W_('real',6)-.05:
            with at(c,540,230,k):text(c,'1950',0,60,230,(1,1,1),24)
        if t>W_('real',12)-.05:pop(c,'STILL STANDING',540,420,130,t,W_('real',12)-.05,YEL,r=-.02)
    elif n=='k3':
        q=W_('k3',5)-.05;canyon(c,t,k=0)
        for i in range(-1,16):rr(c,i*76+4,1400,70,34,6);fs(c,h('c08a56' if i%2 else 'b07a4a'),8)
        if t<q:brick(c,lerp(540,520,p),1404,1.75,'mad','flat' if tk<.12 else ('flat',tk),((60,-20),(-60,-10)),(-.8+.3*math.sin(t*2),0),t,blink=bl)
        else:
            k=back((t-q)/.25);brick(c,330,1404,1.45,'up',('smile',tk),((-150,-60),(175,-120)),(.7,-.1),t)
            with at(c,790,800,k,None,.05*math.sin(t*4)):
                rr(c,-235,-290,470,580,18);fs(c,h('2f6fb8'),15)
                for i in range(1,6):line(c,[(-230,-290+i*97),(230,-290+i*97)],(1,1,1,.18),4);line(c,[(-235+i*78,-285),(-235+i*78,285)],(1,1,1,.18),4)
                line(c,[(-120,170),(-90,-60),(130,-20),(110,190),(-120,170)],(1,1,1),11);line(c,[(-140,-50),(10,-210),(170,-10)],(1,1,1),11);line(c,[(-30,176),(-22,60),(40,66),(36,182)],(1,1,1),9);text(c,'MY HOUSE',0,262,66,(1,1,1),0)
    elif n=='house':
        bg(c,t=t,road=False);k=ease((t-CRASH)/.25);house(c,700,1335,1.0 if t<CRASH else 1.05,k,t)
        if k>0:[puff(c,700+q*240,1250-40*abs(q),150*k,.9,h('e9dccb')) for q in(-1.2,-.5,.4,1.1)]
        x=230;bolt(c,x,1345,1.12,'sad',('o',tk) if t<CRASH else 'o',((-140,-170+30*math.sin(t*16)),(140,-170-30*math.sin(t*16))),(.8,0) if u<.8 else (0,0),t)
        q=W_('b3',2)-.05
        if t>=q:
            pr=.07*math.exp(-(t-q-.55)*14) if t>q+.55 else 0
            with at(c,540,330,back((t-q)/.2)*(1-pr+.02*math.sin(t*8))):rr(c,-330,-90,660,180,90);fs(c,h('ff2f2f') if t<q+.55 else h('8d95a1'),16);text(c,'SUBSCRIBE' if t<q+.55 else 'SUBSCRIBED',0,46,124 if t<q+.55 else 112,(1,1,1),0)
            if t<q+.75:
                hx=lerp(820,650,ease((t-q)/.5));hy=lerp(640,370,ease((t-q)/.5))
                with at(c,hx,hy,1.5):poly(c,[(0,0),(0,70),(17,55),(29,84),(43,78),(31,50),(54,48)]);fs(c,(1,1,1),9)
        if t>=CRASH:star(c,700,1120,max(1,260*back((t-CRASH)/.12)*max(0,1-(t-CRASH)*2.4)),12,YEL,.2);pop(c,'CRASH!',700,800,210,t,CRASH,YEL,r=.06)
def load(n,g=1):
    x,r=sf.read(f'sfx/{n}.wav');x=x if x.ndim==1 else x.mean(1);x=x/np.abs(x).max()
    return x*g
def sound():
    s=Snd(E.T,5);q=np.arange(s.N)/SR;ci=int(CALM*SR)
    gate=np.clip((CALM+.5-q)/.6,0,1);v0=load('vent');vv=np.tile(np.concatenate([v0,v0[::-1]]),6)[:s.N]
    wind=vv*gate*.34*(.7+.3*np.sin(q*4.3))
    beat=np.zeros(s.N);t=0
    def put(t,a,g):
        i=int(t*SR);e=min(s.N,i+len(a))
        if e>i:beat[i:e]+=a[:e-i]*g
    n=0;st=60/122/2
    while t<E.T:
        win=t>CALM;r=[0,0,-4,-2][(n//16)%4] if not win else [3,3,-2,5][(n//16)%4];sc=[0,3,7,12,7,3,8,7] if not win else [0,4,7,12,16,12,7,4]
        if n%2==0:z=s.q(.3);put(t,np.sin(2*P*55*2**(r/12)*z)*np.exp(-z*8)+.35*np.sin(2*P*110*2**(r/12)*z)*np.exp(-z*10),.9)
        z=s.q(.2);put(t,np.sin(2*P*220*2**((r+sc[n%8])/12)*z)*np.exp(-z*18),.34 if win else .30)
        z=s.q(.05);put(t,s.f(s.n(.05),[5000,12000])*np.exp(-z*90),.22 if n%2 else .1);t+=st;n+=1
    g=np.ones(s.N);h0=int((W_('soft',5)-.1)*SR);g[h0:int((MADE)*SR)]=.15;g[int(CRASH*SR):]=0
    s.mus=beat*.17*g+wind*.55
    def snd(n,t,g=1,d=None,f0=0):
        x=load(n);x=x[int(f0*SR):];x=x[:int(d*SR)] if d else x
        k=min(len(x),2400);x=x.copy();x[-k:]*=np.linspace(1,0,k);s.add(t,x,g)
    snd('tonnerre',.0,.75,3);z=s.q(2.2);s.add(.02,np.sin(2*P*(1500*z-290*z*z))*.22*np.linspace(.2,1,len(z)),.8)
    q=W_('hook',4)
    for i in range(4):s.popp(q+i*.33,.55,900)
    s.whoosh(S('b1')+.3,.5,.8);s.whoosh(S('k1')-.02,.8,1.1);s.boom(S('k1')+.02,.8);s.ding(N('k1'),.5)
    hit=W_('soft',5)-.1;s.whoosh(hit-.8,.8,.7);snd('oeuf',hit-.08,1.7);s.boom(hit,.9);s.splat(hit+.02,.8)
    s.whoosh(MADE,.6,.7);s.popp(LAND,.7,240);s.ding(LAND+.5,.7);s.popp(W_('soft',13)-.1,.4)
    s.ding(S('k2')+.05,.6);snd('bois',S('k2')+.6,.5,1.4,.6)
    s.whoosh(S('tri')-.05,.5,.6);tr=W_('tri',12)-.1
    x=S('tri')+.55
    while x<tr:s.clang(x,.28,.35);x+=.35
    snd('bois',S('tri')+1.2,.45,1.6,.9);s.boom(tr,.7);s.ding(tr,.8)
    f=W_('push',4)-.05;s.popp(S('push'),.5);s.whoosh(f,.4,.6);s.clang(f+.3,.4,.4);s.popp(S('push')+1.7,.5);s.boom(W_('push',9)-.05,.8);s.ding(W_('push',9)-.05,.7)
    s.ding(W_('b2',3)-.05,.9);s.popp(W_('b2',3),.6);s.popp(W_('b2',3)+.12,.5,700)
    s.boom(W_('real',6)-.05,.5);s.ding(W_('real',9)-.05,.6);s.popp(W_('real',12),.5)
    s.popp(W_('k3',5),.5);s.whoosh(W_('k3',5)-.1,.3,.5);snd('bois',S('b3')-.05,.6,1.9,.5)
    qq=W_('b3',2)-.05;s.popp(qq,.6);s.popp(qq+.55,.9,900);s.ding(qq+.58,.8)
    s.crunch(CRASH,.7,1.3);s.boom(CRASH,1.4);s.clang(CRASH+.1,.4,.5)
    v=np.pad(V,(0,max(0,s.N-len(V))))[:s.N];e=np.convolve(np.abs(v[::480]),np.ones(14)/14,'same');du=1-.6*np.clip(np.repeat(e,480)[:s.N]*9,0,1);du=np.pad(du,(0,s.N-len(du)),mode='edge')
    x=np.tanh((v*1.15+s.x*.42*(.5+.5*du)+s.mus*du)*1.1);sf.write('ep04_mix.wav',np.stack([x,x],1)/np.abs(x).max()*.9,SR)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='t':
        ts=[float(x) for x in sys.argv[2:]] or [.05,1.0,1.9,2.6,3.3,4.0,4.7,5.5,6.6,W_('soft',5)+.05,MADE-.1,LAND-.15,LAND+.3,9.6,10.7,11.9,12.7,13.6,15.4,16.5,17.5,18.3,19.6,20.6,21.9,23.2,25.0,26.6,28,30.4,W_('b3',2)+.2,CRASH+.12]
        E.sheet(draw,ts,'sheet.jpg',cols=8)
    if m in'sr':sound()
    if m=='r':E.render(draw,'ep04_mix.wav','ep04.mp4')
