# compress pauses, return processed narration + map from source time to output time
import subprocess,numpy as np,json,re,sys
SR=48000
def load(f):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def speech(x,th=-38,mind=0.35):
    n=480; e=np.array([np.sqrt((x[i:i+n]**2).mean()+1e-12) for i in range(0,len(x)-n,n)]); on=20*np.log10(e)>th
    segs=[];s=None;last=None
    for i,o in enumerate(on):
        if o:
            if s is None: s=i
            elif (i-last)*.01>mind: segs.append((s*.01,last*.01+.01)); s=i
            last=i
    segs.append((s*.01,last*.01+.01)); return segs
def cut(f,a,b,cap,long={}):
    """segments between a and b; pauses capped; long={srctime:pause} for a kept dramatic pause before speech starting there"""
    x=load(f); segs=[s for s in speech(x) if s[0]>=a-.05 and s[1]<=b+.15]
    out=[];t=0;m=[];pad=.06
    for i,(s,e) in enumerate(segs):
        if i:
            g=s-segs[i-1][1]; g=min(g,cap) if g<=1.0 or cap<g else g
            for k,v in long.items():
                if abs(k-s)<.4: g=v
            z=max(0,g-2*pad); out.append(np.zeros(int(z*SR),np.float32)); t+=int(z*SR)/SR
        c=x[int((s-pad)*SR):int((e+pad)*SR)].copy(); f_=int(.02*SR); c[:f_]*=np.linspace(0,1,f_); c[-f_:]*=np.linspace(1,0,f_)
        m.append((s-pad,t,len(c)/SR)); out.append(c); t+=len(c)/SR
    return np.concatenate(out),m
if __name__=='__main__':
    for f,parts in (('en.mp3',[(1.5,38.4),(38.6,76.1),(76.6,109)]),('es.wav',[(1.4,51.3),(52.7,106.8),(107.7,163)])):
        for p in parts:
            y,m=cut(f,*p,.7); print(f,p,round(len(y)/SR,1),[round(a+.06,1) for a,_,_ in m])
