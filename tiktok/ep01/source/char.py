"""Construit les personnages : corps MakeHuman (CC0) + 52 expressions + squelette + vetements."""
import bpy, numpy as np, gzip, json, math, os, random
from mathutils import Vector, Matrix
D='/tmp/claude-0/s/918325156967/scratchpad/pk/ax/anny/data/'
M=D+'mpfb2/'
def conv(a): a=np.asarray(a,float); return np.stack([a[...,0],-a[...,2],a[...,1]],-1)*0.1
def load_obj():
    V=[];F=[];G={};g=None
    for l in open(M+'3dobjs/base.obj'):
        p=l.split()
        if not p: continue
        if p[0]=='v': V.append([float(x) for x in p[1:4]])
        elif p[0]=='g': g=p[1]; G.setdefault(g,[])
        elif p[0]=='f': G[g].append([int(x.split('/')[0])-1 for x in p[1:]])
    return np.array(V),G
def tgt(path,n):
    d=np.zeros((n,3)); op=gzip.open if path.endswith('.gz') else open
    for l in op(path,'rt'):
        p=l.split()
        if len(p)==4 and p[0][0]!='#': d[int(p[0])]=[float(x) for x in p[1:]]
    return d
BASE,GROUPS=load_obj(); N=len(BASE)
FACE=[f[:-7] for f in sorted(os.listdir(D+'faceunits01/targets/faceunits'))]
FT={k:tgt(D+f'faceunits01/targets/faceunits/{k}.target',N) for k in FACE}
RIG=json.load(open(M+'rigs/standard/rig.game_engine.json')); RIG=RIG.get('bones',RIG)
WG=json.load(open(M+'rigs/standard/weights.game_engine.json'))['weights']
WN=list(WG); W=np.zeros((N,len(WN)))
for j,b in enumerate(WN):
    for i,w in WG[b]: W[i,j]=w
W/=np.maximum(W.sum(1,keepdims=True),1e-6)
def wsum(names): return sum(W[:,WN.index(n)] for n in names)

def mat(name,color=(.8,.8,.8),rough=.8,spec=.2,emit=None,img=None):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*color,1); b.inputs['Roughness'].default_value=rough
    b.inputs['Specular IOR Level'].default_value=spec
    m.diffuse_color=(*color,1)
    return m
def mesh(name,V,F,mats=(),mi=None,smooth=True):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in V],[],F); me.update()
    for m in mats: me.materials.append(m)
    if mi is not None: me.polygons.foreach_set('material_index',mi)
    me.polygons.foreach_set('use_smooth',[smooth]*len(F))
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); return o
def vnormals(V,F):
    n=np.zeros_like(V)
    for f in F:
        a,b,c=V[f[0]],V[f[1]],V[f[2]]; x=np.cross(b-a,c-a)
        for i in f: n[i]+=x
    return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)

class Char: pass
def build(name,macros,head=1.2,eye=1.25,cloth=.018,skin=(.75,.5,.4),clothc=(.4,.3,.6),collar=0.0,irisc=(.2,.12,.06)):
    c=Char(); c.name=name
    V=BASE.copy()
    for t,w in macros.items():
        d=t.split('/')
        for s in (('l-','r-') if d[-1].startswith('*') else ('',)):
            p=M+'targets/'+'/'.join(d[:-1]+[d[-1].replace('*',s)])+'.target.gz'
            V=V+w*tgt(p,N)
    V=conv(V); FTc={k:conv(v) for k,v in FT.items()}
    def cube(n): return V[sorted({i for f in GROUPS[n] for i in f})].mean(0)
    # tete stylisee : agrandie autour du cou, avec transition par les poids
    hj=cube('joint-neck'); wh=wsum(['head'])
    for g in GROUPS:                       # yeux/dents/langue suivent la tete a 100 %
        if g.startswith('helper-') and any(k in g for k in ('eye','teeth','tongue')) or g in('joint-head','joint-head-2','joint-jaw','joint-l-eye','joint-r-eye'):
            for f in GROUPS[g]:
                for i in f: wh[i]=1
    s=1+(head-1)*wh[:,None]; V=hj+(V-hj)*s
    for k in FTc: FTc[k]=FTc[k]*s
    # squelette
    arm=bpy.data.armatures.new(name+'_rig'); ao=bpy.data.objects.new(name+'_rig',arm); bpy.context.scene.collection.objects.link(ao)
    bpy.context.view_layer.objects.active=ao; bpy.ops.object.mode_set(mode='EDIT')
    def pt(d):
        if d.get('strategy')=='CUBE': return cube(d['cube_name'])
        if d.get('strategy')=='VERTEX': return V[d['vertex_index']]
        if d.get('strategy')=='MEAN': return V[d['vertex_indices']].mean(0)
        return V[d['vertex_indices']].mean(0) if 'vertex_indices' in d else np.array(d['default_position'])
    for b,d in RIG.items():
        e=arm.edit_bones.new(b); e.head=pt(d['head']); e.tail=pt(d['tail']); e.roll=d.get('roll',0)
        if (e.tail-e.head).length<1e-4: e.tail=e.head+Vector((0,0,.05))
    for b,d in RIG.items():
        if d.get('parent'): arm.edit_bones[b].parent=arm.edit_bones[d['parent']]
    bpy.ops.object.mode_set(mode='OBJECT')
    for pb in ao.pose.bones: pb.rotation_mode='QUATERNION'
    c.rig=ao; c.V=V; c.hj=Vector(hj)
    # corps + dents + langue + cils
    c.mskin=mat(name+'_skin',skin,.65,.25); mteeth=mat(name+'_teeth',(.85,.82,.72),.3,.5); mmouth=mat(name+'_mouth',(.10,.02,.02),.6); mlash=mat(name+'_lash',(.02,.015,.015),.7); mt=mat(name+'_tongue',(.5,.12,.12),.5)
    body=GROUPS['body']; bodyset=sorted({i for f in body for i in f})
    nb=vnormals(V,body); 
    # composantes : garder la peau ; interieur bouche detecte plus tard par position
    F=[];MI=[]
    for f in body: F.append(f);MI.append(0)
    for g,m in (('helper-upper-teeth',1),('helper-lower-teeth',1),('helper-tongue',4),('helper-l-eyelashes-1',3),('helper-l-eyelashes-2',3),('helper-r-eyelashes-1',3),('helper-r-eyelashes-2',3)):
        for f in GROUPS[g]: F.append(f);MI.append(m)
    # interieur de la bouche : faces de la tete dont la normale rentre et proches des dents
    tv=V[sorted({i for g in('helper-upper-teeth','helper-lower-teeth') for f in GROUPS[g] for i in f})]; c.teeth=(tv.min(0),tv.max(0))
    used=sorted({i for f in F for i in f}); mp={i:k for k,i in enumerate(used)}
    o=mesh(name+'_body',V[used],[[mp[i] for i in f] for f in F],[c.mskin,mteeth,mmouth,mlash,mt],MI)
    c.body=o; c.used=used; c.MI=MI; c.F=F
    o.shape_key_add(name='Basis')
    for k in FACE:
        kb=o.shape_key_add(name=k); co=(V+FTc[k])[used]; kb.data.foreach_set('co',co.ravel()); kb.slider_min=-1; kb.slider_max=2; kb.value=0
    def skin_to(o,ids,weights=None):
        ww=W[ids] if weights is None else weights
        for j,b in enumerate(WN):
            nz=np.nonzero(ww[:,j]>1e-3)[0]
            if len(nz):
                vg=o.vertex_groups.new(name=b)
                for i in nz: vg.add([int(i)],float(ww[i,j]),'REPLACE')
        md=o.modifiers.new('arm','ARMATURE'); md.object=ao; o.parent=ao
    wb=W.copy(); hi=WN.index('head')
    for g in GROUPS:
        if g.startswith('helper-') and any(k in g for k in ('eye','teeth','tongue')):
            for f in GROUPS[g]:
                for i in f: wb[i]=0; wb[i,hi]=1
    skin_to(o,used,wb[used]); c.skin_to=skin_to; c.wb=wb
    # yeux
    c.eyes=[]
    for s in 'lr':
        ids=sorted({i for f in GROUPS[f'helper-{s}-eye'] for i in f}); p=V[ids]; ctr=(p.max(0)+p.min(0))/2; r=(p.max(0)-p.min(0))[2]/2
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=14,radius=r,location=ctr,rotation=(math.pi/2,0,0))
        e=bpy.context.object; e.name=f'{name}_eye_{s}'; bpy.ops.object.transform_apply(location=False,rotation=True)
        bpy.ops.object.shade_smooth(); e.data.materials.append(eyemat(name,irisc,r)); c.eyes.append(e); c.er=r
        attach(c,e)
    # vetement : copie gonflee du torse et des bras
    tops=['spine_01','spine_02','spine_03','clavicle_l','clavicle_r','upperarm_l','upperarm_r','lowerarm_l','lowerarm_r','pelvis','thigh_l','thigh_r']
    wt=wsum(tops); neckz=cube('joint-neck')[2]
    keep=[f for f in body if all(wt[i]>.5 for i in f) and np.mean([V[i][2] for i in f])<neckz+collar]
    ids=sorted({i for f in keep for i in f}); mp2={i:k for k,i in enumerate(ids)}; cf=[[mp2[i] for i in f] for f in keep]
    P=V[ids].copy(); nn=vnormals(P,cf)
    nbr=[set() for _ in ids]
    for f in cf:
        for a,b in zip(f,f[1:]+f[:1]): nbr[a].add(b);nbr[b].add(a)
    P+=nn*cloth
    for _ in range(6): P=.5*P+.5*np.array([P[list(s)].mean(0) for s in nbr])
    P+=vnormals(P,cf)*cloth*.45
    for q in 'lr':   # poignets resserres
        A=V[ids]; h0=cube(f'joint-{q}-elbow'); h1=cube(f'joint-{q}-hand'); d=(h1-h0); u=((A-h0)@d)/(d@d); on=W[ids][:,WN.index('lowerarm_'+q)]>.5
        k=np.clip((u-.62)/.25,0,1)*on; P=P*(1-k[:,None])+(A+nn*.008)*k[:,None]
    c.mcloth=mat(name+'_cloth',clothc,.9,.1)
    co=mesh(name+'_cloth',P,cf,[c.mcloth]); skin_to(co,ids); c.cloth=co; c.clothids=ids
    sd=co.modifiers.new('s','SOLIDIFY'); sd.thickness=.006; sd.offset=-1
    # cacher la peau sous le vetement (evite les percees)
    hid=set(ids)
    bnd={a for f in body if not all(i in hid for i in f) for a in f}
    core=hid-bnd-{n for i in bnd for n in ([ids[k] for k in nbr[mp2[i]]] if i in mp2 else [])}
    def uu(i):
        q='l' if V[i][0]>0 else 'r'; h0=cube(f'joint-{q}-elbow'); d=cube(f'joint-{q}-hand')-h0; return (V[i]-h0)@d/(d@d)
    la=wsum(['lowerarm_l','lowerarm_r']); core={i for i in core if V[i][2]<neckz-.11 and (la[i]<.35 or uu(i)<.5)}
    vg=o.vertex_groups.new(name='hide'); vg.add([mp[i] for i in core],1,'REPLACE')
    mk=o.modifiers.new('mask','MASK'); mk.vertex_group='hide'; mk.invert_vertex_group=True
    c.cube=cube
    return c
def attach(c,o,bone='head'):
    """parente a l'os sans deplacer l'objet (pose de repos)"""
    bpy.context.view_layer.update(); mw=o.matrix_world.copy()
    o.parent=c.rig; o.parent_type='BONE'; o.parent_bone=bone
    b=c.rig.data.bones[bone]; pm=c.rig.matrix_world@b.matrix_local@Matrix.Translation((0,b.length,0))
    o.matrix_parent_inverse=pm.inverted(); o.matrix_basis=mw
def eyemat(name,irisc,r):
    n=name+'_eye'
    if n in bpy.data.materials: return bpy.data.materials[n]
    m=mat(n,(1,1,1),.12,.6); nt=m.node_tree; b=nt.nodes['Principled BSDF']
    tc=nt.nodes.new('ShaderNodeTexCoord'); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'],sx.inputs[0])
    # distance a l'axe avant (-y)
    mx=nt.nodes.new('ShaderNodeMath');mx.operation='POWER';mx.inputs[1].default_value=2;nt.links.new(sx.outputs[0],mx.inputs[0])
    mz=nt.nodes.new('ShaderNodeMath');mz.operation='POWER';mz.inputs[1].default_value=2;nt.links.new(sx.outputs[2],mz.inputs[0])
    ad=nt.nodes.new('ShaderNodeMath');nt.links.new(mx.outputs[0],ad.inputs[0]);nt.links.new(mz.outputs[0],ad.inputs[1])
    sq=nt.nodes.new('ShaderNodeMath');sq.operation='SQRT';nt.links.new(ad.outputs[0],sq.inputs[0])
    dv=nt.nodes.new('ShaderNodeMath');dv.operation='DIVIDE';dv.inputs[1].default_value=r;nt.links.new(sq.outputs[0],dv.inputs[0])
    cr=nt.nodes.new('ShaderNodeValToRGB');nt.links.new(dv.outputs[0],cr.inputs[0]);e=cr.color_ramp
    e.elements[0].position=0;e.elements[0].color=(.004,.004,.004,1);e.elements[1].position=1;e.elements[1].color=(.8,.76,.7,1)
    for p,col in ((.20,(.004,.004,.004)),(.23,irisc),(.40,tuple(x*1.5 for x in irisc)),(.47,(.02,.015,.01)),(.52,(.86,.83,.78))):
        q=e.elements.new(p);q.color=(*col,1)
    nt.links.new(cr.outputs[0],b.inputs['Base Color']); return m
