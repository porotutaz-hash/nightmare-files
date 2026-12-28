from char import *
from views import VIEWS
import bpy
W_='/tmp/claude-0/s/918325156967/scratchpad/work/'; G_='/tmp/claude-0/s/918325156967/scratchpad/gen/'
def img(p,scale=None):
    im=bpy.data.images.load(p,check_existing=True)
    return im
def texmat(name,head,body,tile,rough,cloth,hair=False):
    m=mat(name,rough=rough,spec=.15 if cloth else .3); nt=m.node_tree; b=nt.nodes['Principled BSDF']; L=nt.links.new
    def T(im,uv):
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=im; t.interpolation='Linear'; t.extension='REPEAT' if uv=='tile' else 'EXTEND'; u=nt.nodes.new('ShaderNodeUVMap'); u.uv_map=uv; L(u.outputs[0],t.inputs[0]); return t.outputs[0]
    def mix(a,c,attr):
        x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; f=nt.nodes.new('ShaderNodeAttribute'); f.attribute_name=attr; L(f.outputs['Fac'],x.inputs[0]); L(a,x.inputs[6]); L(c,x.inputs[7]); return x.outputs[2]
    if cloth and not hair: c=mix(mix(T(head,'front'),T(body,'body'),'far'),T(tile,'tile'),'side')
    else: c=mix(mix(T(head,'front'),T(head,'sideuv'),'side'),T(body,'body'),'far')
    L(c,b.inputs['Base Color']); return m
def project(o,which,hj,m,slots,cloth=False,tileall=False,haironly=False):
    v=VIEWS[which]; me=o.data; mw=o.matrix_world; nv=len(me.vertices)
    P=np.array([mw@x.co for x in me.vertices]); Nn=np.array([(mw.to_3x3()@x.normal).normalized() for x in me.vertices])
    def uv(t,h):
        a,dz,cy,wd,rx,ry=v[t]; return h/wd+.5,(P[:,2]-hj.z-dz)/(wd*ry/rx)+.5
    fu,fv=uv('front',P[:,0]); su,sv=uv('side',P[:,1]-v['side'][2]); bu,bv=uv('body',P[:,0])
    U={'front':(fu/2,fv),'sideuv':(.5+su/2,sv),'body':(bu,bv),'tile':(P[:,1]/.142*.9,P[:,2]/.142*.9)}
    ny=-Nn[:,1]; ax=np.abs(Nn[:,0]); sm=lambda x,a,b: np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
    side=1-sm(ny/np.sqrt(ny**2+ax**2+1e-6),.34,.66)
    if cloth: side=1-sm(np.abs(ny)/np.sqrt(ny**2+ax**2+.3*Nn[:,2]**2+1e-6),.15,.42)
    if haironly: side=np.where(ny<-.25,1.,sm(ax/(ax+np.maximum(ny,0)+.7*np.abs(Nn[:,2])+1e-6),.42,.68))
    if tileall: side=np.ones(nv)
    hw=v['front'][3]/2; far=np.maximum(sm(np.abs(P[:,0]),hw-.05,hw-.012),1-sm(P[:,2],hj.z+v['front'][1]-hw*4/3+.01,hj.z+v['front'][1]-hw*4/3+.05))
    if not cloth: far=np.where(P[:,2]<hj.z-.12,1.,0.)
    lv=np.zeros(len(me.loops),int); me.loops.foreach_get('vertex_index',lv)
    for k,(a,b) in U.items():
        l=me.uv_layers.new(name=k); l.data.foreach_set('uv',np.stack([a[lv],b[lv]],1).ravel())
    for k,a in (('side',side),('far',far)):
        t=me.attributes.new(k,'FLOAT','POINT'); t.data.foreach_set('value',a.astype('f'))
    for i in slots: me.materials[i]=m
def texture(c,which):
    bpy.context.view_layer.update(); hd=img(W_+f'head_{which}.png'); bd=img(W_+f'tex_{which}_body.png'); tl=img(W_+f'tile_{which}.png'); n=c.name
    sk=texmat(n+'_Tskin',hd,img(W_+f'tex_{which}_skin.png'),tl,.55,False); cl=texmat(n+'_Tcloth',hd,bd,tl,.85,True); hr=texmat(n+'_Thair',hd,bd,tl,.8,True,True)
    project(c.body,which,c.hj,sk,[0]+([3] if which=='k' else [])); project(c.cloth,which,c.hj,cl,[0],True)
    for o in list(bpy.data.objects):
        if o.type!='MESH' or not o.name.startswith(n+'_'): continue
        t=o.name[2:]
        if t.startswith(('collar','hood')): project(o,which,c.hj,cl,[0],True,t.startswith('hood'))
        elif t.startswith(('cap','curl')) or (t[0]=='c' and t[1:].isdigit()): project(o,which,c.hj,hr,range(len(o.data.materials)),haironly=True)
