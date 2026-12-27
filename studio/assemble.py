"""assemble.py NAME: joins VoiceStudio takes (voix/NAME_<id>.wav) into NAME_voice.wav (48k) + NAME_t.json (with word times)"""
import json,sys,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from pocketsphinx import Decoder
n=sys.argv[1];S=json.load(open(n+'.json'));SR=48000;t=S.get('lead',.05);out=[];segs=[]
import re
for id_,cap,gap,*o in S['lines']:
    o=o[0] if o else {};a,sr=sf.read(f'voix/{n}_{id_}.wav');a=a if a.ndim==1 else a.mean(1)
    e=np.convolve(np.abs(a),np.ones(480)/480,'same');i=np.where(e>.012)[0];a=a[max(0,i[0]-900):i[-1]+2600]
    # shorten long inner pauses
    e=np.convolve(np.abs(a),np.ones(960)/960,'same')<.01;keep=np.ones(len(a),bool);run=0;mx=int(o.get('maxgap',.22)*SR)
    for k in range(len(a)):
        run=run+1 if e[k] else 0
        if run>mx:keep[k]=False
    a=a[keep]
    sp=o.get('speed',1.0)
    if sp!=1:
        import subprocess;sf.write('/tmp/x.wav',a,SR);subprocess.check_call(f'ffmpeg -y -v error -i /tmp/x.wav -af rubberband=tempo={sp} /tmp/y.wav',shell=True);a,_=sf.read('/tmp/y.wav')
    r=np.sqrt((a[np.abs(a)>.02]**2).mean());a=np.tanh(a*.17/r*1.0);a=a/max(1,abs(a).max()/.95)
    fd=240;a[:fd]*=np.linspace(0,1,fd);a[-fd:]*=np.linspace(1,0,fd)
    d=len(a)/SR;ws=cap.split();times=None
    try:
        q=a
        if o.get('who')=='bolt':
            import subprocess;sf.write('/tmp/x.wav',a,SR);subprocess.check_call('ffmpeg -y -v error -i /tmp/x.wav -af rubberband=pitch=0.75 /tmp/y.wav',shell=True);q,_=sf.read('/tmp/y.wav')
        p=(resample_poly(q,1,3)*28000).astype('<i2').tobytes();dec=Decoder(lm=None,loglevel='FATAL')
        dec.set_align_text(re.sub(r"[^a-z' ]",'',cap.lower()));dec.start_utt();dec.process_raw(p,full_utt=True);dec.end_utt()
        w=[(s.word,s.start_frame/100) for s in dec.seg() if s.word[0] not in '<[']
        if len(w)==len(ws):times=[round(t+x[1],3) for x in w]
    except Exception as ex:print('align',id_,ex)
    if o.get('times'):times=[round(t+x,3) for x in o['times']]
    segs.append(dict(id=id_,text=cap,start=t,end=t+d,words=times,who=o.get('who','n')));out.append((t,a));t+=d+gap
T=t+S.get('tail',.2);v=np.zeros(int(T*SR)+SR)
for s,a in out:i=int(s*SR);v[i:i+len(a)]+=a
sf.write(n+'_voice.wav',v[:int(T*SR)],SR);json.dump(dict(T=T,segs=segs),open(n+'_t.json','w'))
print(round(T,2));[print(f"{s['start']:.2f}-{s['end']:.2f}",s['id'],s['text'],s['words'] and [round(x-s['start'],2) for x in s['words']]) for s in segs]
