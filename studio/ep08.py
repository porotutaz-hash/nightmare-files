import sys,engine
from engine import *
import soundfile as sf
E=Ep('ep08');S,N=E.st,E.en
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
V,_=sf.read('ep08_voice.wav')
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
CUT=[('hook',0),('brag',S('brag')-.08),('pull',N('brag')+.05),('r1',S('r1')+.35),('idea',S('idea')-.07),('loop1',S('loop1')-.08),('hold',F('loop1',8)),('truck',S('truck')-.12),('loop3',S('loop3')-.12),('why',S('why')-.12),('ships',S('ships')-.15),('pole',S('pole')-.15),('won',S('won')-.35),('next',N('won')+.3)]
C0=dict(CUT);SNAP=F('pole',7);YANK=C0['pull']+.12
TAN='d9a866'
def rope(c,p,lw=22):
    line(c,p,INK,lw+13);line(c,p,h(TAN),lw)
    # twist marks
    for a,b in zip(p,p[1:]):
        L=math.hypot(b[0]-a[0],b[1]-a[1]);n=int(L//34)
        if n<1:continue
        ux,uy=(b[0]-a[0])/L,(b[1]-a[1])/L
        for i in range(n):
            x,y=a[0]+ux*(i*34+17),a[1]+uy*(i*34+17);line(c,[(x-ux*5-uy*lw*.36,y-uy*5+ux*lw*.36),(x+ux*5+uy*lw*.36,y+uy*5-ux*lw*.36)],h('9c7238'),5)
def egg2(c,x,y,s,st,t,look,hand,r=0,feet=True,run=0):
    """egg with feet at (x,y) and both hands on the rope at `hand` (world)"""
    if feet:
        for sg in(-1,1):
            f=sg*24*s+(math.sin(run+sg*1.57)*26*s if run else 0);line(c,[(x+sg*18*s,y-26*s),(x+f,y-6*s)],INK,10*s+6);rr(c,x+f-17*s,y-14*s,38*s,17*s,8*s);fs(c,h('5b3a29'),6)
    egg(c,x,y-104*s,s,st,t,look,r)
    if hand:
        for q in(0,1):
            hx,hy=hand[0]-q*30*s,hand[1];limb(c,[(x+34*s,y-(84-q*18)*s),(hx,hy)],CREAM,11*s);el(c,hx,hy,14*s,14*s);fs(c,CREAM,6)
def field(c,t,cols=SKY,pit=True):
    sky(c,t,cols);hills(c,0,1330);c.rectangle(-900,1330,2900,900);fs(c,h('5fbf5a'),0);line(c,[(-900,1330),(2000,1330)],INK,11)
    r=np.random.default_rng(4)
    for i in range(26):
        x=-500+r.random()*2000;y=1370+r.random()*420;line(c,[(x-9,y-16),(x,y),(x+9,y-18)],h('3f9146'),7)
def pole(c,x,y,hh,w,loops=0,yr=0,sq=0,r=0,k=1,sp=None):
    """post with `loops` turns of rope around it at height yr above the ground"""
    with at(c,x,y,1,1,r):
        rr(c,-w/2,-hh,w,hh+20,w*.16);fs(c,h('a8663a'),12);rr(c,-w/2+w*.16,-hh+14,w*.17,hh-20,w*.08);fs(c,h('c98350'),0)
        for i in range(3):line(c,[(w*.18,-hh*(.2+.27*i)),(w*.18,-hh*(.1+.27*i))],h('7d4826'),6)
        rr(c,-w*.62,-hh-w*.12,w*1.24,w*.3,w*.12);fs(c,h('d9503a'),12)
        sp=sp or w*.27;lw=w*.2
        for i in range(math.ceil(loops)):
            f=min(1,loops-i);yy=-yr+i*sp-(math.ceil(loops)-1)*sp/2;e=w/2+4-sq*w*.05
            p=[(lerp(e,-e,q/8*f),yy+sp*.5*(q/8*f-.5)+math.sin(P*q/8*f)*w*.07) for q in range(9)]
            line(c,p,INK,lw+13);line(c,p,h(TAN),lw)
            for q in range(1,8):
                a=p[q];line(c,[(a[0]-4,a[1]-lw*.34),(a[0]+4,a[1]+lw*.34)],h('9c7238'),5)
def cracks(c,x,k):
    """ground opening around the foot of the post: a clue, bigger every time we see it"""
    el(c,x,1340,50+60*k,10+12*k);fs(c,h('7f5439'),8)
    for i in range(6):
        d=(i-2.5)*(26+30*k);line(c,[(x+d*.6,1342),(x+d*1.1,1356+10*k),(x+d*1.5,1352+34*k)],INK,8)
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
def cnt(c,s,x,y,sz,k,col):
    if k>0:
        with at(c,x,y,max(.01,back(k)),None,-.04):text(c,s,0,sz*.36,sz,col,26)
def ship(c,x,y,s,t):
    with at(c,x,y+7*math.sin(t*1.6),s,s,.012*math.sin(t*1.6)):
        rr(c,60,-560,330,150,12);fs(c,h('f2f4f8'),12);rr(c,110,-690,220,140,12);fs(c,h('f2f4f8'),12)
        for i in range(4):rr(c,130+i*48,-655,32,40,6);fs(c,h('9fd0ea'),7)
        rr(c,180,-850,90,170,8);fs(c,RED,12);c.rectangle(186,-812,78,30);fs(c,(1,1,1),0)
        for i in range(5):
            for j in range(2):rr(c,440+i*110,-520+j*75-30,104,72,4);fs(c,h(('ffc928','1fb5a8','ff8a2b','6aa8ff')[(i+j*2)%4]),10)
        poly(c,[(-40,-420),(1100,-420),(1100,60),(110,60)]);fs(c,h('26436b'),14);poly(c,[(82,-40),(1100,-40),(1100,60),(110,60)]);fs(c,RED,0);line(c,[(82,-40),(1100,-40)],(1,1,1),9)
        el(c,90,-330,26,26);fs(c,INK,0)
        for i in range(6):el(c,260+i*120,-250,22,22);fs(c,h('9fd0ea'),9)
def draw(c,t):
    j=max(i for i,(a,b) in enumerate(CUT) if b<=t);n,a=CUT[j];b=CUT[j+1][1] if j+1<len(CUT) else E.T;u=t-a;p=u/(b-a);tk=talk(t);bl=(t%2.6)<.1
    if n=='hook':
        c.save();c.translate(5*math.sin(t*60),3*math.cos(t*53));field(c,t);yy=1090;pole(c,400,1334,560,90,3,1334-yy,1);cracks(c,400,.35)
        rope(c,[(443,yy-28),(545,1240)],26);rope(c,[(360,yy+30),(235,yy+88)],17)
        egg2(c,150,1334,1.25,'ok',t,(.9,-.3),(240,yy+86));truck(c,775,1334,.78,t*34,t,('mad',('o',.8),(-.7,.2)),shake=1.8);dust(c,650,1330,t,1.2,7);dust(c,1000,1330,t+.3,1,5);c.restore()
        text(c,'EGG',185,900,150,YEL,24);text(c,'VS',500,520,120,(1,1,1),22);text(c,'TRUCK',800,900,150,h('ff8a72'),24)
        pop(c,'TUG OF WAR',540,250,190,t,-.2,(1,1,1),r=-.03)
    elif n=='brag':
        rays(c,540,1000,('ff9d6c','ff8a52'),t*1.5);c.rectangle(-20,1330,1200,700);fs(c,h('5fbf5a'),0);line(c,[(-20,1330),(1100,1330)],INK,11)
        s_=abs(math.sin(t*9));brick(c,650,1334,2.15,'up' if t<F('brag',1) else 'mad',('laugh' if t<F('brag',1) else ('smirk',tk)),((-150,-60),(150,-190-20*s_)) if t<F('brag',1) else ((-150,-150-20*s_),(150,-60)),(-.8,.7),t,bl,sq=1-.04*s_)
        egg2(c,175,1334,.85,'scared' if u>.5 else 'ok',t,(.8,-.8),None);pop(c,'1 EGG',175,1010,110,t,F('brag',3),(1,1,1),r=-.05)
        if t>F('brag',6):
            for i in range(4):
                k=back((t-F('brag',6)-i*.07)/.25)
                if k>0:egg(c,70+i*98,1420-(i%2)*10,.5*k,'ok',t,(.7,-.7))
        pop(c,'HA!',300,520,220,t,S('brag'),YEL,r=-.12,hold=.5)
    elif n=='pull':
        v=t-YANK;c.save();jx,jy=jolt(t,YANK+.05,26);c.translate(jx,jy);field(c,t);pole(c,330,1334,520,66,0)
        if v<0:
            rope(c,[(150,1256),(640,1130)]);egg2(c,120,1334,.62,'ok',t,(.8,-.3),(178,1252));brick(c,800,1334,1.75,'mad','smirk',((-150,-10),(-95,20)),(-.8,.5),t,tilt=.12)
        else:
            k=cl(v/.62);ex=lerp(120,1250,k);ey=1250-820*math.sin(P*k*.8)
            brick(c,820,1334,1.75,'up','laugh',((-60,-200),(150,-200)),(lerp(-.8,.8,k),-.8),t,tilt=.1)
            rope(c,[(ex+20,ey+10),(lerp(ex,900,.5),lerp(ey,900,.5)+60),(900,830)]);egg(c,ex,ey,.75,'scared',t,(0,0),v*16)
            for i in range(5):line(c,[(ex-120-i*18,ey-60+i*30),(ex-260-i*22,ey-40+i*30)],(1,1,1),10)
        c.restore();pop(c,'YOINK!',470,420,230,t,YANK+.04,YEL,r=-.1)
    elif n=='r1':
        field(c,t);k=ease(u/.35)
        # egg stuck upside down in a bucket of mud, Brick posing behind
        brick(c,770,1334,1.25,'up','laugh' if tk<.1 else 'smile',((-140,-200+20*math.sin(t*12)),(140,-200-20*math.sin(t*12))),(-.8,.4),t)
        el(c,300,1352,250,48);fs(c,h('6b4a2f'),11);el(c,300,1344,190,30);fs(c,h('84603f'),0)
        w=.12*math.sin(t*10)*math.exp(-u*.8);egg(c,300,1262,1.45,'scared',t,(.7*math.cos(t*8),.7*math.sin(t*8)),P+w)
        el(c,300,1366,160,34);fs(c,h('6b4a2f'),0)
        for i in range(3):
            q=t*4+i*2.09;star(c,300+170*math.cos(q),1090+34*math.sin(q),26,5,YEL,q,.5,7)
        k=back((u-.02)/.22)
        with at(c,540,330,max(.01,k),None,-.03):
            rr(c,-420,-125,840,250,34);fs(c,h('24314d'),16);text(c,'EGG',-255,-28,74,(1,1,1),0);text(c,'BRICK',250,-28,74,(1,1,1),0);text(c,'0',-255,92,120,h('ff8a72'),0);text(c,'1',250,92,120,YEL,0);text(c,'-',0,60,100,(1,1,1),0)
    elif n=='idea':
        rays(c,540,1000,('7ee0d2','66d3c4'),t*2);c.rectangle(-20,1330,1200,700);fs(c,h('5fbf5a'),0);line(c,[(-20,1330),(1100,1330)],INK,11)
        ly=cl((t-F('idea',2))/1.1);pole(c,790,1334,820,120,1*ease(ly),430)
        yy=1334-430
        if ly>0:rope(c,[(1100,yy-12),(850,yy-12)],24)
        if ly>=1:rope(c,[(730,yy+14),(585,1190+8*math.sin(t*6))],24)
        egg2(c,560,1334,.9,'ok' if u>.5 else 'scared',t,(.5,-.8),(590,1180) if ly<1 else (600,1190))
        bolt(c,235,1334,1.55,'up',('smile',tk) if tk>.12 else 'laugh',((-120,-60),(150,-190+30*math.sin(t*11))),(.9,-.2),t,bl)
        if ly>0:
            c.set_line_width(20);q=t*7;c.save();c.translate(790,yy-190);c.scale(1,.34);c.new_sub_path();c.arc(0,0,150,q,q+4.4);c.restore();c.set_source_rgb(*YEL);c.stroke()
            with at(c,790+150*math.cos(q+4.4),yy-190+51*math.sin(q+4.4),.42,None,math.atan2(.34*math.cos(q+4.4),-math.sin(q+4.4))):arrow(c,60,0,1,YEL)
        pop(c,'LOOP IT!',540,260,210,t,F('idea',2),(1,1,1),r=-.04)
    elif n=='loop1':
        k=lerp(1,1.1,p);c.save();c.translate(540,900);c.scale(k,k);c.translate(-540,-900);sky(c,t,('ffe9b8','fff6dd'),False)
        sq=.5+.5*math.sin(t*9);yy=900;pole(c,540,2300,2500,330,1,1400,sq)
        rope(c,[(1200,yy-36+5*math.sin(t*30)),(706,yy-36)],62);rope(c,[(374,yy+34),(-60,yy+120)],36)
        if t>F('loop1',4):
            g=20*sq
            for sg in(-1,1):
                for dy in(-200,190):
                    with at(c,540+sg*(300-g),yy+dy,-sg,1):arrow(c,0,0,1.0,h('ff6a52'))
        c.restore()
        pop(c,'ONE LOOP',540,300,200,t,S('loop1')+.05,(1,1,1),r=-.03,hold=F('loop1',4)-S('loop1')-.05);pop(c,'SQUEEZE!',540,300,220,t,F('loop1',4),h('ff6a52'),r=.03)
    elif n=='hold':
        field(c,t);q=9*math.sin(t*24);yy=1080;pole(c,420,1334,560,92,1,254,.5+.5*math.sin(t*20));cracks(c,420,.25)
        rope(c,[(462,yy-10),(690+q,yy+4)],26);rope(c,[(376,yy+12),(200,yy+118)],20)
        egg2(c,150,1334,.95,'ok',t,(.8,-.2),(214,yy+112),r=-.06)
        brick(c,840+q,1334,1.6,'mad','o' if t<F('loop1',14) else 'sad',((-150,-30),(-90,10)),(-.9,.1),t,tilt=.24,leg=.4);dust(c,870,1330,t,-1)
        cnt(c,'x6',400,480,310,(t-F('loop1',12))/.2,YEL)
        if t>F('loop1',12):text(c,'GRIP',400,700,90,(1,1,1),20)
        for i in range(4):
            z=(t*2+i*.25)%1;el(c,760-90*z+i*60,850-140*z,9,14);fs(c,h('6ec6f5'),6)
    elif n=='truck':
        g=F('truck',4);
        if t<g:
            rays(c,540,1000,('ff9d6c','ff8a52'),t);c.rectangle(-20,1330,1200,700);fs(c,h('5fbf5a'),0);line(c,[(-20,1330),(1100,1330)],INK,11)
            brick(c,600,1334,2.1,'mad',('flat',tk) if tk>.12 else 'sad',((-190,-130-14*math.sin(t*14)),(150,-40)),(-.9,.2),t,bl);egg2(c,170,1334,.95,'ok',t,(.8,-.7),None)
            pop(c,'CHEATING!',540,330,190,t,F('truck',2),h('fff1d6'),r=-.05)
        else:
            k=out((t-g)/.7);field(c,t);jx,_=jolt(t,g+.55,12);x=lerp(1700,655,k)
            pole(c,100,1334,560,80,1,254);truck(c,x+jx,1334,1.25,-(x)/70,t,('mad','smirk',(-.7,.2)),shake=1);dust(c,x-520 if k>.95 else x+500,1330,t,1 if k>.95 else -1)
            pop(c,'HONK HONK!',540,430,190,t,F('truck',6),YEL,r=.05)
    elif n=='loop3':
        lp=1+2*ease((t-F('loop3',2))/(F('loop3',6)-F('loop3',2)));m=t>F('loop3',8)
        if t<F('loop3',6):
            field(c,t);yy=1060;w=150;pole(c,540,1334,700,w,lp,1334-yy);th=2*P*(lp-1);run=t<F('loop3',6)-.1
            # egg runs around the pole twice (in front when sin>0)
            ex=540-300*math.cos(th);dz=math.sin(th);s_=.95+.22*dz;ey=1334+60*dz
            rope(c,[(610,yy-54),(1120,yy-70)],28)
            def e_():egg2(c,ex,ey,s_,'ok',t,(math.sin(th)*.8,0),None,run=t*26 if run else 0,r=.12*math.sin(t*20))
            if dz<-.01:
                rope(c,[(540-math.copysign(70,math.cos(th)),yy+20),(ex,ey-90*s_)],20);e_();pole(c,540,1334,700,w,lp,1334-yy)
            else:
                rope(c,[(540-math.copysign(70,math.cos(th)),yy+45),(ex,ey-90*s_)],22);e_()
            pop(c,'+2 LOOPS',540,280,210,t,F('loop3',4),(1,1,1),r=-.03)
        else:
            sky(c,t,('ffe9b8','fff6dd'),False);sq=.5+.5*math.sin(t*9);pole(c,540,2300,1480,300,3,1320,sq,sp=88);yy=980
            rope(c,[(1200,yy-112),(690,yy-112)],58);rope(c,[(390,yy+112),(-60,yy+190)],22)
            t1,t2,t3=S('loop3')+2.44-.05,F('loop3',9),F('loop3',12)
            if t<t2:cnt(c,'x6',540,440,300,(t-t1)/.18,(1,1,1))
            elif t<t3:cnt(c,'x43',540,420,360,(t-t2)/.18,YEL)
            else:cnt(c,'x285',540,410,420,(t-t3)/.2,h('ff6a52'))
            t>t1 and text(c,'GRIP',540,745,100,(1,1,1),20)
    elif n=='why':
        c.save();jx=5*math.sin(t*60);c.translate(jx,3*math.cos(t*53));field(c,t);yy=1130;pole(c,300,1334,520,84,3,1334-yy,1);cracks(c,300,.75)
        rope(c,[(340,yy-28),(545,1215)],24);rope(c,[(262,yy+30),(140,yy+70)],14)
        egg2(c,105,1334,.72,'ok',t,(.9,-.3),(146,yy+68));truck(c,810,1334,.92,t*34,t,('mad',('sad',max(.35,tk)),(-.6,.3)),shake=1.6);dust(c,620,1330,t,1.3,7);dust(c,1020,1330,t+.3,1,5);c.restore()
        pop(c,'NOT MOVING?!',540,430,165,t,F('why',3),h('ff6a52'),r=-.05)
        q=.5+.5*math.sin(t*5);text(c,'z',150+20*q,1080-50*q,70,(1,1,1),12)
    elif n=='ships':
        z=lerp(1,1.08,p);c.save();c.translate(300,1200);c.scale(z,z);c.translate(-300,-1200);sky(c,t,('6ec6f5','d8f3ff'));c.rectangle(-100,1230,1400,900);fs(c,h('2f86d6'),0)
        ship(c,470,1290,.92,t)
        for i in range(9):
            x=(i*190+t*40)%1700-200;line(c,[(x,1290+(i%3)*46),(x+80,1290+(i%3)*46)],(1,1,1,.55),9)
        rr(c,-100,1300,560,900,8);fs(c,h('9aa3b2'),13);
        for i in range(3):line(c,[(-100,1420+i*130),(456,1420+i*130)],h('7d8796'),8)
        # bollard
        rope(c,[(395,1160),(553,985+7*math.sin(t*1.6))],24)
        rr(c,290,1120,120,186,14);fs(c,h('394458'),13);rr(c,262,1080,176,56,26);fs(c,h('4c5a73'),13)
        for i in range(3):yq=1170+i*34;line(c,[(288,yq+8),(350,yq+16),(412,yq)],INK,35);line(c,[(288,yq+8),(350,yq+16),(412,yq)],h(TAN),22)
        rope(c,[(290,1250),(170,1215)],16);egg2(c,110,1304,.95,'ok',t,(.9,-.5),(172,1213))
        # sailor hat
        rr(c,62,1118,96,26,10);fs(c,(1,1,1),8);c.new_sub_path();c.arc(110,1120,34,P,2*P);c.close_path();fs(c,(1,1,1),8);c.restore()
        pop(c,'REAL SHIPS',540,260,190,t,F('ships',2),(1,1,1),r=-.03)
    elif n=='pole':
        v=t-SNAP;yy=1130
        if v<0:
            lean=.05+.22*ease((t-F('pole',5))/(SNAP-F('pole',5)));vb=.012*math.sin(t*60);c.save();c.translate(4*math.sin(t*66),0);field(c,t)
            pole(c,300,1334,520,84,3,1334-yy,1,lean+vb);q=(1334-yy)*math.sin(lean)
            el(c,300,1342,110,22);fs(c,h('7f5439'),9)
            for i in range(5):line(c,[(300+(i-2)*36,1340),(300+(i-2)*64,1340+(26 if i%2 else 44))],INK,8)
            rope(c,[(340+q,yy-28),(545,1215)],24);rope(c,[(262+q*.9,yy+30),(150,yy+70)],14)
            egg2(c,105,1334,.72,'ok' if t<F('pole',5) else 'scared',t,(.9,-.3),(156,yy+68));truck(c,810,1334,.92,t*34,t,('mad','flat',(-.6,.3)),shake=1.6);dust(c,620,1330,t,1.3,7);c.restore()
            pop(c,'NEVER LET GO',540,430,165,t,F('pole',2),(1,1,1),r=-.03,hold=F('pole',5)-F('pole',2));pop(c,'CRACK...',330,640,170,t,F('pole',5)+.08,h('ff8a72'),r=-.1)
        else:
            jx,jy=jolt(t,SNAP,40);c.save();c.translate(jx,jy);sc=v*1500;sky(c,t)
            hills(c,(sc*.5)%660);c.rectangle(-100,1330,1400,900);fs(c,h('5fbf5a'),0);line(c,[(-100,1330),(1200,1330)],INK,11)
            for i in range(9):x=(i*170-sc)%1530-200;line(c,[(x-14,1450+(i%3)*120),(x+70,1450+(i%3)*120)],h('3f9146'),10)
            bo=abs(math.sin(t*13))*40;tx=lerp(810,860,cl(v))
            truck(c,tx,1334-bo*.3,.92,t*30,t,('up',('o',.8),(-.8,-.2)),r=-.05+.03*math.sin(t*11));dust(c,tx-300,1330,t,1.4,6)
            # the ripped-out pole is towed like a sled, egg riding it
            with at(c,330,1290-bo,1,1,-.1+.06*math.sin(t*12)):
                rr(c,-230,-40,440,80,14);fs(c,h('a8663a'),12);rr(c,-215,-26,400,16,8);fs(c,h('c98350'),0);rr(c,190,-52,28,104,10);fs(c,h('d9503a'),12)
                poly(c,[(-225,-40),(-290,-20),(-245,-4),(-300,18),(-225,40)]);fs(c,h('7f5439'),11)
                for i in range(3):line(c,[(70+i*36,-44),(62+i*36,0),(70+i*36,44)],INK,35);line(c,[(70+i*36,-44),(62+i*36,0),(70+i*36,44)],h(TAN),22)
                egg2(c,-80,-42,.9,'ok',t,(.8,-.2),(30,-105),r=.1*math.sin(t*12))
            rope(c,[(30+330,1180-bo),(450,1240-bo)],14);rope(c,[(478,1250-bo),(tx-315,1262)],24);c.restore()
            for i in range(6):y=350+i*130;x=1080-((t*2600+i*433)%1700);line(c,[(x,y),(x+260,y)],(1,1,1,.8),9)
            pop(c,'WHEEEE!',400,480,220,t,SNAP+.1,YEL,r=-.08)
    elif n=='won':
        sky(c,t);hills(c,0,1330);c.rectangle(-100,1330,1300,900);fs(c,h('5fbf5a'),0);line(c,[(-100,1330),(1200,1330)],INK,11)
        # haystack crash
        el(c,820,1330,400,300);c.save();fs(c,h('e8bd4e'),13);c.restore();c.rectangle(380,1336,800,320);fs(c,h('5fbf5a'),0);line(c,[(380,1330),(1200,1330)],INK,11)
        r=np.random.default_rng(5)
        for i in range(34):
            q=r.random()*P;k=r.random()**.5*.9;x=820+400*k*math.cos(q);y=1322-290*k*math.sin(q);aa=r.random()*3;line(c,[(x,y),(x+44*math.cos(aa),y-44*math.sin(aa))],h('c4932c'),8)
        with at(c,930,1120,.8,None,.75):
            for q in(-1,1):wheel(c,q*150,0,64,t*3*math.exp(-u*.6))
        brick(c,610,1334,1.5,'sad' if t>F('won',1)-.1 else 'sad',('smile',tk) if tk>.12 else 'flat',((-150,-60),(150,-190+10*math.sin(t*8))) if t<F('won',3) else ((-150,-150),(150,-150)),(-.9,.1),t,bl,tilt=.05*math.sin(t*3))
        for i in range(5):line(c,[(540+i*34,800+(i%2)*14),(530+i*40,745+(i%2)*20)],h('e8bd4e'),11)
        # egg on the pole with the rope, medal
        rr(c,60,1262,330,72,14);fs(c,h('a8663a'),12);k=back((u-.25)/.3)
        look=(.9,-.3) if t<F('won',3) or t>F('won',4)-.05 else (0,0)
        egg2(c,215,1264,1.0,'ok',t,look,None,r=.03*math.sin(t*4))
        if k>0:
            with at(c,215,1300,k*1.25):poly(c,[(-22,10),(-34,64),(0,46),(34,64),(22,10)]);fs(c,RED,8);el(c,0,0,32,32);fs(c,YEL,9);text(c,'1',0,16,42,INK,0)
        if t>F('won',3) and t<F('won',4)+.2:pop(c,'...',215,960,170,t,F('won',3)+.28,(1,1,1),r=0)
        confetti(c,t,a+.2,34)
        pop(c,'EGG WINS',540,330,200,t,a+.12,YEL,r=-.03)
    elif n=='next':
        rays(c,540,1000,('37c9ba','1fb5a8'),t*1.5);c.rectangle(-20,1330,1200,700);fs(c,h('b57a48'),0);line(c,[(-20,1330),(1100,1330)],INK,11)
        k=back(u/.22);j=5*math.sin(t*44);rr(c,455+j*.5,1334-640*k,70,640*k,8);fs(c,h('a8663a'),13);el(c,440+j*.5,1040,18,18);fs(c,YEL,8);el(c,540+j*.5,1040,18,18);fs(c,YEL,8)
        egg2(c,300,1334,1.35,'ok',t,(.8,-.2),None);
        for q in(0,1):limb(c,[(360,1230-q*22),(448+j*.5,1190-q*60)],CREAM,15);el(c,448+j*.5,1190-q*60,18,18);fs(c,CREAM,7)
        brick(c,770+j,1334,1.45,'mad',('o',.6),((-160,-20),(-155,60)),(-.8,.2),t,tilt=-.1,leg=-.3)
        text(c,'NEXT',540,270,150,(1,1,1),24);text(c,'BRICK VS A DOOR',540,440,135,YEL,26)
        kk=back((u-.35)/.25)
        if kk>0:
            with at(c,540,570,max(.01,kk)*(1+.03*math.sin(t*9))):rr(c,-360,-52,720,104,52);fs(c,h('e2392f'),12);text(c,'SUBSCRIBE TO SEE WHO WINS',0,22,60,(1,1,1),0)
def sound():
    s=Snd(E.T,18);beat=np.zeros(s.N);t=0;n=0;st=60/132/2
    def put(t,a,g):
        i=int(t*SR);e=min(s.N,i+len(a))
        if e>i:beat[i:e]+=a[:e-i]*g
    while t<E.T:
        r=[0,5,7,3][(n//16)%4];sc=[0,4,7,12,9,7,4,2];z=s.q(.28)
        if n%2==0:put(t,np.sin(2*P*55*2**(r/12)*z)*np.exp(-z*9)+.3*np.sin(2*P*110*2**(r/12)*z)*np.exp(-z*11),.85)
        if n%8==4:put(t,s.f(s.n(.14),[1200,7000])*np.exp(-s.q(.14)*30),.4)
        z=s.q(.18);put(t,np.sin(2*P*220*2**((r+sc[(n*5)%8])/12)*z)*np.exp(-z*17),.32)
        z=s.q(.05);put(t,s.f(s.n(.05),[6000,13000])*np.exp(-z*90),.18 if n%2 else .08);t+=st;n+=1
    g=np.ones(s.N)
    for x,y in((C0['r1'],C0['idea']),(F('pole',5),SNAP),(C0['won'],C0['next'])):g[int(x*SR):int(y*SR)]=.12
    s.mus=beat*.17*g
    def snd(n,t,g=1,d=None,f0=0):
        x=load(n)[int(f0*SR):];x=x[:int(d*SR)] if d else x;k=min(len(x),2400);x=x.copy();x[-k:]*=np.linspace(1,0,k);s.add(t,x,g)
    s.motor(0,C0['brag'],.8,130,230);snd('corde',0,.6,1.8);s.boom(0,.9);s.ding(F('hook',4),.5)
    s.popp(F('brag',3),.7,700)
    for i in range(4):s.popp(F('brag',6)+i*.07,.5,560+80*i)
    s.whoosh(YANK,.6,1.2);s.popp(YANK,.9,300);s.splat(C0['r1'],1.1);s.ding(C0['r1']+.12,.5)
    s.popp(F('idea',2),.8);s.whoosh(F('idea',2),.8,.6);snd('corde',F('idea',2)+.2,.5,1)
    s.boom(S('loop1'),.5);snd('corde',F('loop1',4),.8,1.2);snd('bois',C0['hold'],.5,1.8,.6);s.ding(F('loop1',12),.9);s.popp(F('loop1',12),.8,640)
    g0=F('truck',4);s.motor(g0,C0['loop3']-g0,.9,60,120)
    for k in(0,.24):
        q=s.q(.17);s.add(F('truck',6)+k,(np.sign(np.sin(2*P*392*q))+np.sign(np.sin(2*P*494*q)))*.16*np.minimum(1,(.17-q)*60),1)
    for i in range(12):s.popp(F('loop3',2)+i*.12,.25,380+20*(i%3))
    snd('corde',F('loop3',3),.6,1.4);t1,t2,t3=S('loop3')+2.39,F('loop3',9),F('loop3',12)
    s.ding(t1,.5);s.ding(t2,.7);s.boom(t3,1);s.ding(t3,1);snd('corde',t2,.6,1.2)
    s.motor(C0['why'],C0['ships']-C0['why'],1,140,230);snd('bois',C0['why']+.3,.5,1.6,.5)
    s.whoosh(C0['ships'],.6,.5);q=s.q(1.4);s.add(C0['ships']+.35,(np.sin(2*P*98*q)+.6*np.sin(2*P*147*q)+.3*np.sin(2*P*196*q))*np.minimum(1,q*9)*np.minimum(1,(1.4-q)*4),.32)
    s.motor(C0['pole'],SNAP-C0['pole'],.8,140,240);snd('bois',F('pole',5)-.1,1,1.2,.4);s.crunch(F('pole',5),.6,.8)
    s.boom(SNAP,1.1);s.crunch(SNAP,.35,1);s.motor(SNAP,C0['won']-SNAP,.9,240,340);s.whoosh(SNAP+.05,.9,1)
    s.boom(C0['won'],1);s.crunch(C0['won'],.6,.7);s.ding(a:=C0['won']+.15,.8);s.popp(F('won',3)+.28,.6,300);s.popp(F('won',3)+.42,.6,300);s.popp(F('won',4),.6,300)
    nx=C0['next'];s.boom(nx+.05,1);s.crunch(nx+.05,.15,.5);s.ding(nx+.4,.8);snd('bois',nx+.2,.5,1.5,.5)
    v=np.pad(V,(0,max(0,s.N-len(V))))[:s.N];e=np.convolve(np.abs(v[::480]),np.ones(14)/14,'same');du=1-.6*np.clip(np.repeat(e,480)[:s.N]*9,0,1);du=np.pad(du,(0,s.N-len(du)),mode='edge')
    x=np.tanh((v*1.15+s.x*.42*(.5+.5*du)+s.mus*du)*1.1);sf.write('ep08_mix.wav',np.stack([x,x],1)/np.abs(x).max()*.9,SR)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='t':
        ts=[float(x) for x in sys.argv[2:]]
        if not ts:
            for i,(n,a) in enumerate(CUT):
                b=CUT[i+1][1] if i+1<len(CUT) else E.T;k=3 if b-a>2 else 2;ts+=[a+(b-a)*(q+.6)/k for q in range(k)]
        E.sheet(draw,ts,'sheet.jpg',cols=8)
    if m in'sr':sound()
    if m=='r':E.render(draw,'ep08_mix.wav','ep08.mp4')
