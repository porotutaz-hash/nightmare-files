"""Cover (1080x1920) and proposed channel banner (2560x1440)"""
import engine,ep08
from engine import *
from ep08 import *
def mk(w,hh,fn,f):
    su=C.ImageSurface(C.FORMAT_RGB24,w,hh);c=C.Context(su);f(c);Image.fromarray(np.frombuffer(su.get_data(),np.uint8).reshape(hh,w,4)[:,:,[2,1,0]].copy()).save(fn,quality=93)
def cover(c):
    field(c,1);pole(c,430,1400,640,130,3,250,1)
    rope(c,[(490,1110),(575,1290)],32);rope(c,[(370,1185),(265,1220)],20)
    egg2(c,175,1400,1.45,'ok',1,(.9,-.2),(275,1218));truck(c,800,1400,.68,.4,1,('mad',('o',.9),(-.8,.1)));dust(c,665,1396,1.2,.6,5)
    text(c,'1 EGG',540,400,300,YEL,40);text(c,'VS A TRUCK',540,630,190,(1,1,1),32)
def ban(c):
    rays(c,1280,720,n=28);c.save();c.move_to(1330,-10);c.line_to(1230,1450);c.line_to(-10,1450);c.line_to(-10,-10);c.close_path();c.clip();rays(c,1280,720,('37c9ba','1fb5a8'),n=28);c.restore();line(c,[(1330,-10),(1230,1450)],(1,1,1),18)
    c.translate(1280,722);c.scale(.88,.88);c.translate(-1280,-718)   # keep every head inside the phone crop
    text(c,'BOLT',1010,680,180,(1,1,1),30);text(c,'VS',1280,680,105,YEL,26);text(c,'BRICK',1570,680,180,(1,1,1),30)
    text(c,'SAME CHALLENGE.',1000,840,66,(1,1,1),20);text(c,'ONE WINNER.',1535,840,78,YEL,20)
    bolt(c,625,922,.9,'up','smile',((-120,-60),(130,-120)),(.7,0));brick(c,1935,922,.9,'mad','smirk',((-150,-60),(150,-60)),(-.7,0))
mk(1080,1920,'cover.jpg',cover);mk(2560,1440,'banner3.jpg',ban)
