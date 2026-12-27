import json,sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');ep=sys.argv[1]
S=json.load(open(f'{ep}.json'));SR=24000;t=S.get('lead',.1);out=[];segs=[]
def trim(a):
    i=np.where(np.abs(a)>.012)[0];return a[max(0,i[0]-300):i[-1]+1300]
for id_,cap,gap,*say in S['lines']:
    a,_=k.create(say[0] if say else cap,voice=S['voice'],speed=S['speed'],lang='en-us')
    a=trim(np.asarray(a,np.float32));a=a/np.abs(a).max()*.85
    segs.append(dict(id=id_,text=cap,start=t,end=t+len(a)/SR));out.append((t,a));t+=len(a)/SR+gap
T=t+S.get('tail',.2);v=np.zeros(int(T*SR)+SR,np.float32)
for s,a in out:
    i=int(s*SR);v[i:i+len(a)]+=a
sf.write(f'{ep}_voice.wav',v[:int(T*SR)],SR);json.dump(dict(T=T,segs=segs),open(f'{ep}_t.json','w'))
print(round(T,2));[print(f"{s['start']:.2f}-{s['end']:.2f} {s['id']} {s['text']}") for s in segs]
