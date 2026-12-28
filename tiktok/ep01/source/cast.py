from char import *
from mathutils.bvhtree import BVHTree
HC={'j':.20,'k':.185}; HS={'j':.60,'k':.56}
def torus(name,c,ctr,rx,ry,r,m,tilt=0,seg=22,sides=8,fn=None,bone='neck_01'):
    V=[];F=[]
    for i in range(seg):
        a=2*math.pi*i/seg
        for j in range(sides):
            b=2*math.pi*j/sides; rr,dz=(r,0) if fn is None else fn(a)
            V.append(Vector(((rx+rr*math.cos(b))*math.sin(a),-(ry+rr*math.cos(b))*math.cos(a),rr*math.sin(b)+dz)))
    for i in range(seg):
        for j in range(sides): F.append([i*sides+j,((i+1)%seg)*sides+j,((i+1)%seg)*sides+(j+1)%sides,i*sides+(j+1)%sides])
    R=Matrix.Rotation(tilt,3,'X'); o=mesh(name,[Vector(ctr)+R@v for v in V],F,[m]); attach(c,o,bone); return o
def tube(name,c,pts,r,m,bone='head',closed=False,sides=6):
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=1; sp=cu.splines.new('POLY'); sp.points.add(len(pts)-1); sp.use_cyclic_u=closed
    for p,q in zip(sp.points,pts): p.co=(*q,1)
    o=bpy.data.objects.new(name,cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(m); attach(c,o,bone); return o
def scalp(c,m,hf,slope,off,yf=None):
    ec=(Vector(c.eyes[0].location)+Vector(c.eyes[1].location))/2; c.ec=ec
    body=GROUPS['body']; hw=c.wb[:,WN.index('head')]; V=c.V; yf=ec.y-.02
    ok=lambda i: hw[i]>.6 and V[i][2]>ec.z+hf-slope*(V[i][1]-yf)
    ears=lambda i: abs(V[i][0])>c.earx
    c.earx=np.percentile(np.abs(V[hw>.9][:,0]),99.0)
    keep=[f for f in body if all(ok(i) for i in f)]
    ids=sorted({i for f in keep for i in f}); mp={i:k for k,i in enumerate(ids)}; F=[[mp[i] for i in f] for f in keep]
    P=V[ids]; P=P+vnormals(P,F)*off
    o=mesh(c.name+'_cap',P,F,[m]); attach(c,o)
    c.bvh=BVHTree.FromPolygons([tuple(v) for v in V],[f for f in body if all(hw[i]>.5 for i in f)])
    top=max(V[i][2] for i in ids); ys=[V[i][1] for i in ids]; c.hc=Vector((0,(min(ys)+max(ys))/2,ec.z+.02)); return o,ids
def surf(c,az,el):
    """point du crane vu depuis le centre : az 0 = face, el en degres"""
    a,e=math.radians(az),math.radians(el); d=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))
    h=c.bvh.ray_cast(c.hc+d*1.0,-d); return h[0] or c.hc+d*.12,d
def curler(c,k,az,el,r,L,mh,mp):
    p,d=surf(c,az,el); ax=Vector((0,0,1)).cross(d); ax=ax.normalized() if ax.length>.2 else Vector((1,0,0))
    ctr=p+d*r*.75; up=d; side=ax; fw=side.cross(up)
    R=Matrix((side,fw,up)).transposed(); V=[];F=[];MI=[]
    n=10; prof=[(-.5,.55,1),(-.5,1.0,1),(-.40,1.0,1),(-.40,1.12,0),(-.2,1.22,0),(.2,1.22,0),(.40,1.12,0),(.40,1.0,1),(.5,1.0,1),(.5,.55,1),(.35,.5,1)]
    for x,s,_ in prof:
        for j in range(n):
            b=2*math.pi*j/n; V.append(ctr+R@Vector((x*L,s*r*math.cos(b),s*r*math.sin(b))))
    for i in range(len(prof)-1):
        for j in range(n): F.append([i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j]); MI.append(0 if (2<=i<=6) else 1)
    F.append(list(range(n)));MI.append(1);F.append([(len(prof)-1)*n+j for j in range(n)]);MI.append(1)
    o=mesh(f'{c.name}_curl{k}',V,F,[mh,mp],MI); attach(c,o)
def josiane():
    c=build('J',{'macrodetails/caucasian-female-old':1,'macrodetails/universal-female-old-averagemuscle-maxweight':.8,'macrodetails/universal-female-old-averagemuscle-averageweight':.2,
      'eyes/*eye-scale-incr':2.2,'nose/nose-scale-horiz-incr':.6,'nose/nose-volume-incr':.6,'nose/nose-point-up':.4,'mouth/mouth-scale-horiz-incr':.8,'mouth/mouth-lowerlip-volume-incr':.8,'mouth/mouth-upperlip-volume-incr':.8,
      'cheek/*cheek-bones-incr':.9,'cheek/*cheek-volume-incr':.6,'neck/neck-double-incr':.6,'chin/chin-prominent-incr':.5,'head/head-round':.3},
      head=1.34,cloth=.02,skin=(.72,.47,.36),clothc=(.55,.25,.5),irisc=(.10,.24,.16))
    mh=mat('J_hair',(.28,.035,.06),.6,.3); mp=mat('J_pink',(.85,.25,.45),.5,.4); gold=mat('J_gold',(.8,.5,.1),.25,.8); gold.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.8
    scalp(c,mh,.080,.55,.018)
    r=.034;L=.10;k=0
    for el,row in ((38,(-38,0,38)),(66,(-62,0,62)),(92,(0,))):
        for az in row: curler(c,k,az,el,r,L,mh,mp);k+=1
    for s in(-1,1):
        for az,el in((78,34),(108,52),(112,18),(150,58)): curler(c,k,s*az,el,r*.95,L*.9,mh,mp);k+=1
    for az,el in((180,30),(180,2)): curler(c,k,az,el,r,L,mh,mp);k+=1
    # lunettes papillon
    fr=mat('J_frame',(.05,.35,.38),.25,.6); lens=mat('J_lens',(1,1,1),.02,.6); lens.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.035
    ec=c.ec; y=ec.y-c.er-.030
    for s in(-1,1):
        ex=abs(c.eyes[0].location.x)*1.10; P=[]
        for i in range(18):
            a=2*math.pi*i/18; x=.041*math.cos(a); z=.038*math.sin(a)
            if math.cos(a)>.3 and math.sin(a)>.1: x+=.014*math.cos(a);z+=.016*math.cos(a)
            P.append(Vector((s*(ex+x),y+max(0,x+.02)*.40,ec.z-.004+z)))
        tube(f'J_fr{s}',c,P,.0050,fr,closed=True)
        q=P[2]; tube(f'J_br{s}',c,[q,Vector((s*(c.earx*.93),q.y+.05,q.z)),Vector((s*(c.earx*.90),ec.y+.12,ec.z+.004))],.0038,fr)
        # creoles
        e=Vector((s*(c.earx*1.02),ec.y+.095,ec.z-.083)); tube(f'J_hoop{s}',c,[e+Vector((0,.028*math.cos(t),.028*math.sin(t)-.0)) for t in np.linspace(0,2*math.pi,14)[:-1]],.0042,gold,closed=True)
    xi=abs(c.eyes[0].location.x)*1.10-.041; tube('J_bridge',c,[Vector((-xi,y,ec.z+.006)),Vector((0,y-.004,ec.z+.012)),Vector((xi,y,ec.z+.006))],.0045,fr)
    return c
def kevin():
    c=build('K',{'macrodetails/caucasian-male-young':1,'macrodetails/universal-male-young-minmuscle-minweight':.6,'macrodetails/universal-male-young-averagemuscle-averageweight':.4,
      'eyes/*eye-scale-incr':2.2,'nose/nose-scale-vert-incr':.3,'nose/nose-scale-depth-incr':.3,'chin/chin-prominent-decr':.3,'chin/chin-width-decr':.5,'ears/*ear-scale-incr':.5,'neck/neck-scale-vert-incr':.3,'mouth/mouth-lowerlip-volume-incr':.5,'mouth/mouth-upperlip-volume-incr':.3},
      head=1.28,cloth=.03,skin=(.70,.46,.34),clothc=(.10,.30,.22),irisc=(.16,.08,.03))
    mh=mat('K_hair',(.05,.025,.012),.7,.3)
    scalp(c,mh,.100,.52,.003); rnd=random.Random(4); k=0
    for el in (36,50,64,78,90):
        n=max(1,int(17*math.cos(math.radians(el)))) 
        for i in range(n):
            az=360*i/n+rnd.uniform(-9,9)+el
            a=(az+180)%360-180
            if abs(a)<60 and el<44: el_=47
            else: el_=el
            p,d=surf(c,az,el_+rnd.uniform(-4,4)); r=rnd.uniform(.027,.040)
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=r,location=p+d*r*.55,rotation=[rnd.uniform(0,6) for _ in range(3)])
            o=bpy.context.object; o.name=f'K_c{k}';k+=1; o.scale=(1.15,.85,.9)
            for v in o.data.vertices: v.co*=1+rnd.uniform(-.16,.16)
            bpy.ops.object.shade_smooth(); o.data.materials.append(mh); attach(c,o)
    n=c.hj; 
    # capuche rabattue
    torus('K_hood',c,(0,n.y+.012,n.z-.010),.104,.094,.03,c.mcloth,tilt=.42,sides=10,fn=lambda a:(.030+.040*max(0,-math.cos(a)),.018*max(0,-math.cos(a))),bone='spine_03')
    white=mat('K_cord',(.8,.8,.75),.7)
    for s in(-1,1): tube(f'K_cord{s}',c,[Vector((s*.035,n.y-.115,n.z-.075)),Vector((s*.040,n.y-.150,n.z-.14)),Vector((s*.038,n.y-.158,n.z-.21))],.0042,white,bone='spine_03')
    return c
