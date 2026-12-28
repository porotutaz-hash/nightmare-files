# Vidéos façon PS2 (Blender + MakeHuman)

`pavillon.py` : exemple complet de 10 s, « French Dream ». `humains.py` : fabrique les personnages (visage, peau, vêtements, os, expressions).

1. `pip install bpy pillow numpy` (Blender 5.3, sans interface) et ffmpeg.
2. Extension MPFB : cloner `github.com/makehumancommunity/mpfb2`, puis lier `src/mpfb` dans `~/.config/blender/5.3/extensions/user_default/mpfb`.
3. Peaux, cheveux, vêtements : extraire `makehuman-data_1.1.1-1_all.deb` (archive.ubuntu.com, `pool/universe/m/makehuman/`) avec `dpkg-deb -x`, puis `python npz2obj.py DOSSIER/usr/share/makehuman/data`. Ne pas mettre ces fichiers dans le dépôt.
4. Voix : `mari.mp3`, `femme.mp3`, `banquier.mp3` dans un dossier. La bouche suit le volume.
5. `MH_DATA=.../data python pavillon.py t SORTIE SONS` : planche de contrôle. `r SORTIE SONS 0 240` : toutes les images.

Pour une nouvelle vidéo : copier `pavillon.py`, changer décor, personnages, répliques (`VOIX`, `SUB`) et plans (`CUTS`, `scene`).
