from engine import *
def mk(w,hh,fn,f):
    su=C.ImageSurface(C.FORMAT_RGB24,w,hh);c=C.Context(su);f(c);Image.fromarray(np.frombuffer(su.get_data(),np.uint8).reshape(hh,w,4)[:,:,[2,1,0]].copy()).save(fn)
def av(c):
    rays(c,400,400);c.save();c.move_to(430,-10);c.line_to(370,810);c.line_to(-10,810);c.line_to(-10,-10);c.close_path();c.clip();rays(c,400,400,('37c9ba','1fb5a8'),n=16);c.restore();line(c,[(430,-10),(370,810)],(1,1,1),16)
    bolt(c,262,900,1.5,'up','smile',((-130,30),(120,30)),(.7,0));brick(c,555,950,1.18,'mad','smirk',((-160,30),(160,30)),(-.7,0))
def ban(c):
    rays(c,1280,720,n=28);c.save();c.move_to(1330,-10);c.line_to(1230,1450);c.line_to(-10,1450);c.line_to(-10,-10);c.close_path();c.clip();rays(c,1280,720,('37c9ba','1fb5a8'),n=28);c.restore();line(c,[(1330,-10),(1230,1450)],(1,1,1),18)
    text(c,'BOLT',1045,700,180,(1,1,1),30);text(c,'VS',1280,700,105,YEL,26);text(c,'BRICK',1545,700,180,(1,1,1),30);text(c,'OR',1018,868,84,(1,1,1),20);text(c,'YOU DECIDE!',1450,868,100,(1,1,1),22)
    for x,L_,q,r in((915,'A','e2492f',-.08),(1122,'B','2f6fe0',.08)):
        with at(c,x,832,.66,None,r):rr(c,-95,-95,190,190,36);fs(c,h(q),16);text(c,L_,0,76,176,(1,1,1),0)
    bolt(c,640,900,.95,'up','smile',((-120,-60),(130,-120)),(.7,0),leg=0);brick(c,1925,900,.95,'mad','smirk',((-150,-60),(150,-60)),(-.7,0))
mk(2560,1440,'banner2.png',ban)
