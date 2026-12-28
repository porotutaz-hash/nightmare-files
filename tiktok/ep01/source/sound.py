"""Musique originale de synthese (basse + pizzicato), bruitages, reverberation de hall, mixage final."""
import numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt
from timeline import *
SR=48000; N=int(SR*DUR); R=np.random.default_rng(2); T=np.arange(N)/SR
def put(m,x,t,g=1): i=int(t*SR); x=x[:max(0,N-i)]; m[i:i+len(x)]+=x*g
f0=lambda n: 440*2**((n-69)/12)
def pizz(n,d=.28,b=5):
    t=np.arange(int(SR*d))/SR; return sum(np.sin(2*np.pi*f0(n)*k*t)/k**1.6*np.exp(-t*(b+3*k)*1.6) for k in range(1,7))*np.minimum(t/.002,1)
def bass(n,d=.34):
    t=np.arange(int(SR*d))/SR; return (np.sin(2*np.pi*f0(n)*t)+.4*np.sin(4*np.pi*f0(n)*t)+.15*np.sign(np.sin(2*np.pi*f0(n)*t)))*np.exp(-t*6)*np.minimum(t/.004,1)
def hat(): t=np.arange(2400)/SR; return R.standard_normal(2400)*np.exp(-t*110)
def whoosh(d=.28):
    n=int(SR*d); e=np.sin(np.pi*np.linspace(0,1,n))**2; return sosfilt(butter(2,[500,3800],'band',fs=SR,output='sos'),R.standard_normal(n))*e
mus=np.zeros(N); b=60/126/2      # croches
line=[45,None,52,None,45,None,51,50, 43,None,50,None,44,None,51,52]; mel=[69,None,None,72,None,71,None,None, 67,None,None,71,None,68,None,64]
STOP=7.72                        # la musique se coupe juste avant le « SI ! »
for i in range(int(STOP/b)):
    t=i*b
    if line[i%16]: put(mus,bass(line[i%16]),t,.30)
    if mel[i%16]: put(mus,pizz(mel[i%16]),t,.16)
    put(mus,hat(),t,.035 if i%2 else .015)
i=int(STOP*SR); mus[i:]=0; mus[i-1400:i]*=np.linspace(1,0,1400)
fx=np.zeros(N)
put(fx,whoosh(.35),.02,.35)
for c in CUTS[1:5]: put(fx,whoosh(.22),c-.13,.18)
t=np.arange(int(.5*SR))/SR; put(fx,np.sin(2*np.pi*(150*np.exp(-t*9)+42)*t)*np.exp(-t*7),7.80,.55)    # impact du SI
def beep(f,d=.07): t=np.arange(int(SR*d))/SR; return np.sign(np.sin(2*np.pi*f*t))*np.exp(-t*25)*.3
me,_=sf.read(G+'meow.wav'); put(fx,me[int(.09*SR):]/np.abs(me).max(),8.58,.50)
ji,_=sf.read(G+'jingle.wav'); ji=ji/np.abs(ji).max(); put(fx,ji,9.0,.34)
put(fx,beep(880),9.42,.3); put(fx,beep(1175),9.50,.3)
hum=sosfilt(butter(2,[80,400],'band',fs=SR,output='sos'),R.standard_normal(N))*.012+.004*np.sin(2*np.pi*100*T)
v,_=sf.read('voice.wav'); n=int(.45*SR); ir=R.standard_normal((2,n))*np.exp(-np.arange(n)/SR*13); ir=sosfilt(butter(1,[300,5000],'band',fs=SR,output='sos'),ir); ir/=np.sqrt((ir**2).sum(1,keepdims=True))
duck=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); duck=1-.45*np.clip(duck/.04,0,1)
out=np.stack([v*1.0+.10*fftconvolve(v+.4*fx,ir[k])[:N]+mus*duck*.55+fx*.62+hum for k in(0,1)],1)
out[-900:]*=np.linspace(1,0,900)[:,None]; out=np.tanh(out/np.abs(out).max()*1.5)/np.tanh(1.5)*.9; sf.write('mix_raw.wav',out,SR)

for k,x in (('voix',v),('musique',mus*duck*.55),('bruitages',fx*.62)):
    print(k,[round(float(20*np.log10(np.sqrt(np.mean(x[int(a*SR):int(b*SR)]**2))+1e-6)),1) for a,b in ((.1,1.85),(2,3.9),(4.2,6),(6.2,8.2),(8.5,9),(9,10))])
