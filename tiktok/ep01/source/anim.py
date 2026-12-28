from scene import *
from timeline import *
import numpy as np
from mathutils import Quaternion
V3=lambda *a: Vector(a)
ss=lambda x: x*x*(3-2*x)
def key(K,t):
    """interpolation douce entre cles (t, valeur)"""
    if t<=K[0][0]: return np.array(K[0][1],float)
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<=b: u=ss((t-a)/(b-a)) if b>a else 1; return np.array(x,float)*(1-u)+np.array(y,float)*u
    return np.array(K[-1][1],float)
VIS={'a':dict(jawOpen=.72,mouthLowerDownLeft=.3,mouthLowerDownRight=.3),'E':dict(jawOpen=.46,mouthStretchLeft=.35,mouthStretchRight=.35,mouthUpperUpLeft=.25,mouthUpperUpRight=.25),'e':dict(jawOpen=.32,mouthStretchLeft=.4,mouthStretchRight=.4),
'i':dict(jawOpen=.36,mouthUpperUpLeft=.45,mouthUpperUpRight=.45,mouthSmileLeft=.5,mouthSmileRight=.5,mouthStretchLeft=.3,mouthStretchRight=.3,mouthLowerDownLeft=.3,mouthLowerDownRight=.3),'O':dict(jawOpen=.5,mouthFunnel=.75),'On':dict(jawOpen=.38,mouthFunnel=.65,mouthPucker=.35),'U':dict(jawOpen=.16,mouthPucker=.95),'w':dict(jawOpen=.15,mouthPucker=.9),
'm':dict(mouthPressLeft=.5,mouthPressRight=.5),'p':dict(mouthPressLeft=.5,mouthPressRight=.5),'v':dict(jawOpen=.08,mouthRollLower=.6,mouthUpperUpLeft=.2,mouthUpperUpRight=.2),'S':dict(jawOpen=.14,mouthFunnel=.6),'Z':dict(jawOpen=.14,mouthFunnel=.6)}
CONS=dict(jawOpen=.2,mouthStretchLeft=.15,mouthStretchRight=.15)
env=np.load(W_+'env.npz')
def lips(segs,ev):
    keys=sorted({k for v in VIS.values() for k in v}); S=4; A=np.zeros((300*S,len(keys)))
    for s in segs:
        for ph,a,b in WORDS[s]:
            p=ph.split(); n=len(p); w=[1.0 if q in('a','E','e','i','O','On','U') else .55 for q in p]; c=np.cumsum([0]+w)/sum(w)
            for q,x,y in zip(p,c,c[1:]):
                i0,i1=[int(round(t_out(s,a+(b-a)*z)*FPS*S)) for z in(x,y)]
                for k,v in VIS.get(q,CONS).items(): A[i0:i1,keys.index(k)]=v
    from scipy.ndimage import gaussian_filter1d
    A=gaussian_filter1d(A,1.05*S,axis=0)[::S]*1.12
    g=np.clip(.35+.85*env[ev],0,1.15)[:,None]; A[:,keys.index('jawOpen')]*=g[:,0]
    return {k:A[:,i] for i,k in enumerate(keys)}
class Rig:
    def __init__(s,c):
        s.c=c; s.b={b.name:b for b in c.rig.data.bones}; s.rest={n:b.matrix_local.to_3x3() for n,b in s.b.items()}; s.h={n:b.head_local.copy() for n,b in s.b.items()}; s.t={n:b.tail_local.copy() for n,b in s.b.items()}
        s.hand={}
        for q in 'lr':
            H=s.h['hand_'+q]; f=(s.h['middle_01_'+q]-H).normalized(); n=(s.h['index_01_'+q]-H).cross(s.h['pinky_01_'+q]-H).normalized()
            inw=V3(-1 if q=='l' else 1,0,-1); n=n if n.dot(inw)>0 else -n; n=(n-f*n.dot(f)).normalized(); s.hand[q]=(f,n)
    def frame(s,f,n): f=f.normalized(); n=(n-f*n.dot(f)).normalized(); return Matrix((f,n,f.cross(n))).transposed()
    def pose(s,p,fr):
        D={};H={}
        R=lambda ax,a: Matrix.Rotation(a,3,ax)
        rot=lambda v: R('Z',v[2])@R('X',v[0])@R('Y',v[1])      # tangage, roulis, lacet
        def add(n,par,L):
            D[n]=(D[par] if par else Matrix.Identity(3))@L; H[n]=(H[par]+D[par]@(s.h[n]-s.h[par])) if par else s.h[n].copy()
        add('Root',None,Matrix.Identity(3)); add('pelvis','Root',Matrix.Identity(3))
        q=np.array(p['torso']); 
        for a,b,w in(('spine_01','pelvis',.4),('spine_02','spine_01',.35),('spine_03','spine_02',.25)): add(a,b,rot(q*w))
        hd=np.array(p['head']); add('neck_01','spine_03',rot(hd*.35)); add('head','neck_01',rot(hd*.65))
        for i in 'lr':
            sg=1 if i=='l' else -1; add('clavicle_'+i,'spine_03',R('Y',-sg*p['shrug']))
            S=H['clavicle_'+i]+D['clavicle_'+i]@(s.h['upperarm_'+i]-s.h['clavicle_'+i]); h=p['hand_'+i]; T=s.c.hj+Vector(h[:3])
            T=T+(H['spine_03']-s.h['spine_03'])*.7
            u0=s.h['lowerarm_'+i]-s.h['upperarm_'+i]; l0=s.h['hand_'+i]-s.h['lowerarm_'+i]; a,b=u0.length,l0.length
            d=T-S; L=min(d.length,(a+b)*.985); d=d.normalized(); x=(a*a-b*b+L*L)/(2*L); y=math.sqrt(max(a*a-x*x,0))
            pole=V3(sg*.4,.45,-.8); pole=(pole-d*pole.dot(d)).normalized(); E=S+d*x+pole*y; T2=S+d*L
            D['upperarm_'+i]=u0.rotation_difference(E-S).to_matrix(); H['upperarm_'+i]=S
            Hr=s.frame(Vector(h[3:6]),Vector(h[6:9]))@s.frame(*s.hand[i]).transposed()
            Dl=l0.rotation_difference(T2-E).to_matrix(); tw=(Dl.transposed()@Hr).to_quaternion(); ax=l0.normalized(); ang=2*math.atan2(Vector((tw.x,tw.y,tw.z)).dot(ax),tw.w); ang=(ang+math.pi)%(2*math.pi)-math.pi
            D['lowerarm_'+i]=Dl@Matrix.Rotation(ang*.5,3,ax); H['lowerarm_'+i]=E
            D['hand_'+i]=Hr; H['hand_'+i]=T2
            f,n=s.hand[i]; ax=f.cross(n); g=h[9]   # g : 0 ouvert .. 1 index pointe
            for fi in('thumb','index','middle','ring','pinky'):
                base=h[10]*(.8 if fi=='thumb' else 1); c=[base*.7,base,base*.8]
                if fi!='index': k=(.55,.5,.4) if fi=='thumb' else (1.35,1.5,1.0); c=[c[j]*(1-g)+k[j]*g for j in range(3)]
                else: c=[v*(1-g)+.03*g for v in c]
                par='hand_'+i
                for j in range(3):
                    nm=f'{fi}_0{j+1}_{i}'; axx=ax if fi!='thumb' else (ax*.4+n.cross(ax)*0+f*(-.0)+ax*.3); add(nm,par,Matrix.Rotation(c[j],3,axx.normalized())); par=nm
        for n in s.b:
            pb=s.c.rig.pose.bones[n]; par=s.b[n].parent
            if n not in D: continue
            Dp=D[par.name] if par and par.name in D else Matrix.Identity(3)
            m=s.rest[n].transposed()@Dp.transposed()@D[n]@s.rest[n]; qn=m.to_quaternion(); pq=getattr(pb,'_q',None)
            pb.rotation_quaternion=qn; pb.keyframe_insert('rotation_quaternion',frame=fr)
def face(c,w,fr):
    kb=c.body.data.shape_keys.key_blocks
    for k in FACE: kb[k].value=float(w.get(k,0)); kb[k].keyframe_insert('value',frame=fr)
def both(k,v): return {k+'Left':v,k+'Right':v}
# mains : position/cou (x,y,z), direction doigts, paume, index pointe, flexion
REST={'l':(.27,-.10,-.43, .05,-.35,-1, -1,0,0, 0,.45),'r':(-.27,-.10,-.43, -.05,-.35,-1, 1,0,0, 0,.45)}
UPIDX=(-.175,-.25,-.02, .05,-.15,1, .25,-1,0, 1,.2); AIM=(-.165,-.33,.005, .10,-.42,1, .2,-1,-.3, 1,.2)
WAGL=(-.27,-.28,.03, .38,-.15,1, .2,-1,0, 1,.2); WAGR=(-.22,-.28,.03, -.38,-.15,1, .2,-1,0, 1,.2)
WHISP=(-.135,-.255,.035, .10,-.22,1, 1,.45,0, 0,.06)
HIP=(.30,-.02,-.34, -.75,-.45,-.4, -.3,.6,-.5, 0,.6)
UPR=(-.21,-.25,-.12, -.35,-.85,.10, .15,.1,1, 0,.22); UPL=(.21,-.25,-.12, .35,-.85,.10, -.15,.1,1, 0,.22)
d2r=lambda *a: tuple(math.radians(x) for x in a)
# rotations : (tangage + = en avant, roulis, lacet)   [tete penchee vers -y : rotation X positive]
JT=dict(
 torso=[(0,d2r(1,0,-4)),(.30,d2r(12,0,2)),(1.2,d2r(10,-2,3)),(1.7,d2r(14,0,3)),(1.92,d2r(13,0,2)),(1.93,d2r(2,0,0)),(4.05,d2r(2,2,0)),(4.5,d2r(4,2,0)),(5.1,d2r(-2,0,-2)),(6.07,d2r(0,0,0)),(6.09,d2r(5,0,0)),(6.6,d2r(15,3,4)),(7.7,d2r(17,4,5)),(7.95,d2r(8,0,0)),(8.38,d2r(6,0,0)),(10,d2r(6,0,0))],
 head=[(0,d2r(6,-3,5)),(.30,d2r(-6,5,-4)),(.62,d2r(1,3,-2)),(.95,d2r(-5,-4,2)),(1.35,d2r(-1,-2,1)),(1.62,d2r(-9,4,-2)),(1.92,d2r(-6,4,-2)),(1.93,d2r(0,0,0)),(4.05,d2r(-4,5,0)),(4.25,d2r(-6,4,-10)),(4.5,d2r(-4,4,11)),(4.75,d2r(-4,3,-8)),(5.0,d2r(4,0,0)),(5.2,d2r(5,-2,-10)),(5.42,d2r(3,-2,10)),(5.66,d2r(3,-2,-7)),(5.9,d2r(2,0,2)),(6.08,d2r(0,0,0)),(6.09,d2r(0,2,0)),(6.55,d2r(-9,8,-8)),(7.0,d2r(-13,10,-13)),(7.55,d2r(-11,8,-10)),(7.80,d2r(-2,3,0)),(7.98,d2r(-13,-5,3)),(8.38,d2r(-9,-5,3)),(10,d2r(-6,0,0))],
 hand_r=[(0,UPIDX),(.95,UPIDX),(1.25,(-.19,-.20,.02, .05,.05,1, .25,-1,0, 1,.2)),(1.52,AIM),(1.92,AIM),(1.93,WAGR),(4.05,WAGR),(4.30,WAGL),(4.55,WAGR),(4.80,WAGL),(5.05,WAGR),(5.30,WAGL),(5.55,WAGR),(5.8,WAGL),(6.07,WAGR),(6.09,WHISP),(7.65,WHISP),(7.95,UPIDX),(10,UPIDX)],
 hand_l=[(0,HIP),(10,HIP)], shrug=[(0,(0,)),(6.1,(0,)),(6.6,(.12,)),(7.7,(.14,)),(7.95,(.02,)),(10,(0,))],
 eyes=[(0,(0,0)),(6.2,(0,0)),(6.45,(-.42,.16)),(7.62,(-.42,.18)),(7.74,(0,.05)),(10,(0,0))],
 brow=[(0,(.2,0)),(.2,(1,0)),(1.9,(.8,0)),(4.05,(.3,0)),(4.4,(.8,0)),(5.0,(.1,.3)),(5.9,(.2,.3)),(6.1,(.2,.1)),(6.6,(.85,0)),(7.6,(.7,0)),(7.95,(1.2,0)),(10,(1,0))],
 smile=[(0,(.35,)),(1.45,(.25,)),(1.9,(.7,)),(4.05,(.15,)),(6.0,(.3,)),(6.2,(.25,)),(7.7,(.35,)),(8.1,(.95,)),(10,(1.,))],
 lid=[(0,(0,)),(.15,(.6,)),(1.9,(.5,)),(4.1,(-.2,)),(4.9,(0,)),(5.05,(-.45,)),(5.9,(-.3,)),(6.1,(0,)),(7.7,(.1,)),(7.92,(.7,)),(10,(.6,))],
 blink=[1.08,4.0,6.42,7.70])
KT=dict(
 torso=[(0,d2r(0,0,0)),(1.90,d2r(0,0,0)),(2.12,d2r(-8,0,-3)),(2.5,d2r(-5,0,0)),(3.0,d2r(4,0,2)),(3.7,d2r(3,2,0)),(4.05,d2r(2,2,0)),(5.0,d2r(-1,0,0)),(8.38,d2r(-1,0,0)),(10,d2r(3,0,0))],
 head=[(0,d2r(2,0,0)),(.35,d2r(-3,-4,0)),(1.9,d2r(0,-4,0)),(2.10,d2r(-10,6,5)),(2.45,d2r(-3,8,2)),(2.75,d2r(2,2,-7)),(3.0,d2r(0,0,7)),(3.25,d2r(3,-2,-6)),(3.5,d2r(-4,-6,0)),(4.05,d2r(-3,-8,0)),(4.8,d2r(0,-10,2)),(6.0,d2r(3,-4,0)),(8.38,d2r(3,0,0)),(8.75,d2r(0,0,0)),(9.0,d2r(-1,7,-4)),(9.5,d2r(2,3,-6)),(10,d2r(4,2,-7))],
 hand_r=[(0,REST['r']),(2.45,REST['r']),(2.85,UPR),(4.05,UPR),(4.7,REST['r']),(10,REST['r'])],hand_l=[(0,REST['l']),(2.45,REST['l']),(2.88,UPL),(4.05,UPL),(4.75,REST['l']),(10,REST['l'])],
 shrug=[(0,(0,)),(2.5,(0,)),(2.9,(.22,)),(3.8,(.18,)),(4.6,(0,)),(10,(0,))],
 eyes=[(0,(0,-.05)),(8.95,(0,-.04)),(9.08,(.34,.02)),(9.42,(.34,.02)),(9.52,(.02,.0)),(10,(.02,0))],
 brow=[(0,(.2,0)),(1.9,(.3,0)),(2.1,(1.1,0)),(2.6,(.5,.4)),(3.1,(1.0,0)),(4.05,(.9,0)),(6,(.3,.4)),(8.38,(.3,.5)),(8.8,(1.1,0)),(10,(1.3,0))],
 smile=[(0,(0,)),(2,(-.1,)),(4,(-.3,)),(8.4,(-.35,)),(10,(-.55,))], lid=[(0,(0,)),(1.9,(0,)),(2.08,(.8,)),(2.6,(.2,)),(4,(.3,)),(8.4,(0,)),(8.8,(.9,)),(10,(1.,))],
 blink=[.8,2.62,4.9,8.62,9.02])
def animate(c,T,segs,ev,frames,extra=None):
    rg=Rig(c); L=lips(segs,ev); rn=np.random.default_rng(5); ph=rn.uniform(0,6,9)
    for f in frames:
        t=f/FPS; e=min(env[ev][min(f,299)],1)
        nz=lambda i,a,w: a*(math.sin(t*w+ph[i])+.5*math.sin(t*w*2.3+ph[i+1]))
        p={k:key(T[k],t) for k in('torso','head','hand_l','hand_r')}; p['shrug']=float(key(T['shrug'],t)[0])+.012*math.sin(t*2.2)
        p['head']=p['head']+np.array([nz(0,.010,2.6)-.045*e,nz(2,.010,1.9),nz(4,.013,2.2)]); p['torso']=p['torso']+np.array([nz(1,.006,1.7),nz(3,.008,1.3),nz(5,.006,1.1)])
        for h in('hand_l','hand_r'): p[h][:3]+=np.array([nz(6,.003,2.4),0,nz(7,.004,3.1)+.014*e*(p[h][2]>-.3)])
        rg.pose(p,f)
        br,bd=key(T['brow'],t); sm=float(key(T['smile'],t)[0]); lid=float(key(T['lid'],t)[0]); w={k:float(v[min(f,299)]) for k,v in L.items()}
        def ad(k,v): w[k]=w.get(k,0)+v
        ad('browInnerUp',br*.8); 
        for s_ in('Left','Right'):
            ad('browOuterUp'+s_,br*.8); ad('browDown'+s_,bd); ad('mouthSmile'+s_,max(sm,0)*.75); ad('mouthFrown'+s_,max(-sm,0)); ad('cheekSquint'+s_,max(sm,0)*.4); ad('eyeWide'+s_,max(lid,0)*.9); ad('eyeSquint'+s_,max(-lid,0))
            bl=max([math.exp(-((t-b)/.055)**2) for b in T['blink']]+[0]); ad('eyeBlink'+s_,bl); w['eyeWide'+s_]*=1-bl
        if extra: extra(t,w)
        face(c,w,f)
        yaw,pit=key(T['eyes'],t); yaw+=.02*math.sin(t*5.1+ph[8])
        for ey in c.eyes: ey.rotation_euler=(-pit,0,yaw); ey.keyframe_insert('rotation_euler',frame=f)
def kextra(t,w):
    if t>8.3: w['jawOpen']=w.get('jawOpen',0)+float(key([(8.3,(.0,)),(8.62,(.12,)),(9.15,(.62,)),(10,(.75,))],t)[0])
# cameras : (t, position, cible, focale), z relatif au cou du sujet
def cams(hJ,hK): return [
 (0,[(0,(.24,-1.08,hJ+.16)),(.35,(.21,-.99,hJ+.14)),(1.92,(.17,-.92,hJ+.13))],[(0,(-.06,.0,hJ+.05)),(1.92,(-.06,-.04,hJ+.07))],[(0,(27,)),(1.92,(29,))]),
 (1,[(1.92,(-.24,.32,hK+.03)),(4.05,(-.18,.22,hK+.04))],[(1.92,(0,-.95,hK+.03)),(4.05,(0,-.95,hK+.04))],[(1.92,(26,)),(4.05,(27,))]),
 (2,[(4.05,(.92,-1.72,hJ+.20)),(6.08,(.80,-1.62,hJ+.19))],[(4.05,(.11,-.35,hJ+.12)),(6.08,(.09,-.30,hJ+.12))],[(4.05,(33,)),(6.08,(35,))]),
 (3,[(6.08,(.20,-.90,hJ+.08)),(7.7,(.13,-.80,hJ+.09)),(7.95,(.10,-.72,hJ+.09)),(8.38,(.10,-.70,hJ+.09))],[(6.08,(-.04,0,hJ+.10)),(6.8,(-.015,0,hJ+.10)),(7.65,(-.01,0,hJ+.10)),(7.95,(-.068,0,hJ+.115)),(8.38,(-.072,0,hJ+.115))],[(6.08,(31,)),(8.38,(33,))]),
 (4,[(8.38,(-.16,.02,hK+.12)),(10,(-.07,-.18,hK+.14))],[(8.38,(0,-.95,hK+.08)),(10,(0,-.95,hK+.07))],[(8.38,(30,)),(10,(32,))])]
def setup(frames):
    sc,J,K,cam=make(); hJ=J.zf+J.hj.z; hK=K.zf+K.hj.z
    kl=light('cle',(-.9,-1.2,hJ+.75),(0,.1,hJ+.1),13,.5,(1,.90,.76)); k2=light('cle2',(.9,.2,hK+.7),(0,-.9,hK+.1),13,.5,(1,.92,.80)); rim=light('rimJ',(.9,.95,hJ+.6),(0,.1,hJ+.1),9,.3,(.65,.78,1)); rk=light('rimK',(-.9,-1.9,hK+.6),(0,-.9,hK+.1),10,.3,(.65,.78,1))
    animate(J,JT,['j1','j2a','j2b'],'J',frames); animate(K,KT,['k1'],'K',frames,kextra)
    for f in frames:
        t=f/FPS; i=max(j for j in range(5) if t>=CUTS[j]-1e-6); _,P,T,L=cams(hJ,hK)[i]
        h=.0022; cam.location=Vector(key(P,t))+V3(h*math.sin(t*3.1),h*math.sin(t*2.3+1),h*math.sin(t*3.7+2)); look(cam,Vector(key(T,t))); cam.data.lens=float(key(L,t)[0])
        cam.rotation_mode='XYZ'; cam.keyframe_insert('location',frame=f); cam.keyframe_insert('rotation_euler',frame=f); cam.data.keyframe_insert('lens',frame=f)
    SHOW={0:'J',1:'K',2:'JK',3:'J',4:'K'}   # l'acteur hors champ est masque : la camera est a sa place
    for o in bpy.data.objects:
        if o.name[:2] in('J_','K_') and o.type in('MESH','CURVE'):
            for f in frames:
                i=max(j for j in range(5) if f/FPS>=CUTS[j]-1e-6); o.hide_render=o.name[0] not in SHOW[i]; o.keyframe_insert('hide_render',frame=f)
    return sc
