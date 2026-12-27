import sys,engine
from engine import *
E=Ep('ep02');S,N=E.st,E.en
# exact word times for captions
E.caps=[];WT={}
for g in E.segs:
    w=g['text'].split();ts=g.get('words')
    if not ts:
        k=[len(x)+1.5+(5 if x[-1] in'.,!?' else 0) for x in w];tot=sum(k);ts=[];q=g['start']
        for x in k:ts.append(q);q+=(g['end']-g['start'])*x/tot
    WT[g['id']]=list(zip(w,ts));b=[]
    for i,(x,t0) in enumerate(zip(w,ts)):
        b.append((x,t0))
        if (len(b)>=3 and x.lower() not in('or','a')) or x[-1] in'.!?' or (x[-1]==',' and len(b)>1) or i==len(w)-1:
            e=ts[i+1] if i<len(w)-1 else g['end']+.12;E.caps.append((b,b[0][1],e));b=[]
def W_(i,n):return WT[i][n][1]
import soundfile as sf
V,_=sf.read('ep02_voice.wav')
ENV=np.array([np.sqrt((V[i*1600:(i+1)*1600]**2).mean()) if (i+1)*1600<=len(V) else 0 for i in range(int(E.T*30)+2)])
def talk(t):return cl(ENV[min(len(ENV)-1,int(t*30))]*5.5)
_m=engine.mouth
def mouth2(c,x,y,w,k,t=0):
    if isinstance(k,tuple):
        o=k[1];
        if o<.12:_m(c,x,y,w,k[0],t);return
        el(c,x,y+6,w*(.55+.2*o),w*(.14+.62*o));fs(c,(.45,.08,.1),8)
        if o>.4:el(c,x,y+6+w*.3*o,w*.35,w*.2*o);fs(c,(.95,.45,.45),0)
    else:_m(c,x,y,w,k,t)
engine.mouth=mouth2
SN=.30                       # first cable snaps
PF=N('k1')+.12               # plank falls
OUT=E.T-.30
CX=540;L=1500
def dy(x):return GY+75*(1-((x-CX)/L)**2)
def sway(t):return math.sin(t*1.9)*.012+(.05*math.exp(-(t-SN)*2.2)*math.sin((t-SN)*13) if t>SN else 0)+(.035*math.exp(-(t-PF)*3)*math.sin((t-PF)*16) if t>PF else 0)
def cabley(x,top=1080,low=400):u=(x-CX)/L;return GY-low-(top-low)*u*u
def canyon(c,t,z=1,px=0):
    g=C.LinearGradient(0,0,0,H);[g.add_color_stop_rgb(p,*h(k)) for p,k in((0,'ff9d5c'),(.42,'ffd9a0'),(.7,'c98a86'),(1,'4b3158'))];c.set_source(g);c.paint()
    el(c,790,430,120,120);fs(c,h('fff3c4'),0)
    r=np.random.default_rng(4)
    for col,base,amp,k in(('d98c74',900,150,.05),('b3666a',1080,190,.1),('824a63',1290,240,.18)):
        for sd in(-1,1):
            p=[(540+sd*900,H+50)];x=540+sd*900
            for i in range(9):
                f=i/8;xx=540+sd*(700-f*(560 if col!='824a63' else 400))-px*k;yy=base-amp*(1-f)+f*f*900+(30 if i%2 else -20);p+=[(xx,yy),(xx-sd*46,yy+6)]
            p.append((540+sd*60,H+50));poly(c,p);fs(c,h(col),0)
    c.move_to(470,H);c.curve_to(520,1820,470,1760,540,1690);c.curve_to(600,1760,560,1830,640,H);c.close_path();fs(c,h('8fd3e8'),0)
    for i in range(5):puff(c,(i*290+t*26)%1500-200,1780+30*(i%2),130,.13)
    for i in range(3):
        x=(t*70+i*420)%1500-200;y=520+i*70+20*math.sin(t*2+i);f=12*math.sin(t*9+i);line(c,[(x-26,y-f),(x,y),(x+26,y-f)],h('5b3650'),6)
def rope(c,p,lw=14,col='7d6a5a'):line(c,p,INK,lw+9);line(c,p,h(col),lw)
def bridge(c,t,missing=False,front=False,chain=None):
    """rear cable, hangers, deck. world coords"""
    xs=list(range(int(CX-L),int(CX+L)+1,60))
    for sd in(-1,1):   # cliffs and towers
        X=CX+sd*L
        poly(c,[(X-sd*10,GY+10),(X+sd*2000,GY-30),(X+sd*2000,GY+2600),(X+sd*260,GY+2600),(X+sd*120,GY+900),(X-sd*30,GY+420)]);fs(c,h('6e3f4e'),14)
        poly(c,[(X-sd*20,GY-10),(X+sd*2000,GY-60),(X+sd*2000,GY+60),(X-sd*8,GY+70)]);fs(c,h('7dbb5a'),12)
        rr(c,X+sd*70-45,GY-1130,90,1130,12);fs(c,h('8a5a3c'),13);rr(c,X+sd*70-62,GY-1160,124,54,12);fs(c,h('a87148'),12)
    rope(c,[(x,cabley(x)) for x in xs],18)
    for x in xs[1::2]:line(c,[(x,cabley(x)),(x,dy(x))],INK,13);line(c,[(x,cabley(x)),(x,dy(x))],h('a08b74'),6)
    # snapped front cable
    if t<SN:rope(c,[(x,cabley(x,1000,300)) for x in xs],18,'9b8672')
    else:
        u=t-SN;k=out(u/.7);
        for sd in(-1,1):
            p=[]
            for i in range(14):
                f=i/13;x=CX+sd*(L-f*lerp(L,170,k)-0);y=lerp(cabley(x,1000,300),GY-1000+f*1150,k)+math.sin(f*7-u*12)*90*f*math.exp(-u*1.6)*k;p.append((x+sd*math.sin(t*1.7+f*3)*16*f,y))
            rope(c,p,18,'9b8672')
    for i,x in enumerate(range(int(CX-L),int(CX+L),76)):
        if missing and abs(x+38-GAPX)<40:continue
        a=math.atan((dy(x+76)-dy(x))/76)
        with at(c,x+38,dy(x+38),1,1,a+(.03 if i%3==0 else 0)):rr(c,-35,0,70,34,6);fs(c,h('b07a4a' if i%2 else 'c08a56'),8);line(c,[(-20,14),(14,14)],h('8a5a35'),4)
GAPX=int(CX-L)+76*20-38
BX,OX,EX=GAPX-205,GAPX+330,GAPX+125
def cam(c,z,cx,cy,dx=0,dy_=0,r=0):c.translate(540+dx,960+dy_);c.rotate(r);c.scale(z,z);c.translate(-cx,-cy)
def jolt(t,t0,a=34):
    u=t-t0;return (0,0) if u<0 or u>.7 else (a*math.exp(-u*6)*math.sin(u*75),a*.7*math.exp(-u*6)*math.cos(u*62))
def sweat(c,x,y,t):
    for i in range(3):
        s=(t*1.3+i*.33)%1;X=x+(-1 if i%2 else 1)*(120+40*s);Y=y-60-90*s+190*s*s
        c.move_to(X,Y-16);c.curve_to(X+14,Y+4,X+10,Y+16,X,Y+16);c.curve_to(X-10,Y+16,X-14,Y+4,X,Y-16);c.close_path();fs(c,(*h('8fd9f5'),1-s*.6),5)
def plank(c,t):
    u=t-PF
    if 0<=u<1.6:
        s=max(.12,1-u*.42)
        with at(c,GAPX+20*u,dy(GAPX)+17+1500*u*u*.62,s,s,u*4.2):rr(c,-35,-17,70,34,6);fs(c,h('c08a56'),8)
def scared(t):return abs(math.sin(t*31))*3
def medium(c,t,z,cx,cy,bk,bo,eg='scared',gone=True,j=(0,0)):
    canyon(c,t,px=cx-540);cam(c,z,cx,cy,*j,r=sway(t));bridge(c,t,gone);plank(c,t)
    egg(c,EX,dy(EX)-66,.78,eg,t,(-.5,.3) if t<PF+2 else (.2,0),.06*math.sin(t*20) if eg=='scared' else 0)
    brick(c,BX,dy(BX)+4,1,t=t,**bk);bolt(c,OX,dy(OX)+4,1.02,t=t,**bo)
def plaque(c,x,y,s,wipe,t):
    with at(c,x,y,s):
        rr(c,-330,-210,660,420,34);fs(c,h('c9973e'),16);rr(c,-296,-176,592,352,22);fs(c,h('e8bb5c'),8)
        for a in(-300,300):
            for b in(-180,180):el(c,a,b,14,14);fs(c,h('8a6424'),6)
        text(c,'BUILT BY',0,-88,76,h('6b4a16'),0);text(c,'BRICK',0,122,190,h('6b4a16'),0)
        c.save();rr(c,-296,-72,592,248,20);c.clip();r=np.random.default_rng(8)
        x0=-330+700*wipe
        for i in range(60):
            px,py=-300+i%12*56+r.random()*20,-52+(i//12)*52+r.random()*16
            if px>x0:el(c,px,py,54,42);fs(c,h(('6f8f45','5d7d3a','86a556')[i%3]),0)
        c.restore();rr(c,-296,-176,592,352,22);c.set_source_rgb(*INK);c.set_line_width(8);c.stroke()
def grid(c,col='16243d'):
    c.set_source_rgb(*h(col));c.paint()
    for i in range(0,W+1,90):line(c,[(i,0),(i,H)],(1,1,1,.05),3)
    for i in range(0,H+1,90):line(c,[(0,i),(W,i)],(1,1,1,.05),3)
def runner(c,x,y,s,t):
    f=math.sin(t*17);brick(c,x,y-abs(f)*46*s,s,'sad',('o',.5),((-150,-60+80*f),(150,-60-80*f)),(.7,0),t,leg=f*2.6,tilt=.1)
CUT=[('hook',0),('b1',S('b1')-.12),('k1',S('k1')-.06),('gap',N('k1')+.02),('k2',S('k2')-.05),('b2',S('b2')-.04),('run',S('run')-.08),('cable',S('cable')-.08),('k3',S('k3')-.1),('b3',S('b3')-.08),('choice',S('choice')-.1),('vote',S('vote')-.06)]
def draw(c,t):
    j=max(i for i,(a,b) in enumerate(CUT) if b<=t);n,a=CUT[j];b=CUT[j+1][1] if j+1<len(CUT) else E.T;u=t-a;p=u/(b-a);bl=(t%2.6)<.1;tk=talk(t)
    if n=='hook':
        w1=W_('hook',6);w2=W_('hook',16)-.05
        if t<w2:
            z=lerp(.50,.56,ease(t/1.2));z=lerp(z,1.12,ease((t-w1)/.7));jj=jolt(t,SN,50)
            medium(c,t,z,lerp(CX,(BX+OX)/2,ease((t-w1)/.7)),lerp(GY-330,GY-190,ease((t-w1)/.7)),dict(mood='sad' if SN<t else 'mad',mo='o' if t>SN else 'flat',arms=((-170,-200),(170,-200)) if t>SN else ((-150,-60),(150,-60)),look=(0,-.7)),dict(mood='sad',mo='o',arms=((-140,-210),(140,-210)) if t>SN else ((-120,-70),(120,-70)),look=(-.2,-.7)),gone=False,j=jj)
            c.identity_matrix()
            if SN<=t<SN+.35:star(c,540,620,230*back((t-SN)/.12),12,YEL,.2);star(c,540,620,130*back((t-SN)/.12),12,(1,1,1),.5,lw=0)
            pop(c,'SNAP!',540,560,250,t,SN+.02,hold=1.05)
        else:
            canyon(c,t);k=(t-w2);rr(c,390,-20,300,H+60,20);fs(c,h('8a5a3c'),16)
            for i in range(9):line(c,[(440+i%3*80,i*230),(440+i%3*80+8,i*230+150)],h('6d4329'),8)
            plaque(c,540,900,1.25+.12*ease(k/1.2),0,t);text(c,'?',540,1078,300,(1,1,1),26) if (k*3%1)<.8 else None
    elif n=='b1':
        medium(c,t,lerp(1.18,1.26,p),GAPX+60,GY-170,dict(mood='mad',mo='flat',look=(.8,0),blink=bl),dict(mood='sad',mo=('sad',tk),arms=((-150,-110-10*math.sin(t*9)),(120,-40)),look=(-.8,.1)),gone=False)
        c.identity_matrix();q=W_('b1',6)
        pop(c,'CRACK...',600,470,150,t,q,h('ffe2b8'),r=.05)
    elif n in('k1','gap'):
        q=W_('k1',6);st=math.exp(-max(0,t-q)*9)*(t>q);g=t>=PF
        z=lerp(1.5,1.6,p) if n=='k1' else lerp(1.2,1.3,p)
        medium(c,t,z,BX+(35 if n=='k1' else 200),GY-(190 if n=='k1' else 110),dict(mood='mad' if not g else 'up',mo=('smirk',tk) if n=='k1' else 'o' if g else 'smirk',arms=((60,-10),(-50,0)) if n=='k1' else ((-160,-40),(160,-40)),look=(.6,0) if n=='k1' else (.5,.9),leg=0 if not g else 0,sq=1-.14*st),dict(mood='sad',mo='o',look=(-.6,.8),arms=((-150,-190),(150,-190)) if g else ((-120,-70),(120,-70))),gone=g,j=jolt(t,PF,26))
        c.identity_matrix();pop(c,'CREAK',700,400,150,t,PF+.02,h('ffe2b8'),r=.06,hold=.8)
    elif n=='k2':
        q=W_('k2',3)
        medium(c,t,lerp(1.42,1.62,p),BX+40,GY-200,dict(mood='sad',mo=('o',max(.2,tk)),arms=((-160,-150+30*math.sin(t*24)),(160,-150-30*math.sin(t*24))),look=(0,0) if t<q else (.9,0),tilt=.10*ease((t-q)/.2),leg=1.6*ease((t-q)/.2)),dict(mood='sad',mo='o'),j=(scared(t),0))
        sweat(c,BX,dy(BX)-290,t)
    elif n=='b2':
        medium(c,t,lerp(1.4,1.52,p),OX-70,GY-215,dict(mood='sad',mo='o',look=(.8,0),leg=1.2,tilt=.08),dict(mood='sad',mo=('o',max(.15,tk)),arms=((-190,-150),(190,-150)),look=(-.7,0)),j=(scared(t)*2,0))
        c.identity_matrix()
        with at(c,300,560,max(.01,back((u-.1)/.18)),None,-.06+.03*math.sin(t*30)):
            poly(c,[(165*math.cos(P/8+i*P/4),165*math.sin(P/8+i*P/4)) for i in range(8)]);fs(c,h('e23d2e'),14);poly(c,[(142*math.cos(P/8+i*P/4),142*math.sin(P/8+i*P/4)) for i in range(8)]);c.set_source_rgb(1,1,1);c.set_line_width(8);c.stroke();text(c,'STOP',0,42,112,(1,1,1),0)
    elif n=='run':
        q=W_('run',5)-.1;hit=W_('run',13);mt=W_('run',15)
        if t<q:
            medium(c,t,1.3,OX-90,GY-210,dict(mood='sad',mo='o',look=(.7,0)),dict(mood='sad',mo='sad',arms=((-150,-190+20*math.sin(t*20)),(150,-190-20*math.sin(t*20))),look=(-.3,.2)));sweat(c,OX,dy(OX)-330,t)
        else:
            grid(c);by=1240
            for x,l in((285,'STANDING'),(795,'RUNNING')):
                f=0
                if x>500:f=max(0,-math.sin(t*17*1))**6*0+max(0,1-abs(math.sin(t*17))*2.2)
                d=f*22
                rr(c,x-200,by+d,400,44,12);fs(c,h('c08a56'),11);line(c,[(x-200,by-560),(x-200,by+20+d)],h('a08b74'),10);line(c,[(x+200,by-560),(x+200,by+20+d)],h('a08b74'),10)
                if x<500:brick(c,x,by+2,.92,'mad','flat',look=(.8,0),t=t,blink=bl)
                else:
                    runner(c,x,by+2+d,.92,t)
                    if f>.4:
                        for sg in(-1,1):line(c,[(x+sg*90,by-16),(x+sg*165,by-60)],YEL,12)
                text(c,l,x,by-600,74,(1,1,1),12)
            k=back((t-hit+.35)/.2) if t>hit-.35 else 0
            for x,v,s_,col in((285,150,'1x',h('3fe0a2')),(795,340,'2x+',h('ff5a45'))):
                if x>500:k=back((t-mt)/.25) if t>mt else 0
                if k>0:
                    vv=130*k if x<500 else 228*k;poly(c,[(x-34,300),(x+34,300),(x+34,300+vv*.62),(x+72,300+vv*.62),(x,300+vv),(x-72,300+vv*.62),(x-34,300+vv*.62)]);fs(c,col,11);text(c,s_,x,270,120 if x<500 else 150,col,18)
            if t>mt:text(c,'YOUR WEIGHT',795,120 if 0 else 1385,60,h('ff9d8f'),10)
    elif n=='cable':
        q=W_('cable',6)-.12;w=W_('cable',11)
        if t<q:medium(c,t,lerp(1.02,1.1,p*3),GAPX+60,GY-260,dict(mood='sad',mo='flat',look=(0,-.9)),dict(mood='sad',mo='sad',look=(0,-.9)),j=(scared(t),0))
        else:
            canyon(c,t);c.save();c.translate(540,860);jx=3*math.sin(t*50);c.translate(jx,0);c.rotate(-.42);z=1+.12*ease((t-q)/2.5);c.scale(z,z)
            cuts=[W_('cable',9)+.1,w,W_('cable',14)-.02,W_('cable',15),W_('cable',18)];
            for i in range(9):
                yy=-88+i*22;o=[2,6,0,8,4].index(i) if i in(2,6,0,8,4) else None;ct=cuts[o] if o is not None else 99
                if t<ct:line(c,[(-900,yy),(900,yy)],INK,31);line(c,[(-900,yy),(900,yy)],h('a9b1bd' if i%2 else 'c3cad4'),19)
                else:
                    e=out((t-ct)/.3)
                    for sd in(-1,1):
                        sgn=-1 if yy<0 else 1;c.move_to(sd*900,yy);c.curve_to(sd*300,yy,sd*(60+120*e),yy,sd*(110+110*e),yy+sgn*(170+30*math.sin(t*14+i))*e);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgb(*INK);c.set_line_width(31);c.stroke_preserve();c.set_source_rgb(*h('c3cad4'));c.set_line_width(19);c.stroke()
            for sd in(-1,1):
                for m in(420,640):rr(c,sd*m-34,-122,68,244,18);fs(c,h('5b6472'),12)
            for i,ct in enumerate(cuts):
                if 0<=t-ct<.16:star(c,0,-88+[2,6,0,8,4][i]*22,95,9,YEL,i);star(c,0,-88+[2,6,0,8,4][i]*22,50,9,(1,1,1),i,lw=0)
            c.restore();left=9-sum(t>=x for x in cuts)
            text(c,'LAST CABLE',540,330,150,(1,1,1),22)
            if t>cuts[0]:text(c,f'{left} WIRES LEFT',540,1370,110,h('ff6a52'),18)
    elif n=='k3':
        medium(c,t,lerp(1.38,1.46,p),BX+130,GY-190,dict(mood='sad',mo=('flat',tk),look=(.9 if u>.7 else -.8,0),arms=((-140,-30),(100,20)),blink=bl),dict(mood='up',mo='flat',look=(-.7,0)),j=(0,0));sweat(c,BX,dy(BX)-290,t)
    elif n=='b3':
        rv=W_('b3',6)-.08;wp=ease((t-W_('b3',4)+.35)/.7)
        canyon(c,t);rr(c,300,-20,480,H+60,20);fs(c,h('8a5a3c'),16)
        for i in range(9):line(c,[(360+i%3*140,i*230),(366+i%3*140,i*230+150)],h('6d4329'),8)
        jj=jolt(t,rv,30);c.save();c.translate(*jj);plaque(c,540,560,1.12+.1*ease((t-rv)/.2),wp,t)
        for x in range(-1,16):rr(c,x*76+4,1400,70,34,6);fs(c,h('b07a4a' if x%2 else 'c08a56'),8);line(c,[(x*76+19,1414),(x*76+53,1414)],h('8a5a35'),4)
        bolt(c,300,1404,1.12,'sad',('o',tk) if t<rv else 'o',((-140,-60),(330-90*(1-wp)-120,-330)) if t<rv else ((-150,-230),(150,-230)),(.6,-.8) if t<rv else (.9,0),t)
        if t>=rv-.05:
            k=back((t-rv+.05)/.2);brick(c,820,1404,1.08*max(.01,k),'sad','flat',((-120,-10),(120,-10)),(-.9 if (t*2%1)<.5 else .9,-.1),t);sweat(c,820,1404-310,t)
        c.restore()
    elif n=='choice':
        qa=W_('choice',2)-.06;qb=W_('choice',5)-.06
        if t<qa:
            medium(c,t,lerp(.95,1.1,p*3),GAPX+60,GY-230,dict(mood='sad',mo='o',look=(0,0)),dict(mood='sad',mo='o',look=(0,0)),j=(scared(t),0))
        else:
            for i,(y0,col,q,L_,lab) in enumerate(((0,('ff7a5c','ff6247'),qa,'A','RUN!'),(730,('3fd0c3','2bbdb0'),qb,'B',"DON'T MOVE"))):
                c.save();c.rectangle(0,y0,W,730);c.clip();c.save();c.translate(0,y0-540);rays(c,700,900,col,t);c.restore()
                on=t>=q
                c.translate(0,y0)
                yy=640
                for x in range(-1,16):rr(c,x*76+4,yy,70,34,6);fs(c,h('c08a56'),8)
                if on:
                    k=back((t-q)/.2)
                    if i==0:
                        x=560+60*math.sin(t*2);runner(c,x-30,yy+4,.9,t);bolt(c,x+270,yy+4-abs(math.sin(t*17+1))*40,.9,'sad','o',((-120,-60),(130,-160)),(.8,0),t,leg=math.sin(t*17+1)*2.4,tilt=.1)
                    else:
                        brick(c,540,yy+4,.9,'sad','flat',((-140,-20),(140,-20)),(0,-.6),t);bolt(c,820,yy+4,.9,'sad','sad',((-110,-30),(110,-30)),(0,-.6),t);sweat(c,540,yy-260,t)
                    with at(c,190,330,k):el(c,0,0,150,150);fs(c,(1,1,1),16);text(c,L_,0,88,240,h('d9402b' if i==0 else '128a7e'),0)
                    text(c,lab,620,165,120,(1,1,1),20)
                else:
                    c.rectangle(0,0,W,730);c.set_source_rgba(.08,.09,.15,.72);c.fill();text(c,'?',540,480,360,(1,1,1,.8),0)
                c.restore()
            line(c,[(0,730),(W,730)],INK,18);c.rectangle(0,1460,W,H);c.set_source_rgb(*h('17131f'));c.fill()
    elif n=='vote':
        ex=t>=OUT
        medium(c,t,lerp(.78,.9,p) if not ex else 1.0,CX+20,GY-330,dict(mood='sad',mo='o',look=(0,0),arms=((-160,-190),(160,-190))),dict(mood='sad',mo='o',look=(0,0),arms=((-140,-200),(140,-200))),j=(scared(t)*2,0) if not ex else (20*math.sin(t*90),26*math.cos(t*80)))
        c.identity_matrix()
        for i,(x,L_,col) in enumerate(((290,'A','e2492f'),(790,'B','159a8c'))):
            k=back((u-.05-i*.1)/.2)*(1+.07*math.sin(t*10+i*P))
            if k>0:
                with at(c,x,470,k,None,(-.06,.06)[i]):rr(c,-190,-190,380,380,60);fs(c,h(col),18);text(c,L_,0,92,300,(1,1,1),0);text(c,('RUN',"DON'T MOVE")[i],0,166,60,(1,1,1),0)
        q=W_('vote',7)
        if t>q-.05:
            with at(c,540,770,back((t-q+.05)/.2)):rr(c,-250,-62,500,124,62);fs(c,YEL,14);text(c,'PART 2 NEXT',0,36,88,INK,0)
        if ex:
            star(c,540,760,min(1,(t-OUT)/.1)*520,14,YEL,.2);text(c,'SNAP!',540,860,280,(1,1,1),30)
# ---------- sound ----------
def sound():
    s=Snd(E.T,5);q=np.arange(s.N)/SR
    wind=s.f(s.r.normal(0,1,s.N),[180,700])*(.5+.5*np.sin(q*.9))*.16
    beat=np.zeros(s.N);t=0
    def put(t,a,g):
        i=int(t*SR);e=min(s.N,i+len(a));beat[i:e]+=a[:e-i]*g
    bpm=112;k=0;st=60/bpm/2
    roots=[0,0,-4,-2]
    while t<E.T:
        r=roots[(k//16)%4];z=s.q(.3)
        if k%2==0:put(t,np.sin(2*P*55*2**(r/12)*z)*np.exp(-z*8)+.35*np.sin(2*P*110*2**(r/12)*z)*np.exp(-z*10),.9)
        z=s.q(.2);put(t,np.sin(2*P*220*2**((r+[0,3,7,3,12,7,3,7][k%8])/12)*z)*np.exp(-z*20),.30)
        z=s.q(.05);put(t,s.f(s.n(.05),[5000,12000])*np.exp(-z*90),.22 if k%2 else .1)
        t+=st;k+=1
    g=np.ones(s.N);a=int(PF*SR);g[a-int(.1*SR):a+int(.75*SR)]=.1
    s.mus=beat*.17*g+wind*.35
    def creak(t,d=.5,g=.5,f=95):
        z=s.q(d);ph=2*P*np.cumsum(f*(1+.5*np.sin(z*9)+z*.8))/SR;x=np.sign(np.sin(ph))*(.6+.4*s.r.random(len(z)));s.add(t,s.f(x,[350,1900])*np.sin(P*z/d)**.7,g)
    def snap(t,g=1):
        z=s.q(.7);s.add(t,s.f(s.n(.7),[900,9000])*np.exp(-z*38)*1.6+np.sin(2*P*(900*z-560*z*z))*np.exp(-z*8)*.35+np.sin(2*P*72*z)*np.exp(-z*9)*.9,g)
    snap(SN,1.5);s.whoosh(SN+.05,.7,.9);creak(.02,.3,.5);creak(1.3,.6,.35)
    s.whoosh(W_('hook',6)-.1,.5,.45);s.boom(W_('hook',16)-.05,.5)
    creak(W_('b1',6),.6,.8);s.popp(W_('k1',6),.4,140);s.boom(W_('k1',6)+.05,.35)
    snap(PF,1.1);creak(PF,.35,.6);s.whoosh(PF+.15,.8,.6)
    s.whoosh(W_('k2',3),.35,.5);s.ding(S('b2')+.06,.35);s.boom(S('b2')+.06,.55)
    s.whoosh(W_('run',5)-.15,.35,.5);t=W_('run',5)
    while t<S('cable')-.15:
        if t>W_('run',5):s.popp(t,.22,110)
        t+=P/17
    s.ding(W_('run',13)-.35,.35);s.boom(W_('run',15),.8)
    cuts=[W_('cable',9)+.1,W_('cable',11),W_('cable',14)-.02,W_('cable',15),W_('cable',18)];s.whoosh(W_('cable',6)-.25,.4,.5);[snap(x,.62) for x in cuts];creak(W_('cable',6),1.1,.4)
    creak(S('k3')+.1,.8,.3,70);s.whoosh(W_('b3',4)-.35,.6,.7);s.boom(W_('b3',6)-.08,1);s.clang(W_('b3',6)-.08,.4,.5)
    for x in(W_('choice',2)-.06,W_('choice',5)-.06):s.boom(x,.6);s.popp(x,.5)
    s.popp(S('vote'),.4);s.popp(S('vote')+.1,.4,620);s.ding(W_('vote',7)-.05,.4);creak(W_('vote',4),.9,.45);snap(OUT,1.6)
    v=np.pad(V,(0,max(0,s.N-len(V))))[:s.N];e=np.convolve(np.abs(v[::480]),np.ones(14)/14,'same');du=1-.6*np.clip(np.repeat(e,480)[:s.N]*9,0,1);du=np.pad(du,(0,s.N-len(du)),mode='edge')
    x=np.tanh((v*1.15+s.x*.42*(.5+.5*du)+s.mus*du)*1.1);sf.write('ep02_mix.wav',np.stack([x,x],1)/np.abs(x).max()*.9,SR)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='t':
        ts=[float(x) for x in sys.argv[2:]] or [.1,.42,1.4,2.6,3.9,S('b1')+.6,N('b1')-.1,S('k1')+.6,N('k1')-.1,PF+.18,PF+.6,S('k2')+.5,N('k2')-.1,S('b2')+.6,S('run')+.6,W_('run',9),N('run')-.2,S('cable')+.8,W_('cable',9),N('cable')-.1,S('k3')+.9,S('b3')+.4,N('b3')-.1,S('choice')+.4,W_('choice',4),N('choice')-.2,S('vote')+.7,N('vote')-.2,OUT+.15]
        E.sheet(draw,ts,'sheet.jpg',cols=8)
    if m=='s' or m=='r':sound()
    if m=='r':E.render(draw,'ep02_mix.wav','ep02.mp4')
