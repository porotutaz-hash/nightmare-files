"""Personnages humains façon PS2 : corps MakeHuman (extension MPFB), textures photo réduites, éclairage simple.
Variables : MH_DATA = dossier 'data' de MakeHuman (skins/, clothes/, hair/...). Les fichiers MakeHuman ne sont pas dans le dépôt."""
import bpy, os, math, random, importlib, addon_utils
import numpy as np
from mathutils import Vector, Matrix
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
MH = os.environ["MH_DATA"]
bpy.ops.wm.read_factory_settings(use_empty=True)
addon_utils.enable("bl_ext.user_default.mpfb", default_set=True)
P = "bl_ext.user_default.mpfb."
HS = importlib.import_module(P+"services.humanservice").HumanService
TS = importlib.import_module(P+"services.targetservice").TargetService
LS = importlib.import_module(P+"services.locationservice").LocationService
HP = importlib.import_module(P+"entities.objectproperties").HumanObjectProperties
TG = LS.get_mpfb_data("targets")

def bimg(pil, name="t"):
    a = np.asarray(pil.convert("RGBA")).astype("float32")[::-1]/255
    im = bpy.data.images.new(name, pil.width, pil.height, alpha=True); im.pixels.foreach_set(a.ravel()); im.pack(); return im
def mat(pil, alpha=False, cut=.45, emit=0, spec=0.0, interp="Linear"):
    m = bpy.data.materials.new("ps2"); n = m.node_tree; n.nodes.clear(); N = n.nodes.new; L = n.links.new
    o = N("ShaderNodeOutputMaterial"); t = N("ShaderNodeTexImage"); t.image = bimg(pil); t.interpolation = interp; t.name = "T"
    b = N("ShaderNodeEmission" if emit else "ShaderNodeBsdfDiffuse"); L(t.outputs[0], b.inputs[0]); s = b.outputs[0]
    if emit: b.inputs["Strength"].default_value = emit
    if spec:
        g = N("ShaderNodeBsdfGlossy"); g.inputs["Roughness"].default_value = .38; x = N("ShaderNodeMixShader"); x.inputs[0].default_value = spec
        L(s, x.inputs[1]); L(g.outputs[0], x.inputs[2]); s = x.outputs[0]
    if alpha:
        k = N("ShaderNodeMath"); k.operation = "GREATER_THAN"; k.inputs[1].default_value = cut; L(t.outputs[1], k.inputs[0])
        r = N("ShaderNodeBsdfTransparent"); x = N("ShaderNodeMixShader"); L(k.outputs[0], x.inputs[0]); L(r.outputs[0], x.inputs[1]); L(s, x.inputs[2]); s = x.outputs[0]
    m.use_fake_user = True; L(s, o.inputs[0]); return m
def tex(path, size, tint=None, sat=1, con=1, bri=1, blur=0):
    im = Image.open(path).convert("RGBA"); a = im.getchannel("A"); rgb = im.convert("RGB")
    if tint:
        g = np.asarray(rgb.convert("L")).astype(float)[..., None]; g = np.clip(g/max(np.percentile(g, 93), 1), 0, 1.25)
        rgb = Image.fromarray(np.clip(g*np.array(tint)*1.0, 0, 255).astype("uint8"))
    rgb = ImageEnhance.Brightness(ImageEnhance.Contrast(ImageEnhance.Color(rgb).enhance(sat)).enhance(con)).enhance(bri)
    rgb.putalpha(a); s = size/max(im.size)
    return rgb.resize((max(1, int(im.width*s)), max(1, int(im.height*s))), Image.LANCZOS)

class Humain:
    """macro : dict gender/age/muscle/weight/height ; cibles : {'nose/nose-hump-incr': .6}"""
    def __init__(s, macro, cibles, skin, skin_fx, hair, clothes, shoes, brows, brow_tint, eye="brown", face_px=512):
        b = s.b = HS.create_human(mask_helpers=True)
        for k, v in dict(dict(african=0, asian=0, caucasian=1, proportions=.6), **macro).items(): HP.set_value(k, v, entity_reference=b)
        TS.reapply_macro_details(b)
        for k, v in cibles.items(): TS.load_target(b, f"{TG}/{k}.target.gz", weight=v)
        s.rig = HS.add_builtin_rig(b, "default"); s.objs = {}
        def add(p, t, m):
            o = HS.add_mhclo_asset(f"{MH}/{p}", b, asset_type=t, subdiv_levels=0, material_type="MAKESKIN")
            o.data.materials.clear(); o.data.materials.append(m); s.objs[t+p.split('/')[-1]] = o; return o
        sk = tex(f"{MH}/skins/textures/{skin}", face_px); sk = skin_fx(sk) if skin_fx else sk
        b.data.materials.clear(); s.skin = mat(sk, spec=.035); b.data.materials.append(s.skin)
        for p in b.data.polygons: p.material_index = 0
        E = f"{MH}/eyes/materials/{eye}_eye.png"
        s.eyes = add("eyes/low-poly/low-poly.mhclo", "Eyes", mat(tex(E, 256, bri=1.45), alpha=True, spec=.04))
        add("teeth/teeth_base/teeth_base.mhclo", "Teeth", mat(Image.new("RGB", (8, 8), (205, 192, 168)), emit=.62))
        s.brow = add(f"eyebrows/{brows}/{brows}.mhclo", "Eyebrows", mat(tex(f"{MH}/eyebrows/{brows}/{brows}.png", 256, brow_tint), alpha=True, cut=.2))
        if hair: h, tint, f = hair; s.hair = add(f"hair/{h}/{h}.mhclo", "Hair", mat(tex(f"{MH}/hair/{h}/{f or h+'_diffuse.png'}", 256, tint), alpha=True))
        c, kw = clothes; add(f"clothes/{c}/{c}.mhclo", "Clothes", mat(kw.pop("fx", lambda x: x)(tex(f"{MH}/clothes/{c}/{c}_diffuse.png", 512, **kw))))
        add(f"clothes/{shoes}/{shoes}.mhclo", "Clothes", mat(tex(f"{MH}/clothes/{shoes}/{shoes}_diffuse.png", 128)))
        s.keys = {}
        for o in [b]+list(s.objs.values()):
            for md in o.modifiers:
                if md.type == "SUBSURF": md.levels = md.render_levels = 0
    def expr(s, **kw):
        """expr(mouth_open=.5) : cibles d'expression, appliquées au visage seul."""
        for k, v in kw.items():
            n = k.replace("_", "-")
            if n not in s.keys: TS.load_target(s.b, f"{TG}/expression/units/caucasian/{n}.target.gz", weight=0.0, name="x-"+n); s.keys[n] = s.b.data.shape_keys.key_blocks["x-"+n]
            s.keys[n].value = v
    def rot(s, bone, axis, deg):
        """tourne un os autour d'un axe du repère du personnage (x = sa gauche, -y = devant, z = haut)."""
        bpy.context.view_layer.update(); p = s.rig.pose.bones[bone]; h = p.head.copy()
        p.matrix = Matrix.Translation(h) @ Matrix.Rotation(math.radians(deg), 4, Vector(axis)) @ Matrix.Translation(-h) @ p.matrix; bpy.context.view_layer.update()
    def tete(s):
        p = s.rig.pose.bones["head"]; return s.rig.matrix_world @ p.head, s.rig.matrix_world @ p.tail
