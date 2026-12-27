"""Usage: vs_decode.py result.txt out.wav - saves a VoiceStudio result as WAV"""
import json,re,sys,base64
s=open(sys.argv[1]).read();o=json.loads(s)
def walk(x):
    if isinstance(x,str):
        if len(x)>20000 and not x.lstrip().startswith(('{','[')): return x
        if x.lstrip().startswith(('{','[')):
            try: return walk(json.loads(x))
            except ValueError: return None
    for v in (x.values() if isinstance(x,dict) else x if isinstance(x,list) else []):
        r=walk(v)
        if r: return r
b=walk(o);open(sys.argv[2],'wb').write(base64.b64decode(b.split(',')[-1]))
