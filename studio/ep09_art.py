from ep09 import *
from ep08_art import mk
def cover(c):
    plan(c,1,.02);eggpush(c,1,s=1.35,d=470);brickpush(c,1.1,370,s=1.25)
    text(c,'EGG 1',540,360,300,YEL,40);text(c,'BRICK 0',540,560,200,(1,1,1),32)
mk(1080,1920,'cover09.jpg',cover)
