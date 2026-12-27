import sys
from engine import *
E=Ep('ep01');S,N=E.st,E.en
CR1=N('run1')+.32;CR2=N('run2')+.32;WX=905
KT=E.word('kick','kicks')+.12
def rivets(c,pts):
    for p in pts:el(c,*p,6,6);fs(c,h('3d4552'),0)
def steel(c,x,a=0,eg='ok',t=0,look=(0,0),y=GY,sc=1,shine=0):
    with at(c,x,y,sc):
        shadow_=0
        poly(c,[(0,-175),(0,-62),(-505,-62),(-505,-190),(-440,-205),(-400,-330),(-175,-330),(-135,-205),(-30,-200)]);fs(c,STEEL,11)
        poly(c,[(-388,-212),(-358,-306),(-292,-306),(-292,-212)]);fs(c,h('cfeaf7'),8)
        poly(c,[(-272,-212),(-272,-306),(-194,-306),(-158,-212)]);fs(c,h('cfeaf7'),8)
        c.save();poly(c,[(-272,-212),(-272,-306),(-194,-306),(-158,-212)]);c.clip()
        if eg=='yolk':egg(c,-212,-248,.52,'yolk')
        elif eg:egg(c,-225,-246,.58,eg,t,look)
        c.restore();poly(c,[(-272,-212),(-272,-306),(-194,-306),(-158,-212)]);fs(c,(1,1,1,0),8)
        rr(c,-18,-128,30,62,6);fs(c,h('454d5b'),9);el(c,-30,-160,15,17);fs(c,h('fff3b0'),7)
        rivets(c,[(-480,-170),(-480,-90),(-420,-90),(-345,-90),(-280,-90),(-215,-90),(-60,-185),(-90,-185),(-60,-90)])
        line(c,[(-292,-200),(-292,-70)],INK,6);line(c,[(-140,-200),(-140,-70)],INK,6)
        for wx in(-395,-105):wheel(c,wx,-50,56,a)
def soft(c,x,L=190,a=0,eg='ok',t=0,look=(0,0),y=GY,sc=1,door=0,dent=0,hi=0):
    """x = nose tip, L = nose length (190 = new, 45 = crushed)"""
    k=1-L/190
    with at(c,x,y,sc):
        with at(c,-L,0):
            poly(c,[(8,-205),(8,-62),(-330,-62),(-335,-170),(-300,-200),(-262,-318),(-70,-318),(-10,-205)]);fs(c,TEAL,11)
            poly(c,[(-246,-208),(-222,-296),(-160,-296),(-160,-208)]);fs(c,h('d8f4fb'),8)
        w=[]
        n=8
        top=[(-L+2,-203)]+[(-L+L*i/n,-196+30*(i/n)**2*(1-k)+(18*k if i%2 else -44*k)) for i in range(1,n+1)]
        bot=[(-L*i/n,-62+(12*k if i%2 else -8*k)) for i in range(0,n+1)]
        poly(c,top+bot);fs(c,TEAL if not hi else h('ff6b4a'),11)
        if k>.15:
            for i in range(1,n):
                if i%2==0:line(c,[(-L+L*i/n,-190-30*k),(-L+L*i/n+4,-70)],h('0d6f67'),7)
        elif dent:
            c.move_to(-8,-150);c.curve_to(-70,-140,-70,-95,-8,-84);fs(c,h('128a7e'),8)
        if k<.5:el(c,-26,-150,15,17);fs(c,h('fff3b0'),7);rr(c,-14,-112,24,40,8);fs(c,h('148c81'),8)
        with at(c,-L,0):
            # door opening + window
            D=[(-150,-70),(-150,-300),(-82,-300),(-22,-205),(-22,-70)]
            if door:poly(c,D);fs(c,h('0b4b47'),8)
            W_=[(-140,-208),(-140,-292),(-88,-292),(-36,-208)]
            if not door:
                poly(c,W_);fs(c,h('d8f4fb'),8);c.save();poly(c,W_);c.clip();
                if eg:egg(c,-92,-238,.56,eg,t,look)
                c.restore();poly(c,W_);fs(c,(1,1,1,0),8);line(c,[(-150,-205),(-150,-70)],INK,6);rr(c,-136,-180,34,12,6);fs(c,h('0d6f67'),5)
            for wx,on in((-235,1),):wheel(c,wx,-50,54,a)
        wheel(c,-min(100,L*.55)-(18 if k>.4 else 0),-50,54,a)
def wall(c,x=WX,sh=0,crack=0):
    x+=sh;rr(c,x,GY-520,260,530,10);fs(c,h('b9bec9'),12)
    c.save();rr(c,x+6,GY-514,250,518,8);c.clip()
    for i in range(-3,12):poly(c,[(x+0,GY-460+i*110),(x+70,GY-515+i*110),(x+70,GY-460+i*110),(x,GY-405+i*110)]);fs(c,YEL if i%2 else INK,0)
    c.restore();line(c,[(x+70,GY-515),(x+70,GY+4)],INK,8)
    if crack:line(c,[(x+70,GY-260),(x+130,GY-300),(x+110,GY-210),(x+190,GY-230)],INK,7)
def cam(c,z=1,cx=540,cy=1000,dx=0,dy=0):c.translate(540+dx,1000+dy);c.scale(z,z);c.translate(-cx,-cy)
def jolt(t,t0,a=34):
    u=t-t0
    return (0,0) if u<0 or u>.6 else (a*math.exp(-u*7)*math.sin(u*75),a*.7*math.exp(-u*7)*math.cos(u*62))
def debris(c,x,y,t,t0,n=16,cols=('1fb5a8','ffc928','ffffff'),v=900,seed=3):
    u=t-t0
    if u<0 or u>1.3:return
    r=np.random.default_rng(seed)
    for i in range(n):
        a=-P*(.35+.62*r.random());s=v*(.4+.7*r.random());X=x+s*math.cos(a)*u;Y=y+s*math.sin(a)*u+1500*u*u*.5
        if Y<GY+30:
            with at(c,X,Y,1,1,u*9+i):rr(c,-14,-9,28,18,4);fs(c,h(cols[i%len(cols)]),6)
def crush(u,d=.42):return lerp(190,42,out(u/d))
def seq(t):
    ids=[('hook',0),('brick',S('brick')-.12),('bolt',S('bolt')-.1),('kick',S('kick')-.08),('setup',S('setup')-.12),('seat',E.word('setup','and')-.05),('run1',S('run1')-.1),('egg1',S('egg1')-.08),('run2',S('run2')-.12),('egg2',S('egg2')-.08),('why1',S('why1')-.1),('name',S('name')-.1),('end',S('end')-.12)]
    j=max(i for i,(a,b) in enumerate(ids) if b<=t);return ids[j][0],ids[j][1],(ids[j+1][1] if j+1<len(ids) else E.T)
def draw(c,t):
    n,a,b=seq(t);u=t-a;p=u/(b-a);bl=(t%2.7)<.1
    if n=='hook':
        t0=.42;d=jolt(t,t0,46);z=1.0+.10*ease((t-t0)/.3)
        zz=ease((t-S('hook2')-.15)/.8);z=lerp(z,2.15,zz)
        if t<t0:X=WX-(t0-t)*2300;L=190
        else:X=WX;L=crush(t-t0,.5)
        cam(c,z,lerp(560,WX-L-95,zz),lerp(1000,1125,zz),*d);bg(c,t=t,scroll=min(t,t0)*2300);wall(c,sh=10*math.exp(-max(0,t-t0)*9)*(t>t0),crack=t>t0)
        if t<t0:
            for i in range(6):line(c,[(X-420-i*37%90,GY-90-i*42),(X-680-i*53%170,GY-90-i*42)],(1,1,1,.8),10)
        else:
            for i in range(3):puff(c,WX-30-i*60,GY-330-i*26-(t-t0)*90,60+50*(t-t0),max(0,.85-(t-t0)*.45),h('e9edf2'))
        soft(c,X,L,t*20 if t<t0 else 8,'ok' ,t,(.7,-.1) if t<t0+.9 else (0,.1))
        debris(c,WX-20,GY-160,t,t0,20)
        if t0<=t<t0+.5:star(c,WX-10,GY-150,190*back((t-t0)/.16),12,YEL,.2);star(c,WX-10,GY-150,110*back((t-t0)/.16),12,(1,1,1),.5,lw=0)
    elif n=='brick':
        cam(c,lerp(1.0,1.06,p),550,1030);bg(c,('ffd9a0','fff0d2'),t,road=False,ground='c98f5a')
        steel(c,1010,sc=1.12,eg=None);ph=(t*2.6)%1;sw=math.sin(ph*2*P)
        hx,hy=175+30*sw,-150-95*max(0,sw);brick(c,250,GY+20,1.05,'mad','smirk',((-150,-60),(hx,hy)),(.7,.2),t,bl)
        with at(c,250+1.05*hx,GY+20+1.05*(hy-190),1.05,1.05,-.5+.75*(1-max(0,sw))):rr(c,-10,-120,20,130,8);fs(c,h('8a5a33'),8);rr(c,-52,-165,104,58,10);fs(c,h('9aa3b2'),9)
        if sw<-.75:star(c,490,1130,75,8,YEL,t*9)
        pop(c,'STEEL',560,560,190,t,E.word('brick','solid'),h('e8edf5'))
    elif n=='bolt':
        cam(c,lerp(1.05,1.17,p),560,1040);bg(c,('b6f0dc','e9fff6'),t,road=False,ground='6cc48a')
        q=E.word('bolt','soft') or S('bolt')+1.4;sq=max(0,math.sin((t-q)*9))*math.exp(-max(0,t-q)*.6) if t>q else 0
        soft(c,640,190-55*sq,0,None,sc=1.12);bolt(c,860,GY+20,1.1,'up','smile',((-175-0*sq+22*sq*-1,-10),(120,-120-20*math.sin(t*6))),(-.7,.1),t,bl)
        pop(c,'SQUISH',560,560,190,t,q,h('9ff5e8'))
    elif n=='kick':
        k=t-KT;d=jolt(t,KT,22);la=E.word('kick','he')
        cam(c,lerp(1.05,1.2,p),500,1050,*d);bg(c,('b6f0dc','e9fff6'),t,road=False,ground='6cc48a')
        lg=0 if k<-.25 else (-1.1*ease((k+.25)/.15) if k<-.08 else 2.6*(1-ease((k-.05)/.3)))
        L_=t>la-.05
        with at(c,-60,0):
            soft(c,640,190,0,None,sc=1.12,dent=k>0)
            bolt(c,120,GY+8,.0001)
        brick(c,820,GY+20,1.12,'mad' if not L_ else 'n','laugh' if L_ else 'smirk',((-150,-60),(150,-60)) if not L_ else ((-105,20),(110,20)),(-.7,.2),t,L_ ,-max(-1,lg),(-.10 if L_ else 0)+(.05*math.sin(t*22) if L_ else 0),1+(.05*math.sin(t*22) if L_ else 0))
        if 0<=k<.35:star(c,560,1190,100*back(k/.12),9,YEL,.3)
        if L_:
            for i in range(3):text(c,'HA',330+i*170,640-abs(math.sin(t*9+i))*50-i*35,120,YEL if i%2 else (1,1,1),16)
    elif n=='setup':
        z=lerp(1.0,1.08,p);cam(c,z,560,1050);bg(c,t=t);wall(c)
        y1=GY;x=lerp(-200,560,out(u/.5));steel(c,x+0,sc=.0001)
        brick(c,190,GY+16,.95,'mad','smirk',((-60,-10),(60,-10)),(.8,0),t,bl);bolt(c,470,GY+16,.98,'up','smile',((-90,-20),(130,-200)),(.8,0),t,bl)
        q=E.word('setup','one');q3=E.word('setup','35');pop(c,'1 WALL',600,560,170,t,q,hold=q3-q);q=q3
        if t>=q:
            s=back((t-q)/.2)
            with at(c,540,640,s):
                pass
            rr(c,300-20,650,520,200,30);c.new_path()
        if t>=q:
            with at(c,560,560,1.25*back((t-q)/.2)):
                el(c,0,0,135,135);fs(c,(1,1,1),0);el(c,0,0,135,135);fs(c,(1,1,1),14);el(c,0,0,112,112);c.set_source_rgb(*h('e23d2e'));c.set_line_width(18);c.stroke();text(c,'35',0,34,118,INK,0);text(c,'MPH',0,82,36,INK,0)
    elif n=='seat':
        rays(c,540,900,('8fe3ff','6fd2f5'),t)
        for i,(x,col,s) in enumerate(((290,STEEL,0),(790,TEAL,.12))):
            e=back((u-s)/.25);yy=1050+18*math.sin(t*5+i)
            with at(c,x,yy,max(.01,e)):
                rr(c,-150,-40,300,240,50);fs(c,col,12);rr(c,-120,-260,240,290,60);fs(c,tuple(v*.82 for v in col),12);egg(c,0,-60,1.35,'ok',t,(math.sin(t*3),0));line(c,[(-108,12),(108,66)],INK,32);line(c,[(-108,12),(108,66)],h('e23d2e'),20)
        text(c,'BRICK',290,1350,86,h('ffd0c4'),16)
        if u>.15:text(c,'BOLT',790,1350,86,h('c4fff7'),16)
    elif n=='run1':
        d=jolt(t,CR1,60);v=2400
        X=WX-(CR1-t)*v if t<CR1 else WX-26*math.exp(-(t-CR1)*6)*abs(math.sin((t-CR1)*20))
        cam(c,lerp(1.16,1.24,ease((t-CR1)/.4)),lerp(590,560,ease((t-CR1-.5)/.3)),1075,*d);bg(c,t=t,scroll=min(t,CR1)*900);wall(c,sh=22*math.exp(-max(0,t-CR1)*8)*(t>CR1),crack=t>CR1)
        if t<CR1-.42:
            brick(c,300,GY+16,1.05,'mad','smirk',((-150,-60),(150,-250)),(.8,0),t)
        else:steel(c,X,t*20 if t<CR1 else 5,'ok' if t<CR1 else None,t,(1,0))
        if t>CR1:
            with at(c,X-1,GY):
                pass
        if CR1<=t<CR1+.45:star(c,WX,GY-160,210*back((t-CR1)/.14),12,YEL,.2);star(c,WX,GY-160,120*back((t-CR1)/.14),12,(1,1,1),.5,lw=0)
        pop(c,'CLANG!',560,640,220,t,CR1,h('e8edf5'),hold=.75)
        if t>=S('ok1'):
            brick(c,235,GY+40,1.0,'mad','laugh',((-170,-190-30*math.sin(t*20)),(170,-190+30*math.sin(t*20))),(.7,0),t)
            for i in range(4):
                s=(t*2+i*.31)%1;star(c,520+i*95,1010+40*math.sin(i*2)+40,34*math.sin(P*s),4,(1,1,1),P/4,.35,6)
    elif n=='egg1':
        q=E.word('egg1','breakfast') or S('egg1')+.6
        if t<q-.03:
            rays(c,540,900,('cfd6e2','bcc5d4'),t);rr(c,120,560,840,680,60);fs(c,STEEL,16);rr(c,190,630,700,540,40);fs(c,h('cfeaf7'),14)
            c.save();rr(c,190,630,700,540,40);c.clip();d=math.exp(-u*3)
            for i in range(4):line(c,[(300+i*130,1160),(380+i*130,1160-60*(i%2)),(330+i*130,900)],(1,1,1,.5),20)
            egg(c,540,900,3.0,'yolk',t);c.restore()
        else:
            rays(c,540,900,('ffd84d','ffc21f'),t);k=back((t-q)/.2)
            with at(c,540,930,k,None,-.12*(1-ease((t-q)/.3))):
                rr(c,300,-32,330,64,30);fs(c,h('3a3f4b'),14);el(c,0,0,335,300);fs(c,h('3a3f4b'),16);el(c,0,0,280,246);fs(c,h('565d6d'),0);egg(c,-10,6,1.85,'yolk',t)
                for i in range(3):
                    x=-120+i*120;c.move_to(x,-250);c.curve_to(x+40,-300,x-40,-350,x+10*math.sin(t*5+i),-410);c.set_source_rgba(1,1,1,.75);c.set_line_width(16);c.stroke()
    elif n=='run2':
        s0=CR2;w=S('wreck');v=2400;d=jolt(t,s0,44)
        if t<s0:X=WX-(s0-t)*v;L=190
        else:X=WX;L=crush(t-s0,.75)
        cam(c,lerp(1.16,1.26,ease((t-s0)/.5)),590,1080,*d);bg(c,t=t,scroll=min(t,s0)*900);wall(c,sh=8*math.exp(-max(0,t-s0)*8)*(t>s0),crack=1)
        if t<s0-.42:bolt(c,300,GY+16,1.1,'up','smile',((-120,-40),(130,-250)),(.8,0),t)
        else:
            if t>s0:
                for i in range(4):puff(c,WX-30-i*62,GY-300-i*30-(t-s0)*70,55+40*(t-s0),max(0,.8-(t-s0)*.28),h('dfe4ea') if i%2 else h('a9b0bb'))
            soft(c,X,L,t*20 if t<s0 else 5,None if t<0 else ('ok' if t<s0 else 'scared'),t,(1,0))
        debris(c,WX-30,GY-180,t,s0,26)
        pop(c,'CRUNCH!',585,620,200,t,s0,h('9ff5e8'),hold=.8)
        if t>=w:brick(c,275,GY+40,.95,'n','laugh',((-105,20),(120,-150)),(.7,0),t,True,0,.05*math.sin(t*22))
    elif n=='egg2':
        dt=E.word('egg2','falls') ;rt=E.word('egg2','egg') ;pf=E.word('egg2','perfect')
        cam(c,lerp(1.18,1.32,p),lerp(620,470,ease((t-rt)/.8)),1070);bg(c,t=t);wall(c,crack=1);soft(c,WX,42,5,None,t,door=1 if t>=dt else 0)
        if t>=dt:   # falling door
            q=min(1,(t-dt)/.35);x=WX-42-86
            with at(c,x-25*q,GY-66+60*q,1,1,-1.45*q*q):poly(c,[(-64,0),(-64,-228),(4,-228),(64,-135),(64,0)]);fs(c,TEAL,10);poly(c,[(-52,-140),(-52,-216),(0,-216),(48,-140)]);fs(c,h('d8f4fb'),7)
        q=cl((t-rt)/.75);x=lerp(WX-150,430,out(q));y=GY-90+8-(1-q)*60*abs(math.cos(q*7));
        egg(c,x,y,1.05,'ok',t,(-.3,-.1),-4*P*out(q) if t>=rt else 0) if t>=rt else egg(c,WX-130,GY-150,.6,'ok',t)
        if t>=pf:
            for i in range(5):star(c,430+230*math.cos(i*1.25+t),GY-130+190*math.sin(i*1.25+t)-60,30+8*math.sin(t*9+i),4,YEL,P/4,.35,7)
            bolt(c,180,GY+30,1.0,'up','laugh',((-130,-230),(130,-230)),(.6,.2),t)
    elif n=='why1':
        w2=S('why2')-.05;q1=S('why1')+.55;q2=w2+.1
        c.set_source_rgb(*h('16243d'));c.paint()
        for i in range(0,W+1,90):line(c,[(i,0),(i,H)],(1,1,1,.05),3)
        for i in range(0,H+1,90):line(c,[(0,i),(W,i)],(1,1,1,.05),3)
        def lane(y,kind,t0,on):
            dim=1 if on else .35
            c.rectangle(0,y+4,W,10);c.set_source_rgba(1,1,1,.35*dim);c.fill();c.save();c.translate(0,y-GY)
            wall(c,820);cy=((t-t0)%2.0) if t>=t0 else 0;m=cy-.45
            if kind=='s':
                X=820-24*max(0,(-m)/.45)*22 if m<0 else 820+ (0)
                steel(c,X,0,'ok' if m<.03 else 'yolk',t,(1,0),sc=.95)
            else:
                X=820-24*max(0,(-m)/.45)*22 if m<0 else 820;L=190 if m<0 else lerp(190,42,out(m/.9))
                soft(c,X,L,0,'ok',t,(1,0),sc=.95,hi=1 if m>0 else 0)
            c.restore()
            if not on:c.rectangle(0,y-540,W,560);c.set_source_rgba(.09,.14,.24,.72);c.fill()
        s1=t<w2;lane(800,'s',q1,True);lane(1410,'b',q2,not s1)
        def tag(y,t0,dist,gs,col,fr):
            if t<t0:return
            k=back((t-t0)/.2)
            with at(c,215,y-560,k):text(c,dist,0,0,86,(1,1,1),14)
            c.rectangle(400,y-618,400,54);c.set_source_rgba(1,1,1,.18);c.fill();c.rectangle(400,y-618,400*fr*out((t-t0-.3)/.4),54);c.set_source_rgb(*col);c.fill();text(c,gs,925,y-562,82,col,12)
        tag(800,E.word('why1','4') or q1+1.4,'4 INCHES','123 G',h('ff5a45'),1)
        if not s1:tag(1410,E.word('why2','2') or q2+1.2,'2 FEET','20 G',h('3fe0a2'),20/123)
    elif n=='name':
        c.set_source_rgb(*h('16243d'));c.paint()
        for i in range(0,W+1,90):line(c,[(i,0),(i,H)],(1,1,1,.05),3)
        for i in range(0,H+1,90):line(c,[(0,i),(W,i)],(1,1,1,.05),3)
        with at(c,540,1150,1.0+.05*p):
            X=430;pl=.5+.5*math.sin(t*8)
            c.move_to(-430,-70);c.curve_to(-440,-190,-360,-205,-270,-215);c.curve_to(-190,-330,-80,-340,30,-335);c.curve_to(130,-330,190,-270,235,-215);c.curve_to(330,-205,430,-190,X,-70);c.close_path();fs(c,h('24406b'),10,(1,1,1))
            for sg in(1,-1):   # front and rear zones
                a0,a1=(235,X) if sg>0 else (-430,-275)
                c.save();c.rectangle(a0,-360,a1-a0,320);c.clip();c.move_to(-430,-70);c.curve_to(-440,-190,-360,-205,-270,-215);c.curve_to(-190,-330,-80,-340,30,-335);c.curve_to(130,-330,190,-270,235,-215);c.curve_to(330,-205,430,-190,X,-70);c.close_path();c.set_source_rgba(*h('ff5a45'),.55+.45*pl);c.fill()
                for i in range(5):line(c,[(a0+i*40,-60),(a0+20+i*40,-230)],(1,1,1,.7),7)
                c.restore()
            rr(c,-240,-318,450,240,50);c.set_source_rgb(*h('3fe0a2'));c.set_line_width(14);c.stroke();egg(c,20,-190,.95,'ok',t,(math.sin(t*2),0));egg(c,-140,-190,.95,'ok',t,(math.sin(t*2),0))
            for wx in(-290,290):wheel(c,wx,-62,72,t*3)
        if t>=(q:=E.word('name','crumple')):
            with at(c,540,560,back((t-q)/.2)):text(c,'CRUMPLE ZONE',0,0,165,h('ff5a45'),20)
        text(c,'SAFETY CAGE',540,1290,58,h('3fe0a2'),8)
    else:
        rays(c,540,1000,('ffd84d','ffc21f'),t);c.rectangle(0,GY+20,W,H);c.set_source_rgb(*h('e0a40f'));c.fill()
        w2=E.word('end','so')
        soft(c,980,42,5,None,t,y=GY+10,sc=1.05,door=1)
        for i in range(2):puff(c,900-i*50,GY-290-((t*90+i*60)%150),50,.6,h('a9b0bb'))
        brick(c,190,GY+40,1.0,'sad','o',((-105,20),(110,20)),(.8,0),t,bl);bolt(c,470,GY+40,1.05,'up','smile',((-90,-20),(150,-190)),(.3,-.2),t,bl)
        egg(c,470+1.05*150,GY+40-1.05*300-70,.8,'ok',t,(0,0),.1*math.sin(t*9))
if __name__=='__main__':
    if sys.argv[1]=='t':
        ts=[.2,.5,1.2,3.6,5.8,7.2,9.2,10.4,11.9,13.2,15.6,17.6,19.2,20.7,21.7,22.8,24.0,24.8,25.8,26.6,27.8,29.7,30.6,31.6,34.2,37.2,40,42,44.5,47.3];E.sheet(draw,ts,'sheet.jpg',10)
    else:
        s=Snd(E.T);s.whoosh(0,.5,.8);s.boom(.42,.9);s.crunch(.42,.8,.9)
        q=S('brick')
        for i in range(8):s.clang(q+.15+i/2.6*1,.3 if i%1==0 else 0,1.2)
        z=E.word('bolt','soft') or S('bolt')+1.4;s.popp(z+.1,.6,300);s.popp(z+.75,.5,260)
        s.boom(KT,.4);s.popp(KT,.8,200);s.popp(E.word('setup','one'),.6);s.popp(E.word('setup','35'),.6,700);s.popp(E.word('setup','and'),.6,600)
        for r,L in((CR1,1),(CR2,2)):s.motor(r-1.05,1.05,.9);s.whoosh(r-.5,.5,.7)
        s.boom(CR1,1.1);s.clang(CR1,1.2,.7);s.ding(S('ok1')+.15,.6);s.splat(S('egg1')+.02,1);s.splat(E.word('egg1','breakfast') or S('egg1')+.6,.9)
        s.boom(CR2,.8);s.crunch(CR2,1.1,1.2);s.clang(E.word('egg2','falls')+.33,.5,.8);s.ding(E.word('egg2','perfect'),1)
        a=S('why1')+.55
        while a<S('why2')-.4:s.clang(a+.45,.3,.7);a+=2
        a=S('why2')+.05
        while a<N('why2')-.4:s.crunch(a+.45,.7,.5);a+=2
        s.popp(E.word('name','crumple'),.8,420);s.ding(S('end')+.9,.5)
        s.music(quiet=((CR1-.1,CR1+.7),(S('egg1')-.05,S('egg1')+.8),(CR2-.1,CR2+.7)));s.mix('ep01_voice.wav','ep01_mix.wav');E.render(draw,'ep01_mix.wav','ep01.mp4')
