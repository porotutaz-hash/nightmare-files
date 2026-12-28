import sys,os; sys.path.insert(0,'/tmp/claude-0/s/918325156967/scratchpad/work')
import bpy; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.world=bpy.data.worlds.new('w')
from char import *
from cast import *
from tex import *
def plane(name,co,uv,im=None,color=None,rough=.8,emit=0):
    o=mesh(name,co,[[0,1,2,3]],[mat(name+'_m',color or (.8,.8,.8),rough,.3)],smooth=False)
    if im:
        nt=o.data.materials[0].node_tree; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(im,check_existing=True); b=nt.nodes['Principled BSDF']
        l=o.data.uv_layers.new(name='uv'); l.data.foreach_set('uv',np.array(uv,'f').ravel()); nt.links.new(t.outputs[0],b.inputs['Base Color'])
        if emit: nt.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emit
    return o
def look(o,t): o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def light(n,loc,tgt,e,size,col):
    l=bpy.data.lights.new(n,'AREA'); l.energy=e; l.size=size; l.color=col; o=bpy.data.objects.new(n,l); bpy.context.scene.collection.objects.link(o); o.location=loc; look(o,tgt); return o
def room():
    H=2.6; X=1.95; YA=1.15; YB=-2.55
    Q=[(0,0),(1,0),(1,1),(0,1)]
    # mur A derriere Josiane (boites, porte LOGE) ; mur B derriere Kevin (ascenseur, entree)
    plane('wallA',[(-X,YA,0),(X,YA,0),(X,YA,H),(-X,YA,H)],Q,G_+'wallA.png',emit=.10)
    plane('wallB',[(X,YB,0),(-X,YB,0),(-X,YB,H),(X,YB,H)],Q,G_+'wallB.png',emit=.16)
    plane('side-1',[(-X,YB,0),(-X,YA,0),(-X,YA,H),(-X,YB,H)],[(0,0),(.69,0),(.69,1),(0,1)],G_+'wallA.png',emit=.10)
    plane('side1',[(X,YA,0),(X,YB,0),(X,YB,H),(X,YA,H)],[(0,0),(.69,0),(.69,1),(0,1)],G_+'wallA.png',emit=.10)
    plane('floor',[(-X,YB,0),(X,YB,0),(X,YA,0),(-X,YA,0)],[(0,0),(4,0),(4,3.8),(0,3.8)],W_+'floor.png',rough=.35)
    plane('ceil',[(-X,YA,H),(X,YA,H),(X,YB,H),(-X,YB,H)],Q,color=(.55,.48,.36))
def place(c,x,y,rz):
    zmin=c.V[c.used][:,2].min(); c.rig.location=(x,y,-zmin); c.rig.rotation_euler=(0,0,rz); c.zf=-zmin; bpy.context.view_layer.update()
def make():
    J=josiane(); texture(J,'j'); K=kevin(); texture(K,'k')
    room(); place(J,-.02,.10,0); place(K,.02,-.92,math.pi)
    sc=bpy.context.scene; w=sc.world; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(.9,.8,.68,1); bg.inputs[1].default_value=.12
    light('plafond',(0,-.4,2.52),(0,-.4,0),42,1.3,(1,.80,.55))
    sc.render.engine='CYCLES'; cy=sc.cycles; cy.samples=20; cy.use_denoising=True; cy.max_bounces=3; cy.diffuse_bounces=2; cy.glossy_bounces=1; cy.transparent_max_bounces=6; cy.caustics_reflective=cy.caustics_refractive=False
    sc.render.use_persistent_data=True; sc.view_settings.view_transform='Standard'; sc.render.fps=30
    cam=bpy.data.cameras.new('cam'); co=bpy.data.objects.new('cam',cam); sc.collection.objects.link(co); sc.camera=co; cam.sensor_fit='VERTICAL'; cam.sensor_height=24
    sc.render.resolution_x,sc.render.resolution_y=int(os.environ.get('RX','360')),int(os.environ.get('RX','360'))*16//9
    return sc,J,K,co
