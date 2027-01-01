import sys,engine
from engine import *
import soundfile as sf
E=Ep('ep10');S,N=E.st,E.en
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
V,_=sf.read('ep10_voice.wav')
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
def truck(c,x,y,s=1,a=0,t=0,face=None,r=0,shake=0):
    """pickup facing right; hitch at the left. face=(mood,mouth,look)"""
    with at(c,x+shake*3*math.sin(t*70),y+shake*3*math.cos(t*61),s,s,r):
        b=h('2f86d6')
        rr(c,-20,-370,270,200,26);fs(c,h('cdeffb'),13)
        if face:
            c.save();c.rectangle(-14,-700,258,520);c.clip();brick(c,115,-92,.86,face[0],face[1],((-90,-20),(90,-20)),face[2],t);c.restore()
        poly(c,[(-330,-205),(-30,-205),(-30,-190),(255,-190),(370,-165),(385,-60),(-330,-60)]);fs(c,b,13)
        line(c,[(-30,-190),(-30,-66)],INK,9);line(c,[(255,-186),(255,-66)],INK,9);line(c,[(190,-150),(225,-150)],INK,9)
        rr(c,-330,-205,300,40,8);fs(c,h('5aa6e8'),10);el(c,360,-130,16,24);fs(c,h('fff0a8'),8);rr(c,330,-82,70,30,10);fs(c,h('c3cad4'),9);rr(c,-352,-84,60,26,8);fs(c,h('c3cad4'),9)
        for q in(-210,235):wheel(c,q,-60,66,a)
CUT=[('hook',0),('mock',S('k1')-.06),('saw',S('b1')-.07),('first',S('n1')-.08),('zoom1',F('n1',5)),('fall',S('k2')-.12),('ugly',S('n2')-.1),('zoom2',F('n2',6)),('cross',N('n2')+.02),('ship',S('n3')-.1),('junk',S('k3')-.1),('end',S('n4')-.1)]
C0=dict(CUT);WINTER=('9cc9ea','eef8ff')
def snow(c,t,n=34,y1=1330):
    r=np.random.default_rng(5)
    for i in range(n):
        x=(r.random()*1200+40*math.sin(t*1.3+i)-60);y=(r.random()*y1+t*(110+60*r.random()))%y1;el(c,x,y,7,7);fs(c,(1,1,1,.9),0)
def specks(c,x0,x1,y,hh,seed=2,n=130):
    r=np.random.default_rng(seed)
    for i in range(n):
        x=x0+r.random()*(x1-x0);yy=y+8+r.random()*(hh-16);a=r.random()*3;line(c,[(x,yy),(x+13*math.cos(a),yy+7*math.sin(a))],h(('9c6b34','c98f4c','7d5326')[i%3]),6)
def boot(c,x,y,s,r=0):
    with at(c,x,y,s,None,r):poly(c,[(-22,-46),(16,-46),(16,4),(50,12),(52,34),(-22,34)]);fs(c,h('5b3a29'),8);line(c,[(-22,24),(50,24)],INK,7)
def fishb(c,x,y,s,r=0):
    with at(c,x,y,s,None,r):
        line(c,[(-40,0),(36,0)],INK,15);line(c,[(-40,0),(36,0)],(1,1,1),7)
        for q in(-20,0,18):line(c,[(q,-20),(q,20)],INK,14);line(c,[(q,-20),(q,20)],(1,1,1),6)
        el(c,52,0,20,17);fs(c,(1,1,1),7);el(c,56,-3,4,4);fs(c,INK,0);poly(c,[(-40,0),(-64,-20),(-64,20)]);fs(c,(1,1,1),7)
def banana(c,x,y,s,r=0):
    with at(c,x,y,s,None,r):c.move_to(-46,-14);c.curve_to(-20,30,26,30,48,-18);c.curve_to(24,4,-14,4,-46,-14);c.close_path();fs(c,YEL,8)
def slab(c,kind,x0,x1,y,hh=118):
    col={'pure':'bfe9ff','saw':'e3bd84','junk':'bfe9ff'}[kind];rr(c,x0,y,x1-x0,hh,12);fs(c,h(col),13)
    if kind=='saw':specks(c,x0+14,x1-24,y,hh,n=int((x1-x0)/6))
    else:
        for q in(.1,.42,.72):line(c,[(x0+(x1-x0)*q,y+24),(x0+(x1-x0)*q+90,y+24)],(1,1,1),9)
    if kind=='junk':
        w=x1-x0
        for f,g,q,rot in((boot,.13,58,.2),(banana,.33,66,-.3),(fishb,.55,60,.15),(boot,.76,56,-.5),(banana,.9,60,.5)):f(c,x0+w*g,y+q,.85,rot)
def crackline(c,x,y,hh,k,s=1):
    p=[(x,y),(x+16*s,y+.22*hh),(x-14*s,y+.45*hh),(x+18*s,y+.68*hh),(x-4*s,y+hh)];n=k*4;q=[p[0]]
    for i in range(1,5):
        f=cl(n-i+1)
        if f<=0:break
        q.append((lerp(p[i-1][0],p[i][0],f),lerp(p[i-1][1],p[i][1],f)))
    if len(q)>1:line(c,q,INK,10*s)
def cliffs(c,y,bottom=2000):
    for sg in(0,1):
        x=-60 if not sg else 900;w=250;rr(c,x,y,w,bottom-y,10);fs(c,h('7b8aa3'),13);rr(c,x-8,y-26,w+16,58,26);fs(c,(1,1,1),11)
        for i in range(5):line(c,[(x+40+(i%2)*60,y+130+i*110),(x+130+(i%2)*60,y+130+i*110)],h('5f6d85'),8)
def scene(c,t,y=1010,kind='pure',tr=None,face=None,crack=0,snowy=True,water=1330,brk=None,wheelturn=None):
    sky(c,t,WINTER);
    for i in range(5):el(c,i*300-60,y+80,250,260+50*(i%2));fs(c,h('d9ecf8' if i%2 else 'c9e2f3'),0)
    c.rectangle(-60,water,1240,900);fs(c,h('2f86d6'),0)
    for i in range(12):x=(i*170+t*50)%1500-200;line(c,[(x,water+50+(i%4)*110),(x+80,water+50+(i%4)*110)],(1,1,1,.5),9)
    if brk is None:slab(c,kind,150,930,y);
    else:
        for sg in(-1,1):
            c.save();px=150 if sg<0 else 930;c.translate(px,y);c.rotate(-sg*min(1.15,brk));c.translate(-px,-y);slab(c,kind,*((150,545) if sg<0 else (535,930)),y);c.restore()
    if crack:crackline(c,540,y,118,crack)
    cliffs(c,y)
    if snowy:snow(c,t)
    if tr is not None:truck(c,tr,y+2,.66,tr/50 if wheelturn is None else wheelturn,t,face or ('up','smile',(.6,.1)),shake=.6)
def label(c,s,x,y,sz,bgc):
    with at(c,x,y):text(c,s,0,sz*.36,sz,bgc,20)
def draw(c,t):
    j=max(i for i,(a,b) in enumerate(CUT) if b<=t);n,a=CUT[j];b=CUT[j+1][1] if j+1<len(CUT) else E.T;u=t-a;p=u/(b-a);tk=talk(t);bl=(t%2.6)<.1
    if n=='hook':
        # one clear picture at a time: Brick's truck on cracking ice, then Bolt's ugly bridge
        w=F('hook',5)
        if t<w:
            # first frame = the craziest moment, readable with the sound off: truck wedged in the broken bridge
            j_=5*math.sin(t*42);q=.30+.03*math.sin(t*11);c.save();c.translate(540,1000);c.scale(1.35,1.35);c.translate(-540,-1010)
            scene(c,t,1010,'pure',None,brk=q)
            with at(c,540+j_*.6,1118+6*math.sin(t*9),1,1,.16+.03*math.sin(t*13)):truck(c,0,0,.9,t*30,t,('sad',('o',.9),(.1,.9)),shake=1)
            for i in range(6):
                z=(t*1.1+i*.17)%1;yy=1180+190*z
                with at(c,400+i*58,yy,1,1,z*5+i):rr(c,-18,-14,36,28,5);fs(c,h('bfe9ff'),8)
            for sg in(0,1):   # two hungry fins circling right below
                x=540+250*math.cos(t*1.8+sg*P);y=1392+14*math.sin(t*3+sg);d=1 if math.sin(t*1.8+sg*P)<0 else -1
                poly(c,[(x-46*d,y),(x+8*d,y-84),(x+48*d,y)]);fs(c,h('5f6d85'),10);line(c,[(x-80,y+4),(x+80,y+4)],(1,1,1),9)
            c.restore()
        else:
            u2=t-w;c.save();c.translate(540,1230);c.scale(1.55,1.55);c.translate(-520,-1010);scene(c,t+3,1010,'saw',None)
            bolt(c,450,1012,1.0,'sad' if u2<.7 else 'up','flat' if u2<.7 else 'smile',((-110,-60),(110,-60)),(0,.8) if u2<.7 else (0,0),t);egg2(c,630,1012,.85,'ok',t,(-.5,.5),None);c.restore()
    elif n=='mock':
        rays(c,540,1000,('ff9d6c','ff8a52'),t*1.5);c.rectangle(-20,1330,1200,700);fs(c,(1,1,1),0);line(c,[(-20,1330),(1100,1330)],INK,11)
        s_=abs(math.sin(t*10));brick(c,360,1334,1.8,'up',('laugh' if tk<.12 else ('smile',tk)),((-150,-60),(190,-110-14*s_)),(.9,.1),t,sq=1-.04*s_)
        with at(c,840,1050,1+.02*math.sin(t*12)):slab(c,'saw',-170,170,-140,280)
        for i in range(3):
            q=(t*1.1+i*.33)%1;line(c,[(740+i*90+12*math.sin(t*5+i),880-90*q),(748+i*90-12*math.sin(t*5+i),830-90*q)],h('7da04a'),9)
        pop(c,'GARBAGE?!',540,290,210,t,F('k1',2),YEL,r=-.05)
    elif n=='saw':
        rays(c,540,1000,('7ee0d2','66d3c4'),t*2);c.rectangle(-20,1330,1200,700);fs(c,(1,1,1),0);line(c,[(-20,1330),(1100,1330)],INK,11)
        rr(c,620,1010,380,324,14);fs(c,h('8a93a3'),13);c.save();el(c,810,1012,180,40);fs(c,h('9fd9f6'),12);c.restore()
        bolt(c,300,1334,1.65,'sad' if u<.6 else 'up',('smile',tk) if tk>.12 else 'flat',((-120,-60),(230,-190+16*math.sin(t*14))),(.9,-.1),t,bl)
        with at(c,770,720,1,1,.9+.1*math.sin(t*14)):rr(c,-60,-95,120,170,14);fs(c,h('c98f4c'),12);text(c,'WOOD',0,14,44,(1,1,1),8)
        r=np.random.default_rng(7)
        for i in range(34):
            q=(t*1.6+r.random())%1;x=790+r.random()*90-20;line(c,[(x,790+200*q),(x+10,798+200*q)],h(('9c6b34','c98f4c')[i%2]),8)
        pop(c,'SAWDUST',540,280,210,t,F('b1',1),YEL,r=-.04)
    elif n=='first':
        x=lerp(80,470,ease(p));scene(c,t,1010,'pure',x,('up','laugh' if tk<.1 else 'smile',(.6,.1)))
        egg2(c,985,1012,.95,'ok',t,(-.9,.1),None);bolt(c,1000,1012,.0001)
        pop(c,'BRICK FIRST',540,230,180,t,S('n1'),h('ff8a72'),r=-.03,hold=F('n1',3)-S('n1'));pop(c,'PURE ICE',540,230,200,t,F('n1',3),h('e8f7ff'),r=.03)
    elif n=='zoom1':
        c.rectangle(0,0,W,H);fs(c,h('bfe9ff'),0)
        for i in range(7):line(c,[(80+i*170,250+(i%3)*330),(230+i*170,250+(i%3)*330)],(1,1,1),13)
        t0=F('n1',10);k=.12 if t<t0 else lerp(.12,1,ease((t-t0)/(F('n1',15)-t0)))
        for sg,s in((0,3.2),):crackline(c,540,-20,1500,k,s)
        if t>t0:
            pts=[(540,-20),(591,310),(495,655),(598,1000),(527,1480)]
            for i in range(1,5):
                if k*4>i:line(c,[pts[i],(pts[i][0]+(-1)**i*170,pts[i][1]+90),(pts[i][0]+(-1)**i*240,pts[i][1]+60)],INK,16)
        pop(c,'1 LITTLE CRACK',540,210,150,t,F('n1',8),(1,1,1),r=-.03,hold=t0-F('n1',8));pop(c,'ALL THE WAY!',540,1130,190,t,F('n1',12),h('ff6a52'),r=.03)
    elif n=='fall':
        v=u-.15;jx,jy=jolt(t,a+.15,40);c.save();c.translate(jx,jy)
        if v<0:scene(c,t,1010,'pure',480,('sad','o',(0,.8)),crack=1)
        else:
            q=1.15*ease(v/.5);scene(c,t,1010,'pure',None,brk=max(.02,q));fy=1010+1500*max(0,v-.1)**2*.75
            if fy<1420:
                truck(c,520,fy,.66,t*30,t,('sad',('o',max(.5,tk)),(0,-.8)),r=.25*min(1,v*2))
            else:
                w=min(1,(v-.84)/.5)
                for i in range(9):s_=(i-4)*.33;el(c,520+520*w*math.sin(s_),1340-420*w*math.cos(s_)+480*w*w,30-12*w,40-14*w);fs(c,h('8fd0f5'),8)
                # Brick's helmet floats back up
                helmet(c,520+10*math.sin(t*4),1345+10*math.sin(t*5),190,ORG)
            for i in range(10):
                dx=(i-4.5)*70;yy=1090+1300*v*v*(.8+.05*i)
                if yy<1330:
                    with at(c,540+dx*(1+v),yy,1,1,v*5+i):rr(c,-26,-20,52,40,6);fs(c,h('bfe9ff'),9)
        c.restore();pop(c,'SNAP!',540,430,280,t,a+.15,YEL,r=-.08)
    elif n=='ugly':
        x=lerp(80,470,ease(p));scene(c,t,1010,'saw',x,('sad','flat' if u<1 else 'o',(.4,.6)))
        bolt(c,985,1012,.95,'sad','sad',((-90,-150+10*math.sin(t*20)),(90,-150-10*math.sin(t*20))),(-.9,.2),t)
        pop(c,'THE UGLY ONE',540,230,175,t,F('n2',2),YEL,r=-.03,hold=F('n2',4)-F('n2',2));pop(c,'SAME TRUCK',540,230,190,t,F('n2',4),(1,1,1),r=.03)
    elif n=='zoom2':
        c.rectangle(0,0,W,H);fs(c,h('e3bd84'),0);r=np.random.default_rng(4)
        for i in range(120):
            x=r.random()*W;y=r.random()*H;aa=r.random()*3;line(c,[(x,y),(x+52*math.cos(aa),y+30*math.sin(aa))],h(('9c6b34','c98f4c','7d5326')[i%3]),17)
        k=lerp(0,.47,ease((t-F('n2',8)+.1)/(F('n2',11)-F('n2',8))));crackline(c,540,-20,1500,k,3.2)
        hit=t>F('n2',11)
        with at(c,520,720,1+(.12*math.exp(-(t-F('n2',11))*8) if hit else 0),None,.12):rr(c,-210,-42,420,84,20);fs(c,h('9c6b34'),15);line(c,[(-160,-8),(150,-8)],h('c98f4c'),9);line(c,[(-120,16),(110,16)],h('7d5326'),7)
        if hit:
            for i in range(8):q=i*P/4;line(c,[(520+250*math.cos(q),720+120*math.sin(q)),(520+320*math.cos(q),720+170*math.sin(q))],YEL,15)
        pop(c,'STOP!',540,1130,290,t,F('n2',13),h('8ff0c4'),r=-.05);pop(c,'WOOD',540,1000,170,t,F('n2',11),(1,1,1),r=.03,hold=F('n2',13)-F('n2',11))
    elif n=='cross':
        x=lerp(560,900,ease(u/.55));scene(c,t,1010,'saw',x,('up','laugh',(.6,0)));confetti(c,t,a-.5,40)
        with at(c,300,1012):bolt(c,-190,0,.95,'up','laugh',((-110,-180),(110,-180)),(.8,0),t)
        pop(c,'IT HOLDS!',540,300,240,t,a-.05,h('8ff0c4'),r=-.05)
    elif n=='ship':
        z=lerp(1.08,1,p);c.save();c.translate(540,960);c.scale(z,z);c.translate(-540,-960);sky(c,t,('8fa9c4','e4edf5'));snow(c,t,24,1200)
        c.rectangle(-100,1180,1400,900);fs(c,h('3a6ea5'),0)
        with at(c,0,8*math.sin(t*1.5)):
            poly(c,[(60,880),(1040,880),(980,1230),(140,1230)]);fs(c,h('d8c9a4'),14);specks(c,150,960,900,300,9,150);rr(c,20,836,1060,56,10);fs(c,h('eef2f7'),13)
            for i in range(7):line(c,[(90+i*140,864),(160+i*140,864)],h('8a93a3'),9)
            rr(c,760,640,150,200,10);fs(c,h('aab4c4'),12);rr(c,800,560,30,90,4);fs(c,h('aab4c4'),9)
            for i in range(3):   # little planes
                with at(c,190+i*180,800):el(c,0,0,62,17);fs(c,h('6d7a4f'),9);poly(c,[(-14,-4),(24,-4),(4,34),(-18,34)]);fs(c,h('7f8d5c'),7);poly(c,[(-58,-4),(-40,-4),(-56,-36),(-70,-36)]);fs(c,h('7f8d5c'),7)
            egg2(c,660,836,.62,'ok',t,(-.6,0),None)
        for i in range(12):x=(i*150+t*60)%1500-200;line(c,[(x,1235+(i%4)*80),(x+90,1235+(i%4)*80)],(1,1,1,.55),9)
        c.restore();pop(c,'WORLD WAR 2',540,200,160,t,F('n3',1),(1,1,1),r=-.03,hold=F('n3',5)-F('n3',1));pop(c,'PLANNED...',540,200,170,t,F('n3',5),YEL,r=.03,hold=F('n3',7)-F('n3',5));pop(c,'AN ICE SHIP',540,200,190,t,F('n3',7),h('8ff0c4'),r=-.03)
    elif n in('junk','end'):
        scene(c,t,1010,'junk',None,crack=0 if n=='junk' else .8*ease((t-F('n4',2))/.9))
        s_=abs(math.sin(t*9));pr=n=='junk'
        brick(c,540,1012-(16*s_ if pr else 0),1.35,'up' if pr else ('mad' if t<F('n4',2) else 'sad'),(('smile',tk) if tk>.12 else 'laugh') if pr else ('smirk' if t<F('n4',2) else 'o'),((-150,-190-20*s_),(150,-190-20*s_)) if pr else ((-150,-60),(150,-60)),(0,.0) if pr else (-.7 if t<F('n4',2) else 0,.0 if t<F('n4',2) else .9),t,bl)
        bolt(c,75,1012,.85,'sad','flat',((-90,-60),(90,-60)),(.8,.2),t);egg2(c,1000,1012,.85,'scared' if not pr else 'ok',t,(-.8,.2),None)
        pop(c,'GARBAGE TOO!',540,240,170,t,F('k3',3),YEL,r=-.04,hold=C0['end']-F('k3',3));pop(c,'ACTUAL GARBAGE',540,240,150,t,F('n4',2),(1,1,1),r=.02)
def sound():
    s=Snd(E.T,21);beat=np.zeros(s.N);t=0;n=0;st=60/122/2
    def put(t,a,g):
        i=int(t*SR);e=min(s.N,i+len(a))
        if e>i:beat[i:e]+=a[:e-i]*g
    while t<E.T:
        r=[0,-3,5,2][(n//16)%4];sc=[0,7,4,12,7,16,12,7];z=s.q(.28)
        if n%2==0:put(t,np.sin(2*P*55*2**(r/12)*z)*np.exp(-z*9)+.3*np.sin(2*P*110*2**(r/12)*z)*np.exp(-z*11),.85)
        if n%8==4:put(t,s.f(s.n(.14),[1200,7000])*np.exp(-s.q(.14)*30),.4)
        z=s.q(.22);put(t,(np.sin(2*P*440*2**((r+sc[(n*3)%8])/12)*z)+.3*np.sin(2*P*1320*2**((r+sc[(n*3)%8])/12)*z))*np.exp(-z*15),.22)
        t+=st;n+=1
    g=np.ones(s.N)
    for x,y in((F('n1',8),C0['ugly']),(F('n2',7),F('n2',13)),(C0['end'],E.T)):g[int(x*SR):int(y*SR)]=.12
    s.mus=beat*.18*g
    def ice(t,g=1):q=s.q(.5);s.add(t,(np.sin(2*P*(1900*q-900*q*q))*np.exp(-q*14)+.6*np.sin(2*P*2700*q)*np.exp(-q*22))*.5+s.f(s.n(.5),[2500,9000])*np.exp(-q*40)*.6,g)
    s.motor(0,F('hook',5),.9,140,230);s.crunch(0,.5,.9);s.boom(0,.9);ice(0,.9);ice(.7,.6);ice(1.3,.6);s.popp(F('hook',5),.7,600);s.popp(F('k1',2),.7,360);s.ding(F('b1',1),.6)
    for i in range(8):s.crunch(C0['saw']+.1+i*.2,.1,.35)
    s.motor(C0['first'],C0['zoom1']-C0['first'],.8,80,130);ice(F('n1',8),.8)
    for i in range(6):ice(F('n1',10)+i*.2,.5+.1*i)
    s.boom(C0['fall']+.15,1.2);s.crunch(C0['fall']+.15,.6,1);ice(C0['fall']+.17,1);s.whoosh(C0['fall']+.3,.6,1);x=load('plouf');s.add(C0['fall']+1.0,x[:int(1.3*SR)],1)
    s.motor(C0['ugly'],C0['zoom2']-C0['ugly'],.8,80,130);ice(F('n2',8),.8);ice(F('n2',9),.8);q=s.q(.3);s.add(F('n2',11),np.sin(2*P*140*q)*np.exp(-q*24),1.3);s.ding(F('n2',13),1)
    s.motor(C0['cross'],.6,.9,130,200);s.ding(C0['cross'],.9);s.boom(C0['ship'],.6)
    q=s.q(1.3);s.add(C0['ship']+.3,(np.sin(2*P*87*q)+.5*np.sin(2*P*131*q))*np.minimum(1,q*9)*np.minimum(1,(1.3-q)*4),.32)
    s.popp(F('k3',3),.8,420);s.popp(F('n4',2),.6,300);ice(F('n4',3),.7);ice(F('n4',3)+.35,.8)
    v=np.pad(V,(0,max(0,s.N-len(V))))[:s.N];e=np.convolve(np.abs(v[::480]),np.ones(14)/14,'same');du=1-.6*np.clip(np.repeat(e,480)[:s.N]*9,0,1);du=np.pad(du,(0,s.N-len(du)),mode='edge')
    x=np.tanh((v*1.15+s.x*.42*(.5+.5*du)+s.mus*du)*1.1);sf.write('ep10_mix.wav',np.stack([x,x],1)/np.abs(x).max()*.9,SR)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='t':
        ts=[float(x) for x in sys.argv[2:]]
        if not ts:
            for i,(n,a) in enumerate(CUT):
                b=CUT[i+1][1] if i+1<len(CUT) else E.T;k=3 if b-a>2 else 2;ts+=[a+(b-a)*(q+.6)/k for q in range(k)]
        E.sheet(draw,ts,'sheet.jpg',cols=8)
    if m in'sr':sound()
    if m=='r':E.render(draw,'ep10_mix.wav','ep10.mp4')
