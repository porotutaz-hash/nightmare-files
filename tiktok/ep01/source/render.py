import sys,time
from anim import *
a=sys.argv[1]; out=sys.argv[2]; fr=[int(x) for x in a.split(',')] if ',' in a else list(range(*[int(x) for x in a.split(':')]))
sc=setup(fr); sc.cycles.samples=int(os.environ.get('SPP','8')); cy=sc.cycles; q=os.environ.get('Q','')
if 'f' in q:
    cy.denoising_quality='FAST'; cy.denoising_input_passes='RGB_ALBEDO'
if 'b' in q: cy.diffuse_bounces=1; cy.max_bounces=2; cy.transparent_max_bounces=4
if 'a' in q: cy.use_adaptive_sampling=True; cy.adaptive_threshold=.08; cy.adaptive_min_samples=4
th=int(os.environ.get('TH','0'))
if th: sc.render.threads_mode='FIXED'; sc.render.threads=th
for f in fr:
    p=f'{out}{f:04d}.png'
    if os.path.exists(p): continue
    t=time.time(); sc.frame_set(f); sc.render.filepath=p; bpy.ops.render.render(write_still=True); print('F',f,round(time.time()-t,1),flush=True)
