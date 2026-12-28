# remplace le fond gris des planches par la couleur voisine (plus de lisere clair) et eclaircit le tour des yeux de Josiane
import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt as edt, binary_erosion, binary_fill_holes, gaussian_filter as gf, label
G='../gen/'
for w in 'jk':
    a=np.asarray(Image.open(G+f'{w}_head.png').convert('RGB'),float)/255; b=np.asarray(Image.open(f'sheet_{w}_head.png').convert('RGB'),float)/255
    out=a.copy()
    for s in (slice(0,768),slice(768,1536)):
        p=a[:,s]; bg=(np.abs(p-p[4,4]).max(-1)<.07); l,_=label(bg); keep=np.isin(l,np.unique(np.concatenate([l[0],l[:,0],l[:,-1]]))[1:]) if True else bg
        fg=binary_erosion(~keep,iterations=4,border_value=1); i=edt(~fg,return_distances=False,return_indices=True); out[:,s]=p[i[0],i[1]]
    if w=='j':
        y,x=np.mgrid[0:1024,0:1536]
        for cx in(330,442): 
            m=np.exp(-(((x-cx)/58)**2+((y-424)/36)**2)**2)[...,None]; out=out*(1-m)+(out**.62)*m
    Image.fromarray((np.clip(out,0,1)*255).astype('uint8')).save(f'head_{w}.png')
