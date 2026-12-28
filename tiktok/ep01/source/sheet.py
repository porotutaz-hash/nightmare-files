import sys; sys.path.insert(0,'/tmp/claude-0/s/918325156967/scratchpad/work')
import bpy; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.world=bpy.data.worlds.new('w')
from char import *
from cast import *
from views import VIEWS
which,full=sys.argv[1],len(sys.argv)>2
c=josiane() if which=='j' else kevin()
if not full:
    for o in bpy.data.objects:
        if any(k in o.name for k in('J_fr','J_lens','J_br','J_hoop')): o.hide_render=True
sc=bpy.context.scene; w=sc.world; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(.8,.8,.8,1); bg.inputs[1].default_value=.95
l=bpy.data.lights.new('k','AREA'); l.energy=25; l.size=3; lo=bpy.data.objects.new('k',l); sc.collection.objects.link(lo); lo.location=(-.6,-3,2.8); lo.rotation_euler=(Vector((0,0,.7))-lo.location).to_track_quat('-Z','Y').to_euler()
sc.render.engine='CYCLES'; sc.cycles.samples=12; sc.cycles.use_denoising=True; sc.view_settings.view_transform='Standard'
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co; cam.type='ORTHO'
for tag,(ang,dz,cy,wd,rx,ry) in VIEWS[which].items():
    a=math.radians(ang); cam.sensor_fit='HORIZONTAL'; cam.ortho_scale=wd; co.location=(3*math.sin(a)+(0),-3*math.cos(a)+(cy if ang else 0),c.hj.z+dz); co.rotation_euler=(math.pi/2,0,a)
    sc.render.resolution_x,sc.render.resolution_y=rx,ry; sc.render.filepath=f'sh_{which}{"F" if full else ""}_{tag}.png'; bpy.ops.render.render(write_still=True)
