import sys,engine
from engine import *
import soundfile as sf
E=Ep('ep03');S,N=E.st,E.en
E.caps=[];WT={}
for g in E.segs:
    w=g['text'].split();ts=list(g['words'])
    WT[g['id']]=list(zip(w,ts))
    if 'nineteen' in w:
        k=w.index('nineteen');w[k:k+2]=['1940,'];ts.pop(k+1)
    b=[]
    for i,(x,t0) in enumerate(zip(w,ts)):
        b.append((x,t0))
        if (len(b)>=3 and x.lower() not in('or','a')) or x[-1] in'.!?' or (x[-1]==',' and len(b)>1) or i==len(w)-1:
            e=ts[i+1] if i<len(w)-1 else g['end']+.12;E.caps.append((b,b[0][1],e));b=[]
def W_(i,n):return WT[i][n][1]
V,_=sf.read('ep03_voice.wav')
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
SN=.12;WIND=W_('pick',9)-.05;DROP=W_('vote',6)+.1
CX=540;L=1500
GAPX=int(CX-L)+76*20-38;BX,OX,EX=GAPX-205,GAPX+330,GAPX+125
def amp(t):
    if t<WIND:return .10+.9*math.exp(-t*2)*.5
    return min(1,.25+(t-WIND)*.32)
def ph(t):return t*4.3
def wave(x,t):return 62*amp(t)*math.sin(ph(t))*math.cos((x-BX)/1300*2*P)
def dy(x,t):return GY+75*(1-((x-CX)/L)**2)+wave(x,t)
def sway(t):return amp(t)*.075*math.sin(ph(t)*.5+.6)
def cabley(x,top=1080,low=400):u=(x-CX)/L;return GY-low-(top-low)*u*u
def storm(t):return ease((t-WIND)/1.2)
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
def eggpos(t):
    if t>=DROP:
        u=t-DROP;k=ease(u/.18);return lerp(EX-28,GAPX,k),dy(EX,t)-66+760*max(0,u-.12)**2,-u*7
    s=(18*math.sin(ph(t))*amp(t)-10*storm(t)) if t>WIND else 0
    return EX+s,dy(EX+s,t)-66,s*.012
def shot(c,t,z,cx,cy,bk,bo,eg='scared',j=(0,0),hold=None):
    canyon(c,t,cx-540)
    c.save();c.translate(540+j[0],960+j[1]);c.rotate(sway(t));c.scale(z,z);c.translate(-cx,-cy);bridge(c,t,hold)
    x,y,r=eggpos(t);egg(c,x,y,.78,eg,t,(-.6,.2) if t>WIND else (0,0),r+(.05*math.sin(t*20)))
    lean=-sway(t)*1.2
    brick(c,BX,dy(BX,t)+4,1,t=t,**{'tilt':lean,**bk});bolt(c,OX,dy(OX,t)+4,1.02,t=t,**{'tilt':lean,**bo})
    if bk.get('mood')=='sad':sweat(c,BX,dy(BX,t)-290,t)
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
# swing diagram: amplitude steps up at each push
S0=S('swing')-.08;SW=3.9
def sw_amp(u):
    n=int(u*SW/(2*P)+.25);f=(u*SW/(2*P)+.25)%1;a=lambda i:min(.86,.14+.18*i);return lerp(a(max(0,n-1)),a(n),ease(f*3))
def swing(c,t):
    u=t-S0;g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,*h('19304f'));g.add_color_stop_rgb(1,*h('2b5876'));c.set_source(g);c.paint()
    for i in range(0,W+1,90):line(c,[(i,0),(i,H)],(1,1,1,.05),3)
    for i in range(0,H+1,90):line(c,[(0,i),(W,i)],(1,1,1,.05),3)
    c.rectangle(0,1340,W,H);fs(c,h('3f8f5a'),0);line(c,[(0,1340),(W,1340)],INK,12)
    px,py,ln=640,420,690;A=sw_amp(u);th=-A*math.cos(u*SW)
    for sg in(-1,1):limb(c,[(px+sg*40,py-20),(px+sg*330,1340)],h('d9503a'),24)
    limb(c,[(px-90,py-20),(px+90,py-20)],h('d9503a'),30)
    for q in(-A,A):
        pts=[(px+ln*math.sin(q*i/16),py+ln*math.cos(q*i/16)) for i in range(17)]
        for a,b in list(zip(pts,pts[1:]))[::2]:line(c,[a,b],(1,.85,.3,.8),8)
    with at(c,px,py,1,1,-th):
        for sg in(-1,1):line(c,[(sg*46,0),(sg*46,ln)],INK,13);line(c,[(sg*46,0),(sg*46,ln)],h('cfd6de'),6)
        egg(c,0,ln-74,.95,'ok' if A<.6 else 'scared',t);rr(c,-78,ln,156,30,10);fs(c,h('c08a56'),10)
    f=(u*SW/(2*P))%1;push=math.exp(-min(f,1-f)*14)
    bolt(c,150,1344,.86,'up','laugh' if push>.3 else 'smile',((-90,-40),(110+90*push,-130)),(.8,-.2),t,tilt=.1*push)
    if push>.25:
        x=255+70*push;y=1150;poly(c,[(x,y-24),(x+90,y-24),(x+90,y-58),(x+160,y),(x+90,y+58),(x+90,y+24),(x,y+24)]);fs(c,YEL,11)
    a,b=W_('swing',8)-.05,W_('swing',15)-.05
    if t>=b:pop(c,'HUGE SWING',540,220,170,t,b,h('ff8a5c'),r=-.03)
    elif t>=a:pop(c,'SMALL PUSH',540,220,150,t,a,(1,1,1),r=-.03)
def tacoma(c,t):
    u=t-(S('tac')-.08);brk=W_('tac',9)-.05;q=max(0,t-brk);r=np.random.default_rng(int(t*12))
    g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,*h('b9ad95'));g.add_color_stop_rgb(1,*h('6f6654'));c.set_source(g);c.paint()
    c.save();c.translate(r.random()*5,r.random()*7)
    for i in range(5):puff(c,(i*300+t*190)%1700-300,330+70*(i%2),150,.35,h('e4dac4'))
    c.rectangle(-20,1270,W+40,900);fs(c,h('5d5647'),0)
    for i in range(9):line(c,[((i*170+t*120)%1300-150,1310+i*22),((i*170+t*120)%1300-40,1310+i*22)],h('8b8270'),6)
    A=min(1,.35+u*.28);w=t*8
    def yy(x,s):return 1010+A*120*math.sin(w)*math.sin((x-540)/420*P)*(1 if s else -1)
    for x in(130,950):
        for d in(-34,34):rr(c,x+d-15,470,30,900,6);fs(c,h('3c372d'),8)
        for y in(540,700,860,1140):rr(c,x-50,y,100,22,4);fs(c,h('3c372d'),7)
    cab=lambda x:560+((1-((x-540)/410)**2)*330 if 130<=x<=950 else (130-x if x<130 else x-950)*1.6)
    line(c,[(x,cab(x)) for x in range(-20,1101,20)],h('2c2820'),12)
    for x in range(-20,1101,45):
        if 330<x<760 and q>0:line(c,[(x,cab(x)),(x+20*math.sin(t*9+x),cab(x)+90)],h('2c2820'),4)
        else:line(c,[(x,cab(x)),(x,yy(x,1) if 130<x<950 else 1010)],h('2c2820'),4)
    xs=list(range(-20,1101,20))
    for a,b in zip(xs,xs[1:]):
        m=(a+b)/2;mid=330<m<760;f=(lambda x,s:yy(x,s) if 130<x<950 else 1010+(18 if s else -18))
        if mid and q>0:continue
        poly(c,[(a,f(a,1)-22),(b,f(b,1)-22),(b,f(b,0)+22),(a,f(a,0)+22)]);fs(c,h('8d836c' if f(m,1)>f(m,0) else '4f4839'),5)
    if q>0:
        for i in range(6):
            x=365+i*72
            with at(c,x+30*(i-2.5)*q,1010+(260+90*(i%3))*q+900*q*q,1,1,(i-2.5)*q*1.7):rr(c,-34,-26,68,52,4);fs(c,h('8d836c'),7)
        star(c,540,1010,max(1,230*back(q/.15)*max(0,1-q*1.6)),12,h('efe4c9'),.2)
    c.restore()
    for i in range(3):
        x=r.random()*W;line(c,[(x,0),(x+r.random()*8,H)],(1,1,1,.22),2)
    for i in range(9):el(c,r.random()*W,r.random()*H,3+r.random()*5,3+r.random()*4);fs(c,(.1,.08,.05,.5),0)
    for x in(0,W-64):
        c.rectangle(x,0,64,H);c.set_source_rgb(.08,.07,.06);c.fill()
        for i in range(-1,17):rr(c,x+15,i*120+(t*30%1)*20,34,66,8);fs(c,h('cfc4aa'),0)
    k=back((t-W_('tac',1)+.05)/.2)
    if k>0:
        with at(c,540,230,k):text(c,'1940',0,60,230,h('f6ecd4'),24)
    if t>W_('tac',3)-.05:
        with at(c,540,395,back((t-W_('tac',3)+.05)/.2)):text(c,'42 MPH WIND',0,30,92,YEL,18)
CUT=[('hook',0),('cable',W_('hook',2)-.05),('b1',S('b1')-.06),('k1',S('k1')-.05),('pick',S('pick')-.1),('still',W_('pick',6)-.12),('k2',S('k2')-.12),('swing',S0),('tac',S('tac')-.08),('b2',S('b2')-.12),('k3',S('k3')-.05),('gap',W_('k3',2)-.05),('choice',S('choice')-.12),('vote',S('vote')-.08)]
def draw(c,t):
    j=max(i for i,(a,b) in enumerate(CUT) if b<=t);n,a=CUT[j];b=CUT[j+1][1] if j+1<len(CUT) else E.T;u=t-a;p=u/(b-a);tk=talk(t);bl=(t%2.6)<.1
    up=((-160,-190),(160,-190))
    if n=='hook':
        shot(c,t,lerp(1.02,1.16,ease(p)),GAPX+60,GY-210,dict(mood='sad',mo='o',arms=up,look=(0,-.8)),dict(mood='sad',mo='o',arms=((-140,-210),(140,-210)),look=(0,-.8)),j=jolt(t,SN,46))
        if SN<=t<SN+.3:star(c,540,470,230*back((t-SN)/.12),12,YEL,.2)
        pop(c,'SNAP!',540,430,250,t,SN)
    elif n=='cable':
        canyon(c,t);x0=W_('hook',5)-.05;ct=[a+.12,a+.62]
        c.save();c.translate(540+3*math.sin(t*50),840);c.rotate(-.3);z=1.05+.12*ease(p);c.scale(z,z)
        for i in range(4):
            yy=-45+i*30;q=ct[0] if i==0 else ct[1] if i==3 else 99
            if t<q:line(c,[(-900,yy),(900,yy)],INK,37);line(c,[(-900,yy),(900,yy)],h('a9b1bd' if i%2 else 'c3cad4'),25)
            else:
                e=out((t-q)/.3);sg=-1 if i==0 else 1
                for sd in(-1,1):
                    c.move_to(sd*900,yy);c.curve_to(sd*300,yy,sd*(60+120*e),yy,sd*(110+110*e),yy+sg*(190+30*math.sin(t*14+i))*e);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgb(*INK);c.set_line_width(37);c.stroke_preserve();c.set_source_rgb(*h('c3cad4'));c.set_line_width(25);c.stroke()
                if t-q<.16:star(c,0,yy,110,9,YEL,i)
        for sd in(-1,1):rr(c,sd*470-38,-100,76,200,18);fs(c,h('5b6472'),12)
        c.restore();pop(c,'1 CABLE LEFT',540,330,160,t,x0,h('ff6a52'),r=-.03)
    elif n=='b1':
        canyon(c,t);k=back(u/.2);plaque(c,560,300,.98*max(.01,k),.05*math.sin(t*14)*math.exp(-u*3)-.04)
        c.save();c.translate(540,960);z=lerp(1.3,1.4,p);c.scale(z,z);c.translate(-OX+60,-(GY-215));bridge_only=dy(OX,t)
        for i in range(-9,9):rr(c,OX+i*76-35,GY+72,70,34,6);fs(c,h('c08a56' if i%2 else 'b07a4a'),8)
        bolt(c,OX-60,GY+76,1.02,'sad',('o',max(.2,tk)),((-100,-40),(190,-215)),(.7,-.5) if u<.7 else (-.5,0),t,tilt=-.05);c.restore()
    elif n=='k1':
        f=W_('k1',5)-.05
        shot(c,t,lerp(1.45,1.58,p),BX+45,GY-185,dict(mood='sad' if t<f else 'up',mo=('flat',tk) if t<f else ('smile',tk),arms=((-170,-120-10*math.sin(t*9)),(170,-120-10*math.sin(t*9))) if t<f else ((-150,-30),(165,-190)),look=(.8*math.sin(t*4),-.1) if t<f else (.4,0),blink=bl),dict(mood='mad',mo='flat',look=(-.9,0)),j=jolt(t,f+.55,22))
        bolts_fly(c,640,1330,t,f+.55);pop(c,'PLINK!',760,520,130,t,f+.55,h('ffe2b8'),r=.07)
    elif n=='pick':
        rays(c,540,820,('3fd0c3','2bbdb0'),t);k=back((t-W_('pick',2)+.12)/.22);card(c,540,560,k,'B','128a7e',"DON'T MOVE",1.45,.03*math.sin(t*5))
        if t>W_('pick',2)+.15:
            with at(c,790,330,back((t-W_('pick',2)-.15)/.2)):el(c,0,0,92,92);fs(c,h('46c45a'),14);line(c,[(-42,4),(-10,38),(46,-34)],(1,1,1),24)
        text(c,'YOU PICKED',540,190,130,(1,1,1),20)
        for i in range(-1,16):rr(c,i*76+4,1400,70,34,6);fs(c,h('c08a56'),8)
        brick(c,330,1404,.95,'flat' if 0 else 'n','flat',((-138,-20),(138,-20)),(.3,0),t,blink=bl);bolt(c,770,1404,.95,'n','flat',((-100,-20),(100,-20)),(-.3,0),t,blink=bl);egg(c,560,1335,.7,'ok',t)
    elif n=='still':
        w=t>=WIND;shot(c,t,lerp(1.05,1.16,p) if not w else lerp(1.16,.92,ease((t-WIND)/.8)),GAPX+60,GY-230,dict(mood='n' if not w else 'sad',mo='smile' if not w else 'o',arms=((-138,-20),(150,-200)) if not w else up,look=(.5,0) if not w else (-.9,-.3)),dict(mood='up' if not w else 'sad',mo='smile' if not w else 'o',arms=((-130,-190),(100,-20)) if not w else ((-140,-210),(140,-210)),look=(-.5,0) if not w else (-.9,-.3)),eg='ok' if not w else 'scared')
        pop(c,'WHOOOSH',540,400,190,t,WIND+.12,h('dff1ff'),r=-.05+.02*math.sin(t*20))
    elif n=='k2':
        q=W_('k2',3)
        shot(c,t,lerp(1.2,1.32,p),BX+150,GY-170,dict(mood='sad',mo=('o',max(.15,tk)),arms=((-170,-170+30*math.sin(t*15)),(170,-170-30*math.sin(t*15))),look=(0,0) if t<q else (0,.9)),dict(mood='sad',mo='sad',arms=((-150,-210+40*math.sin(t*13)),(150,-210-40*math.sin(t*13))),look=(-.4,.6)))
    elif n=='swing':swing(c,t)
    elif n=='tac':tacoma(c,t)
    elif n=='b2':
        k=ease(u/.5);x,y=OX+175,dy(OX,t)-300;hd=[(OX+190+i*70,y-20-i*95+40*math.sin(t*5+i*.7)) for i in range(12)]
        shot(c,t,lerp(1.32,1.42,p),OX-15,GY-225,dict(mood='sad',mo='o',look=(.9,-.2)),dict(mood='up',mo=('smile',max(.15,tk)),arms=((-140,-150+30*math.sin(t*10)),(190,-205)),look=(.6,-.3)),hold=[(OX+165,y+190)]+hd)
        if u<1.5:
            with at(c,300,420,max(.01,back((u-.1)/.2))):
                for i in range(8):line(c,[(110*math.cos(i*P/4),110*math.sin(i*P/4)-10),(150*math.cos(i*P/4),150*math.sin(i*P/4)-10)],YEL,14)
                el(c,0,-10,80,80);fs(c,YEL,12);rr(c,-34,62,68,52,10);fs(c,h('9aa3b2'),10)
    elif n=='k3':
        shot(c,t,lerp(1.5,1.62,p),BX+60,GY-190,dict(mood='mad',mo=('o',max(.15,tk)),arms=((-170,-190),(170,-190)),look=(.8,0)),dict(mood='sad',mo='o'))
    elif n=='gap':
        shot(c,t,lerp(1.35,1.6,ease(p)),GAPX+15,GY-60,dict(mood='mad',mo=('o',tk),arms=((-150,-60),(200,30)),look=(.8,.8)),dict(mood='sad',mo='o',look=(-.8,.8)))
        q=W_('k3',4)-.05
        if t>q:
            for i in range(9):
                f=i/8
                if (t-q)>f*.4:el(c,250+f*560,760-330*math.sin(f*P)+250,13,13);fs(c,YEL,7)
            pop(c,'JUMP!',540,480,210,t,q)
    elif n=='choice':
        qa=W_('choice',2)-.06;qb=W_('choice',5)-.06
        if t<qa:shot(c,t,lerp(.9,1.0,p),GAPX+60,GY-230,dict(mood='sad',mo='o',arms=up),dict(mood='sad',mo='o',arms=up))
        else:
            for i,(y0,col,q,L_,lab) in enumerate(((0,('ff7a5c','ff6247'),qa,'A','JUMP!'),(730,('3fd0c3','2bbdb0'),qb,'B','TIE IT DOWN'))):
                c.save();c.rectangle(0,y0,W,730);c.clip();c.save();c.translate(0,y0-540);rays(c,700,900,col,t);c.restore();c.translate(0,y0);yy=640
                for x in range(-1,16):
                    if i==0 and x in(7,8,9):continue
                    rr(c,x*76+4,yy,70,34,6);fs(c,h('c08a56'),8)
                if t>=q:
                    k=back((t-q)/.2)
                    if i==0:
                        f=((t-q)*.75)%1;brick(c,400+520*f,yy+4-150*math.sin(f*P),.78,'sad','o',((-150,-200),(150,-200)),(.8,0),t,tilt=.25*math.cos(f*P)*-1,leg=1.2)
                        if t>qa+.35:
                            with at(c,540,699,back((t-qa-.35)/.2)):rr(c,-235,-26,470,50,25);fs(c,(1,1,1),7);text(c,'IDEA FROM THE COMMENTS',0,16,42,INK,0)
                    else:
                        s=math.sin(t*16);rope(c,[(560,yy-150),(760,yy-60+6*s),(960,yy-10),(1000,yy+60),(1100,yy+130)],18,'9b8672');bolt(c,520,yy+4,.86,'mad','flat',((40,-70+6*s),(75,-50-6*s)),(.7,.3),t,tilt=-.14+.03*s)
                        with at(c,960,yy-5):el(c,0,0,44,44);fs(c,h('9aa3b2'),11);el(c,0,0,18,18);fs(c,INK,0)
                    with at(c,190,330,k):el(c,0,0,150,150);fs(c,(1,1,1),16);text(c,L_,0,88,240,h('d9402b' if i==0 else '128a7e'),0)
                    text(c,lab,660,165 if i else 135,120,(1,1,1),20)
                else:
                    c.rectangle(0,0,W,730);c.set_source_rgba(.08,.09,.15,.72);c.fill();text(c,'?',540,480,360,(1,1,1,.8),0)
                c.restore()
            line(c,[(0,730),(W,730)],INK,18);c.rectangle(0,1460,W,H);c.set_source_rgb(*h('17131f'));c.fill()
    elif n=='vote':
        d=t>=DROP;z=lerp(.86,.95,p) if not d else lerp(.95,1.35,ease((t-DROP)/.35))
        shot(c,t,z,GAPX+60,GY-260 if not d else lerp(GY-260,GY-90,ease((t-DROP)/.35)),dict(mood='sad',mo='o',arms=up,look=(0,0) if not d else (.8,.9)),dict(mood='sad',mo='o',arms=((-140,-210),(140,-210)) if not d else ((-190,-20),(140,-210)),look=(0,0) if not d else (-.8,.9)))
        if not d:
            for i,(x,L_,col,sb) in enumerate(((290,'A','e2492f','JUMP'),(790,'B','159a8c','TIE IT'))):card(c,x,450,back((u-.05-i*.1)/.2)*(1+.06*math.sin(t*10+i*P)),L_,col,sb,1,(-.06,.06)[i])
        else:pop(c,'THE EGG!',540,400,230,t,DROP+.05,YEL,r=-.05)
def sound():
    s=Snd(E.T,5);q=np.arange(s.N)/SR
    k=np.clip((q-WIND)/1.2,0,1);gst=.55+.45*np.sin(q*4.3)
    wind=s.f(s.r.normal(0,1,s.N),[180,700])*.05+s.f(s.r.normal(0,1,s.N),[300,1500])*k*gst*.26
    beat=np.zeros(s.N);t=0
    def put(t,a,g):
        i=int(t*SR);e=min(s.N,i+len(a));beat[i:e]+=a[:e-i]*g
    n=0;st=60/118/2
    while t<E.T:
        r=[0,0,-4,-2][(n//16)%4]
        if n%2==0:z=s.q(.3);put(t,np.sin(2*P*55*2**(r/12)*z)*np.exp(-z*8)+.35*np.sin(2*P*110*2**(r/12)*z)*np.exp(-z*10),.9)
        z=s.q(.2);put(t,np.sin(2*P*220*2**((r+[0,3,7,12,7,3,8,7][n%8])/12)*z)*np.exp(-z*20),.30)
        z=s.q(.05);put(t,s.f(s.n(.05),[5000,12000])*np.exp(-z*90),.22 if n%2 else .1);t+=st;n+=1
    g=np.ones(s.N);a=int(W_('pick',6)*SR);b=int((WIND+.2)*SR);g[a:b]=.08;g[int(DROP*SR):]=.0
    s.mus=beat*.17*g+wind
    def creak(t,d=.5,g=.5,f=95):
        z=s.q(d);ph=2*P*np.cumsum(f*(1+.5*np.sin(z*9)+z*.8))/SR;x=np.sign(np.sin(ph))*(.6+.4*s.r.random(len(z)));s.add(t,s.f(x,[350,1900])*np.sin(P*z/d)**.7,g)
    def snap(t,g=1):
        z=s.q(.7);s.add(t,s.f(s.n(.7),[900,9000])*np.exp(-z*38)*1.6+np.sin(2*P*(900*z-560*z*z))*np.exp(-z*8)*.35+np.sin(2*P*72*z)*np.exp(-z*9)*.9,g)
    snap(SN,1.5);ca=dict(CUT)['cable'];snap(ca+.12,.6);snap(ca+.62,.6);s.boom(W_('hook',5)-.05,.6)
    s.clang(S('b1')-.02,.4,.5);s.boom(S('b1')-.02,.6)
    f=W_('k1',5)+.5;s.ding(f,.5);s.popp(f+.05,.4);creak(f+.1,.5,.4)
    s.whoosh(S('pick')-.1,.3,.4);s.boom(W_('pick',2)-.05,.6);s.ding(W_('pick',2)+.18,.5);s.popp(W_('pick',6),.4,300)
    s.whoosh(WIND-.1,1.2,1.3);creak(WIND+.4,1.0,.7);creak(S('k2')+.9,1.0,.5);creak(S('k2')+2,.7,.45)
    x=S0
    while x<N('swing'):
        if x>S0+.1:s.popp(x,.45,180);s.whoosh(x,.35,.3)
        x+=2*P/SW
    s.popp(W_('swing',8)-.05,.4);s.boom(W_('swing',15)-.05,.9)
    z=s.q(3.2);clk=np.zeros(len(z));clk[::int(SR/14)]=1;s.add(S('tac')-.08,s.f(np.convolve(clk,np.exp(-np.arange(300)/40),'same'),[900,5000]),.5)
    s.boom(W_('tac',1),.6);creak(W_('tac',3),1.2,.5,60);s.boom(W_('tac',9)-.05,1.4);s.crunch(W_('tac',9)-.05,.9)
    s.ding(S('b2')+.02,.6);s.whoosh(W_('k3',2)-.1,.35,.5);s.popp(W_('k3',4),.5)
    for y in(W_('choice',2)-.06,W_('choice',5)-.06):s.boom(y,.6);s.popp(y,.5)
    s.popp(S('vote'),.4);s.popp(S('vote')+.1,.4,620);creak(W_('vote',2),1.2,.4)
    z=s.q(.75);s.add(DROP+.05,np.sin(2*P*(1300*z-700*z*z))*(1-z/.75)*.4,.9);s.boom(DROP+.05,.9)
    v=np.pad(V,(0,max(0,s.N-len(V))))[:s.N];e=np.convolve(np.abs(v[::480]),np.ones(14)/14,'same');du=1-.6*np.clip(np.repeat(e,480)[:s.N]*9,0,1);du=np.pad(du,(0,s.N-len(du)),mode='edge')
    x=np.tanh((v*1.15+s.x*.42*(.5+.5*du)+s.mus*du)*1.1);sf.write('ep03_mix.wav',np.stack([x,x],1)/np.abs(x).max()*.9,SR)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='t':
        ts=[float(x) for x in sys.argv[2:]] or [.05,.4,1.3,2.4,3.2,4.2,5.2,6.9,W_('pick',2)+.3,8.9,10.0,WIND+.3,11.6,12.8,14.2,15.3,17.0,18.2,19.5,20.8,22.0,22.8,24,25.6,26.4,28,28.8,W_('choice',2)+.5,W_('choice',5)+.7,S('vote')+.6,DROP+.2,E.T-.05]
        E.sheet(draw,ts,'sheet.jpg',cols=8)
    if m in'sr':sound()
    if m=='r':E.render(draw,'ep03_mix.wav','ep03.mp4')
