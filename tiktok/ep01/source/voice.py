import subprocess,numpy as np,soundfile as sf
from timeline import *
mix={'J':np.zeros(480000),'K':np.zeros(480000)}
for n,(f,a,b,tp,o) in SEG.items():
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-to',str(b),'-i',G+f+'.wav','-af',f'rubberband=tempo={tp},highpass=f=90,acompressor=threshold=-20dB:ratio=3:attack=4:release=90,afade=t=in:d=0.008','-ar','48000','-ac','1',f'v_{n}.wav'],check=True)
    x,_=sf.read(f'v_{n}.wav'); r=np.sqrt(np.mean(x[np.abs(x)>.02]**2)); x*=.13/r; i=int(o*48000); x=x[:480000-i]; mix['J' if n[0]=='j' else 'K'][i:i+len(x)]+=x; print(n,o,o+len(x)/48000,np.abs(x).max())
sf.write('voice.wav',mix['J']+mix['K'],48000)
env={}
for k,x in mix.items():
    w=1600; e=np.array([np.sqrt(np.mean(x[max(0,i*w-600):i*w+1000]**2)) for i in range(300)]); env[k]=np.clip(e/.16,0,1.2)
np.savez('env.npz',**env)
