import numpy as np
G='/tmp/claude-0/s/918325156967/scratchpad/gen/'
FPS=30; DUR=10.0
# fichier, debut, fin (source), tempo, position dans la video
SEG={'j1':('j1',0,1.93,1.08,.08),'k1':('k1',0,2.08,1.06,1.98),'j2a':('j2',.10,2.27,1.15,4.12),'j2b':('j2',2.90,5.29,1.15,6.17)}
# phonemes approches (source, secondes) : visemes par mot
WORDS={'j1':[('t On',0,.27),('E k s',.30,.57),('v i E',.60,.76),('r e k U p e r e',.80,1.36),('s On',1.40,1.60),('S a a',1.64,1.92)],
'k1':[('E E',0,.31),('m E',.51,.78),('Z e',.92,1.18),('p a',1.20,1.42),('d O',1.44,1.60),('S a',1.62,1.80),('m w a',1.82,2.08)],
'j2a':[('a a',.11,.40),('n On On',.44,.76),('t w a a',1.22,1.70),('n On On',1.90,2.26)],
'j2b':[('l O',2.92,3.12),('v w a z E',3.18,3.62),('d U',3.64,3.74),('t r w a z i E m',3.76,4.74),('s i i i',4.86,5.28)]}
CUTS=[0,1.92,4.05,6.08,8.38,10]
SUBS=[(.08,1.92,'Ton ex vient récupérer\nson chat !'),(1.98,2.38,'Hein ?'),(2.40,4.05,"Mais... j'ai pas\nde chat, moi !"),(4.12,4.95,'Ah non...'),(4.98,6.08,'Toi, non.'),(6.15,7.80,'Le voisin du troisième...'),(7.82,8.38,'SI !')]
def t_out(seg,t): _,a,b,tp,o=SEG[seg]; return o+(t-a)/tp
