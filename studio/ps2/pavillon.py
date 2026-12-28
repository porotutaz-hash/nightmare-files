"""French Dream PS2 : « Le pavillon » (10 s). MH_DATA=... python pavillon.py t|r DOSSIER DOSSIER_SONS"""
import sys, os, subprocess, wave; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from humains import *
from PIL import ImageFont
MODE, OUT, SON = sys.argv[1], os.path.abspath(sys.argv[2]), os.path.abspath(sys.argv[3]); os.makedirs(OUT, exist_ok=True)
FPS, W, H = 24, 640, 480
random.seed(3); np.random.seed(3); sc = bpy.context.scene

# ---------- son : une voix par plan, la bouche suit le volume ----------
CUTS = [0, 3.3, 5.35, 7.45, 10.0]
VOIX = [("mari", .3, .23), ("femme", 3.42, .12), ("banquier", 5.5, .0)]
def lire(n):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{SON}/{n}.mp3", "-ac", "1", "-ar", "24000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, "<i2").astype(float)/32768
S = {}
for n, t0, cut in VOIX:
    x = lire(n)[int(cut*24000):]; S[n] = (t0, x/np.abs(x).max()*.9)
def bouche(n, t):
    t0, x = S[n]; i = int((t-t0)*24000)
    if i < 0 or i >= len(x): return 0
    return min(1, float(np.sqrt((x[max(0, i-500):i+700]**2).mean()))*4.2)

# ---------- textures du décor ----------
def noisy(im, a=9, b=.5):
    x = np.asarray(im.convert("RGB")).astype(float); h, w = x.shape[:2]
    big = np.asarray(Image.fromarray(np.random.normal(0, a, (max(h//10, 2), max(w//10, 2))).astype("float32")).resize((w, h), 2))[..., None]
    return Image.fromarray(np.clip(x+np.random.normal(0, a*.7, (h, w, 1))+big, 0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(b))
def plain(c, a=9, s=64): return noisy(Image.new("RGB", (s, s), c), a)
def tuiles():
    im = Image.new("RGB", (128, 128), (150, 78, 52)); d = ImageDraw.Draw(im)
    for r in range(8):
        for k in range(-1, 9):
            c = random.randint(-22, 18); x = k*16+(r % 2)*8; d.rectangle((x, r*16, x+15, r*16+15), fill=(150+c, 92+c, 68+c)); d.line((x, r*16, x, r*16+15), fill=(92, 44, 30)); d.line((x+5, r*16, x+5, r*16+12), fill=(174+c, 114+c, 88+c), width=2)
        d.line((0, r*16+15, 128, r*16+15), fill=(78, 38, 28), width=2)
    return noisy(im, 6)
def haie():
    im = Image.new("RGB", (128, 128), (36, 54, 30)); d = ImageDraw.Draw(im)
    for _ in range(1500):
        x, y = random.randint(0, 127), random.randint(0, 127); c = random.randint(-16, 34); d.line((x, y, x+random.randint(-3, 3), y+random.randint(2, 6)), fill=(44+c, 68+c, 34+c//2))
    return im
def herbe():
    im = Image.new("RGB", (128, 128), (88, 102, 54)); d = ImageDraw.Draw(im)
    for _ in range(1100): x, y = random.randint(0, 127), random.randint(0, 127); c = random.randint(-24, 24); d.line((x, y, x+1, y+3), fill=(90+c, 106+c, 56+c//2))
    return im
def paves():
    im = Image.new("RGB", (128, 128), (142, 130, 118)); d = ImageDraw.Draw(im)
    for r in range(16):
        for k in range(-1, 9): c = random.randint(-16, 14); x = k*16+(r % 2)*8; d.rectangle((x, r*8, x+15, r*8+7), fill=(148+c, 132+c, 118+c), outline=(98, 88, 80))
    return noisy(im, 5)
def lames(c, n=6, vert=False):
    im = Image.new("RGB", (64, 64), c); d = ImageDraw.Draw(im)
    for k in range(n): p = k*64//n; d.line((p, 0, p, 64) if vert else (0, p, 64, p), fill=tuple(int(v*.62) for v in c), width=2); 
    return noisy(im, 5)
def fenetre():
    im = Image.new("RGB", (64, 64), (54, 62, 72)); d = ImageDraw.Draw(im); d.polygon([(6, 60), (30, 6), (42, 6), (18, 60)], fill=(92, 104, 114))
    for y in range(0, 64, 5): d.arc((-6, y-6, 70, y+6), 0, 180, fill=(120, 122, 120))
    d.rectangle((0, 0, 63, 63), outline=(226, 224, 214), width=5); d.line((32, 0, 32, 64), fill=(226, 224, 214), width=5); return noisy(im, 4, .3)
def ciel():
    h, w = 128, 256; g = np.linspace(0, 1, h)[:, None, None]; x = np.array([124, 142, 160])*(1-g)+np.array([206, 200, 184])*g; x = np.repeat(x, w, 1)
    n = sum(np.asarray(Image.fromarray(np.random.normal(0, 1, (4*2**k, 6*2**k)).astype("float32")).resize((w, h), 3))/2**k for k in range(4)); x += np.clip(n, 0, 2)[..., None]*24
    return Image.fromarray(np.clip(x, 0, 255).astype("uint8"))
def panneau():
    im = Image.new("RGB", (160, 112), (236, 232, 220)); d = ImageDraw.Draw(im); F = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", s)
    d.rectangle((0, 0, 159, 111), outline=(40, 70, 120), width=5); d.text((80, 30), "PAVILLON", font=F(21), fill=(40, 70, 120), anchor="mm"); d.text((80, 58), "À VENDRE", font=F(21), fill=(40, 70, 120), anchor="mm")
    b = Image.new("RGBA", (190, 40), (186, 28, 28, 255)); ImageDraw.Draw(b).text((95, 20), "VENDU", font=F(31), fill="white", anchor="mm"); b = b.rotate(14, expand=True, resample=3); im.paste(b, (80-b.width//2, 72-b.height//2), b); return noisy(im, 4, .3)
def voiture(c):
    im = Image.new("RGB", (512, 200), c); d = ImageDraw.Draw(im); X = lambda v: int(v/4.2*512); Y = lambda v: int(200-(v/1.7)*200)
    for i in range(200): d.line((0, i, 512, i), fill=tuple(int(v*(1.12-.45*i/200)) for v in c))
    for p in ([(1.12, 1.10), (1.80, 1.50), (2.28, 1.52), (2.28, 1.10)], [(2.36, 1.10), (2.36, 1.52), (3.05, 1.53), (3.10, 1.10)], [(3.18, 1.10), (3.14, 1.53), (3.48, 1.52), (3.85, 1.14)]):
        d.polygon([(X(a), Y(b)) for a, b in p], fill=(28, 34, 42)); a = [(X(a), Y(b)) for a, b in p]; d.line(a+a[:1], fill=(18, 18, 20), width=4); d.line((a[0][0]+16, a[0][1]-6, a[1][0]+10, a[1][1]+8), fill=(96, 110, 120), width=5)
    for v in (1.10, 2.32, 3.14): d.line((X(v), Y(1.08), X(v), Y(.38)), fill=(30, 32, 36), width=3)
    d.rectangle((0, Y(.62), 512, Y(.54)), fill=(48, 50, 54)); d.rectangle((0, Y(.36), 512, 200), fill=(38, 38, 40))
    for v in (2.12, 2.98): d.rectangle((X(v), Y(.95), X(v+.16), Y(.89)), fill=(40, 42, 46))
    for v in (.78, 3.42): d.ellipse((X(v-.42), Y(.76), X(v+.42), Y(-.08)), fill=(14, 14, 16))
    return noisy(im, 4, .6)

# ---------- géométrie ----------
def mesh(v, f, uv, mats, loc=(0, 0, 0), rz=0, idx=None):
    me = bpy.data.meshes.new("d"); me.from_pydata(v, [], f); l = me.uv_layers.new()
    for p in me.polygons:
        for k, i in enumerate(p.loop_indices): l.data[i].uv = uv(p.index, k, me.vertices[me.loops[i].vertex_index].co)
        if idx: p.material_index = idx[p.index]
    for m in (mats if isinstance(mats, list) else [mats]): me.materials.append(m)
    o = bpy.data.objects.new("d", me); sc.collection.objects.link(o); o.location = loc; o.rotation_euler.z = rz; return o
Q = [(0, 0), (1, 0), (1, 1), (0, 1)]
def box(c, s, m, rep=0, rz=0):
    x, y, z = (k/2 for k in s); v = [(a*x, b*y, e*z) for e in (-1, 1) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    f = [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7), (3, 2, 1, 0)]; d = [(s[0], s[2]), (s[1], s[2]), (s[0], s[2]), (s[1], s[2]), (s[0], s[1]), (s[0], s[1])]
    return mesh(v, f, lambda i, k, co: (Q[k][0]*(d[i][0]*rep or 1), Q[k][1]*(d[i][1]*rep or 1)), m, c, rz)
M = dict(crepi=mat(plain((214, 192, 156), 8, 128)), tuile=mat(tuiles()), haie=mat(haie()), herbe=mat(herbe()), pave=mat(paves()), volet=mat(lames((96, 58, 38), 7)), porte=mat(lames((110, 70, 44), 5, True)), garage=mat(lames((214, 210, 200), 6)),
         vitre=mat(fenetre(), spec=.12), blanc=mat(plain((220, 216, 206), 5)), route=mat(plain((92, 92, 94), 9, 128)), gris=mat(plain((120, 120, 122), 6)))
def maison(x, y, k=1):
    box((x, y+3, 1.35), (9*k, 6, 2.7), M["crepi"], .5); w = 4.8*k
    v = [(-w, -.45, 2.6), (w, -.45, 2.6), (w, 3, 4.9), (-w, 3, 4.9), (w, 6.45, 2.6), (-w, 6.45, 2.6), (-4.5*k, 0, 2.7), (-4.5*k, 6, 2.7), (4.5*k, 0, 2.7), (4.5*k, 6, 2.7)]
    mesh(v, [(0, 1, 2, 3), (3, 2, 4, 5)], lambda i, q, co: (co.x*.6, (abs(co.y-3))*.7), M["tuile"], (x, y, 0)); mesh(v, [(7, 6, 3), (8, 9, 2)], lambda i, q, co: (co.y*.5, co.z*.5), M["crepi"], (x, y, 0))
    box((x, y-.5, 2.58), (9.7*k, .1, .13), M["blanc"]); box((x+2.6*k, y-.03, 1.05), (2.5, .1, 2.1), M["garage"]); box((x+2.6*k, y-.02, 2.16), (2.7, .1, .12), M["blanc"])
    box((x+.35*k, y-.04, 1.05), (.95, .1, 2.1), M["porte"])
    for a in (-1.35*k, -3.35*k):
        box((x+a, y-.02, 1.45), (1.0, .08, 1.15), M["vitre"]); box((x+a, y-.06, .84), (1.15, .14, .07), M["blanc"])
        for q in (-1, 1): box((x+a+q*.74, y-.05, 1.45), (.42, .06, 1.2), M["volet"])
    box((x-1.5*k, y+3.4, 4.9), (.6, .5, 1.1), M["crepi"], .8)
box((0, 0, -.06), (80, 80, .1), M["herbe"], .45); box((2.6, 2.6, -.02), (3.1, 9, .06), M["pave"], .5); box((0, -1.2, -.02), (40, 3.0, .07), M["pave"], .5); box((0, -6, -.02), (60, 6.5, .06), M["route"], .3)
maison(0, 7); maison(-13, 8); maison(13, 8); maison(-26, 9); maison(26, 9)
for x in (-6.2, 6.4): box((x, 5.2, .85), (.9, 9, 1.75), M["haie"], .8)
box((-3.4, 2.7, .28), (4.6, .55, .62), M["haie"], .9)
v = 40; mesh([(-v, 30, -4), (v, 30, -4), (v, 30, 24), (-v, 30, 24)], [(0, 1, 2, 3)], lambda i, k, c: Q[k], mat(ciel(), emit=1.0))
def monospace(loc, rz, c):
    P = [(0, .3), (0, .72), (.12, .92), (.95, 1.08), (1.72, 1.56), (3.5, 1.62), (4.02, 1.1), (4.15, .75), (4.15, .3)]; n = len(P); y = lambda z: .86-(max(0, z-1.05)*.24)
    v = [(a, -y(b), b) for a, b in P]+[(a, y(b), b) for a, b in P]; f = [tuple(range(n)), tuple(range(2*n-1, n-1, -1))]+[(i+1, i, i+n, i+1+n) for i in range(n-1)]
    side, paint, glass = mat(voiture(c), spec=.1), mat(plain(c, 5), spec=.12), mat(plain((34, 40, 48), 6), spec=.3)
    o = mesh(v, f, lambda i, k, co: (co.x/4.2, co.z/1.7) if i < 2 else (co.y*.4, co.x*.4), [side, paint, glass], loc, rz, [0, 0]+[2 if i in (3, 5) else 1 for i in range(n-1)])
    def add(c2, s, m):
        b = box(c2, s, m); b.parent = o
    noir = mat(plain((26, 26, 28), 5)); phare = mat(plain((226, 226, 214), 10), spec=.2)
    for q in (-1, 1): add((.05, q*.60, .78), (.16, .42, .17), phare); add((1.32, q*.98, 1.12), (.12, .2, .14), paint)
    add((-.02, 0, .45), (.14, 1.70, .2), noir); add((.0, 0, .76), (.1, .62, .09), noir); add((-.10, 0, .47), (.02, .5, .11), mat(plain((232, 232, 226), 3)))
    for a in (.78, 3.42):
        for q in (-1, 1):
            g = [2*math.pi*k/12 for k in range(12)]; w = [(a+.31*math.cos(t), q*.80-.1, .31+.31*math.sin(t)) for t in g]+[(a+.31*math.cos(t), q*.80+.1, .31+.31*math.sin(t)) for t in g]
            t = mesh(w, [tuple(range(12)), tuple(range(23, 11, -1))]+[(k, (k+1) % 12, (k+1) % 12+12, k+12) for k in range(12)], lambda i, k, c3: (c3.x, c3.z), noir); t.parent = o
            w = [(a+.19*math.cos(t), q*.91, .31+.19*math.sin(t)) for t in g]; t = mesh(w, [tuple(range(12))], lambda i, k, c3: (c3.x, c3.z), mat(plain((150, 152, 156), 10))); t.parent = o
monospace((2.35, 2.5, 0), math.radians(78), (92, 112, 122))
for x in (-2.02, -1.18): box((x, 1.5, .6), (.06, .06, 1.3), M["gris"])
box((-1.6, 1.45, 1.22), (1.15, .04, .8), mat(panneau()))

# ---------- personnages ----------
def peint(con=1.22, sat=.86, bri=.9, ton=(1, 1, 1)):
    def f(im):
        a = np.asarray(im.convert("RGB")).astype(float)*np.array(ton); im = Image.fromarray(np.clip(a, 0, 255).astype("uint8"))
        im = ImageEnhance.Brightness(ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(con)).enhance(sat)).enhance(bri); return im.filter(ImageFilter.UnsharpMask(2, 160, 2))
    return f
def polo(c):                                                              # recolore le haut rayé, garde le jean
    def f(im):
        a = np.asarray(im).astype(float); r, g, b = a[..., 0], a[..., 1], a[..., 2]; jean = b-r > 16; L = a[..., :3].mean(-1, keepdims=True)
        n = np.where(jean[..., None], a[..., :3]*.8, np.array(c)*(.72+L/255*.75)); a[..., :3] = np.clip(n, 0, 255); return Image.fromarray(a.astype("uint8"))
    return f
def tshirt(im):                                                           # haut bleu -> rose passé, sans logo
    a = np.asarray(im).astype(float); h, w = a.shape[:2]; L = a[..., :3].mean(-1, keepdims=True); haut = np.zeros((h, w, 1), bool); haut[:int(h*.42)] = True; haut[int(h*.57):int(h*.87), int(w*.72):] = True
    L = np.where(haut, 92+np.random.normal(0, 5, L.shape), L); a[..., :3] = np.where(haut, np.array((172, 104, 112))*(.55+L/255*1.1), a[..., :3]*.8); return Image.fromarray(np.clip(a, 0, 255).astype("uint8"))
mari = Humain(dict(gender=1, age=.62, muscle=.42, weight=.72, height=.55), {"nose/nose-volume-incr": .6, "nose/nose-hump-incr": .4, "head/head-oval": .5, "chin/chin-width-decr": .3, "eyebrows/eyebrows-angle-up": .7, "head/head-scale-vert-incr": .35, "eyes/l-eye-bag-incr": 1, "eyes/r-eye-bag-incr": 1},
              "middleage_lightskinned_male_diffuse2.png", peint(), None, ("male_casualsuit03", dict(fx=polo((150, 158, 140)))), "shoes01", "eyebrow006", (74, 50, 36))
femme = Humain(dict(gender=0, age=.62, muscle=.4, weight=.86, height=.5), {"head/head-round": .6, "head/head-fat-incr": .5, "nose/nose-point-up": .4, "eyebrows/eyebrows-angle-down": .15},
               "middleage_lightskinned_female_diffuse.png", peint(1.2, .95, .92, (1.03, .96, .95)), ("ponytail01", (196, 116, 58), None), ("female_casualsuit01", dict(fx=tshirt)), "shoes05", "eyebrow001", (120, 74, 46), eye="brownlight")
banq = Humain(dict(gender=1, age=.5, muscle=.5, weight=.5, height=.62), {"head/head-rectangular": .6, "chin/chin-prominent-incr": .5, "nose/nose-scale-vert-incr": .4, "eyebrows/eyebrows-angle-up": .4},
              "young_lightskinned_male_diffuse.png", peint(1.2, .9, .88, (1.02, .95, .88)), ("short02", (74, 54, 42), None), ("male_elegantsuit01", dict(bri=1.5, con=1.1)), "shoes03", "eyebrow001", (50, 34, 26))
def lier(h, noms):
    """expressions : clés sur le corps, reportées sur sourcils et dents (sommet du corps le plus proche)."""
    h.expr(**{n: 0.0 for n in noms}); kb = h.b.data.shape_keys.key_blocks; N = len(h.b.data.vertices)
    def co(k): a = np.empty(N*3, "f"); k.data.foreach_get("co", a); return a.reshape(-1, 3)
    base = co(kb[0]); mix = base.copy()
    for k in kb[1:]:
        if k.value: mix += (co(k)-base)*k.value
    h.suite = []
    for nm, o in h.objs.items():
        if not nm.startswith(("Eyebrows", "Teeth")): continue
        n = len(o.data.vertices); a = np.empty(n*3, "f"); o.data.vertices.foreach_get("co", a); a = a.reshape(-1, 3)
        near = np.array([np.argmin(((mix-p)**2).sum(1)) for p in a]); o.shape_key_add(name="Basis")
        for x in noms:
            x = x.replace("_", "-"); d = co(kb["x-"+x])-base; s = o.shape_key_add(name="x-"+x); s.data.foreach_set("co", (a+d[near]).ravel()); h.suite.append((x, s))
def expr(h, **kw):
    for k, v in kw.items():
        k = k.replace("_", "-"); h.keys[k].value = v
        for x, s in h.suite:
            if x == k: s.value = v
EX = ["mouth_open", "mouth_corner_puller", "mouth_depression", "eyebrows_left_inner_up", "eyebrows_right_inner_up", "eyebrows_left_up", "eyebrows_right_up", "eyebrows_left_down", "eyebrows_right_down", "eye_left_closure", "eye_right_closure"]
for h in (mari, femme, banq):
    lier(h, EX)
    for nm, o in h.objs.items():                                          # moins de polygones sur vêtements et cheveux
        if nm.startswith(("Clothes", "Hair")): d = o.modifiers.new("dec", "DECIMATE"); d.ratio = .6 if nm.startswith("Clothes") else .55; o.modifiers.move(len(o.modifiers)-1, 0)
    for q, a in (("L", 1), ("R", -1)):
        h.rot("upperarm01."+q, (0, 1, 0), 38*a); h.rot("upperarm01."+q, (1, 0, 0), -6); h.rot("lowerarm01."+q, (1, 0, 0), -16)
        for i in range(2, 6): h.rot(f"finger{i}-1.{q}", (0, 1, 0), 14*a); h.rot(f"finger{i}-2.{q}", (0, 1, 0), 18*a)
mari.rot("upperarm01.L", (0, 1, 0), -14)
for q, a in (("L", 1), ("R", -1)): femme.rot("upperarm01."+q, (1, 0, 0), -10); femme.rot("lowerarm01."+q, (1, 0, 0), -30); femme.rot("lowerarm01."+q, (0, 0, 1), -30*a)   # mains devant le ventre
banq.rot("lowerarm01.R", (1, 0, 0), -72); banq.rot("lowerarm01.L", (1, 0, 0), -70); banq.rot("lowerarm01.L", (0, 0, 1), -40)
mari.rig.location = (-.36, 0, 0); mari.rig.rotation_euler.z = math.radians(10); femme.rig.location = (.38, .10, 0); femme.rig.rotation_euler.z = math.radians(-16); banq.rig.location = (5.2, .2, 0)
bpy.context.view_layer.update()
def prep(h, bones):
    h.base = {}
    for b in bones: p = h.rig.pose.bones[b]; p.rotation_mode = "QUATERNION"; h.base[b] = (p.matrix_basis.copy(), p.matrix.to_3x3().inverted())
def bouge(h, b, *rots):
    B, inv = h.base[b]; m = B.copy()
    for ax, dg in rots: m = m @ Matrix.Rotation(math.radians(dg), 4, (inv @ Vector(ax)).normalized())
    h.rig.pose.bones[b].matrix_basis = m
for h in (mari, femme, banq): prep(h, ["head", "neck01", "spine03", "upperarm01.L", "upperarm01.R", "lowerarm01.R", "lowerarm01.L"])

# ---------- lumière, caméra ----------
def aire(loc, tgt, e, c, s):
    d = bpy.data.lights.new("l", "AREA"); d.energy = e; d.color = c; d.size = s; o = bpy.data.objects.new("l", d); sc.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(tgt)-Vector(loc)).to_track_quat("-Z", "Y").to_euler()
d = bpy.data.lights.new("s", "SUN"); d.energy = 3.1; d.color = (1, .87, .68); d.angle = .08; o = bpy.data.objects.new("s", d); sc.collection.objects.link(o); o.rotation_euler = (math.radians(52), 0, math.radians(-38))
w = bpy.data.worlds.new("w"); sc.world = w; bg = w.node_tree.nodes.get("Background") or w.node_tree.nodes.new("ShaderNodeBackground"); bg.inputs[0].default_value = (.56, .60, .68, 1); bg.inputs[1].default_value = .95
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam
def look(a, b, l): cam.location = a; cam.rotation_euler = (Vector(b)-Vector(a)).to_track_quat("-Z", "Y").to_euler(); cam.data.lens = l
r = sc.render; r.engine = "CYCLES"; sc.cycles.samples = 10; sc.cycles.max_bounces = 3; sc.cycles.transparent_max_bounces = 6; sc.cycles.use_denoising = True; r.use_persistent_data = True
r.resolution_x, r.resolution_y = W, H; sc.view_settings.view_transform = "Standard"; r.image_settings.file_format = "PNG"
def tete(h): a, b = h.tete(); return (a+b)/2
T = {n: tete(h) for n, h in (("mari", mari), ("femme", femme), ("banq", banq))}
def ease(x): x = min(max(x, 0), 1); return x*x*(3-2*x)
def scene(t):
    i = max(k for k in range(4) if t >= CUTS[k]); u = t-CUTS[i]
    m, f, b = bouche("mari", t), bouche("femme", t), bouche("banquier", t); cl = lambda *ts: max(max(0, 1-abs(t-x)/.09) for x in ts)
    fall = ease((t-8.1)/.7); joie = (1-fall)
    k = cl(1.1, 2.75, 7.75, 9.35); expr(mari, mouth_open=m*.55, mouth_corner_puller=.75*joie, mouth_depression=.8*fall, eyebrows_left_inner_up=.9*fall, eyebrows_right_inner_up=.9*fall, eyebrows_left_up=.5*joie, eyebrows_right_up=.5*joie, eye_left_closure=max(k, .22+.12*fall), eye_right_closure=max(k, .22+.12*fall))
    k = cl(1.9, 5.05); expr(femme, mouth_open=f*.38, mouth_depression=.35, eyebrows_left_down=.4, eyebrows_right_down=.4, eye_left_closure=max(k, .25), eye_right_closure=max(k, .25))
    k = cl(5.62, 7.2); expr(banq, mouth_open=b*.55, mouth_corner_puller=.95, eyebrows_left_up=.6, eyebrows_right_up=.6, eye_left_closure=k, eye_right_closure=k)
    s = math.sin; g = ease((t-.25)/.45)*(1-ease((t-2.9)/.3))
    bouge(mari, "head", ((1, 0, 0), 5*m*s(t*9)+10*fall), ((0, 0, 1), 24*ease((t-.3)/.4)*(1-ease((t-1.5)/.4))+2*s(t*1.7))); bouge(mari, "spine03", ((1, 0, 0), 1.2*s(t*2.4)+5*fall))
    bouge(mari, "upperarm01.R", ((0, 1, 0), 34*g), ((1, 0, 0), -16*g+4*m*s(t*8))); bouge(mari, "lowerarm01.R", ((1, 0, 0), -42*g)); bouge(mari, "upperarm01.L", ((1, 0, 0), 2*s(t*2.1)))
    bouge(femme, "head", ((0, 0, 1), -16*ease((t-1.2)/.5)+(16 if i == 1 else 0)+4*f*s(t*6)), ((1, 0, 0), 4+4*f*s(t*8))); bouge(femme, "spine03", ((1, 0, 0), 1.2*s(t*2.1+1)))
    bouge(banq, "head", ((1, 0, 0), 6*b*s(t*9)), ((0, 1, 0), 6*s(t*2.6))); bouge(banq, "spine03", ((0, 0, 1), 4*s(t*2.2))); bouge(banq, "lowerarm01.R", ((1, 0, 0), -14*b*abs(s(t*7))-4), ((0, 0, 1), 10*b))
    if i == 0: look((-.15+.05*u, -3.7+.10*u, 1.42), (.15, .6, 1.28), 33)
    if i == 1: p = T["femme"]; look(p+Vector((-.10, -1.02+.03*u, .02)), p+Vector((0, 0, -.07)), 42)
    if i == 2: p = T["banq"]; look(p+Vector((.10, -1.22+.03*u, -.04)), p+Vector((0, 0, -.13)), 40)
    if i == 3: p = T["mari"]; look(p+Vector((.10, -1.15+.12*u, .02)), p+Vector((0, 0, -.05)), 42)

# ---------- image finale ----------
DJ = "/usr/share/fonts/truetype/dejavu/DejaVu"
SUB = [(.3, 1.45, "Ça y est, chérie !"), (1.45, 3.2, "On a notre pavillon !"), (3.42, 5.3, "Et on finit de payer quand ?"), (5.5, 7.4, "En 2051 !"), (8.75, 10, "Plus que 300 mensualités.")]
def post(src, dst, t):
    im = Image.open(src).convert("RGB"); a = np.asarray(im).astype(float)/255; a = np.clip((a-.5)*1.10+.49, 0, 1)*np.array((1.03, 1.0, .92)); a = a+np.random.normal(0, .008, a.shape[:2]+(1,))
    g = 1-ease((t-9.75)/.25); im = Image.fromarray(np.clip(a*255*g, 0, 255).astype("uint8")).resize((1440, 1080), Image.BILINEAR); d = ImageDraw.Draw(im)
    if t < 2.0:
        for k, s in enumerate(("SAMEDI.", "10H12.")): d.text((720, 76+k*82), s, font=ImageFont.truetype(DJ+"Serif-Bold.ttf", 76), fill=(222, 176, 62), anchor="mm", stroke_width=5, stroke_fill=(20, 12, 4))
    for a0, b0, s in SUB:
        if a0 <= t < b0: d.text((720, 960), s, font=ImageFont.truetype(DJ+"Sans-Bold.ttf", 54), fill=(255, 232, 40), anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0))
    im.save(dst, quality=95)
if __name__ == "__main__":
    if MODE == "t": L = [(k, t) for k, t in enumerate((1.0, 4.0, 6.0, 7.6, 9.2, 2.3))]
    else: a, b = (int(x) for x in (sys.argv[4:6] or (0, 240))); L = [(k, k/FPS) for k in range(a, b)]
    for k, t in L: scene(t); raw = f"{OUT}/raw{L[0][0]}.png"; r.filepath = raw; bpy.ops.render.render(write_still=True); post(raw, f"{OUT}/{'t' if MODE == 't' else 'f'}{k:04d}.jpg", t)
