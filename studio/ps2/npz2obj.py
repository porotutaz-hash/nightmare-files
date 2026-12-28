"""Convertit les maillages .npz de MakeHuman (paquet Ubuntu makehuman-data) en .obj lisibles par MPFB. Usage : npz2obj.py DOSSIER_DATA"""
import numpy as np, sys, glob, os
for f in glob.glob(sys.argv[1]+"/**/*.npz", recursive=True):
    if f.endswith("targets.npz") or os.path.exists(f[:-3]+"obj"): continue
    z = np.load(f)
    if "coord" not in z.files: continue
    names = b"".join(z["fgstr"].tolist()).decode() if "fgstr" in z.files else ""
    with open(f[:-3]+"obj", "w") as o:
        o.writelines("v %.4f %.4f %.4f\n" % tuple(v) for v in z["coord"]); uv = "fuvs" in z.files and len(z["texco"]) > 0
        if uv: o.writelines("vt %.5f %.5f\n" % tuple(v) for v in z["texco"])
        for a, b in zip(z["fvert"], z["fuvs"] if uv else z["fvert"]):
            q = list(zip(a.tolist(), b.tolist())); q = q[:3] if q[3][0] == q[0][0] or q[3][0] == q[2][0] else q
            o.write("f "+" ".join(f"{i+1}/{j+1}" if uv else str(i+1) for i, j in q)+"\n")
