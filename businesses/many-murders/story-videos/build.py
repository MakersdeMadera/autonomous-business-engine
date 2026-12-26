import subprocess,sys,numpy as np,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from voice import load,speech,SR
W,H,F=1920,1080,25; XF=.5; LEAD=2.4; CARD=4.6
FT=lambda n,s:ImageFont.truetype(f'fonts/{n}.ttf',s)
IV=(236,226,205)
# shots: (clip, source time of narration cue where it starts, src in, src out or None, zoom/overlay)
S={
('en',1):dict(rng=(1.0,38.5),long={30.1:1.9},act=('ACT ONE','The Clock in the Hall'),shots=[
 ('11',None,0,5.2),('12',9.2,0,4.2),('13',17.1,0,5.2),('14',26.0,0,5.2),('15',32.1,0,5.2),('12',34.8,3.0,5.2)]),
('es',1):dict(rng=(1.0,52.0),long={40.5:1.9},act=('PRIMER ACTO','El reloj del vestíbulo'),shots=[
 ('11',None,0,5.2),('12',15.3,0,4.2),('13',26.1,0,5.2),('14',36.2,0,5.2),('15',43.4,0,5.2),('12',47.1,3.0,5.2)]),
('en',2):dict(rng=(38.5,73.6),long={},act=('ACT TWO','A Novel from London'),shots=[
 ('21',None,0,5.2),('22',45.4,0,5.2),('23',53.0,0,4.4),('N',56.0,0,5.2),('24',63.1,0,5.2),('25',70.2,0,5.2)],
 notes=[(57.7,'No reflection'),(59.2,'Fears garlic'),(60.8,'Sleeps in native soil')]),
('es',2):dict(rng=(52.0,107.2),long={},act=('SEGUNDO ACTO','Una novela de Londres'),shots=[
 ('21',None,0,5.2),('22',61.7,0,5.2),('23',73.0,0,4.4),('N',77.0,0,5.2),('24',89.7,0,5.2),('25',101.6,0,5.2)],
 notes=[(80.1,'No se refleja'),(82.8,'Teme al ajo'),(84.9,'Duerme sobre su tierra natal')]),
('en',3):dict(rng=(73.6,109),long={},act=('ACT THREE','One Hour to Dawn'),shots=[
 ('21',None,0,4),('23',76.6,1,4),('14',79.8,2.4,5.2),('25',83.0,1,3.6),('32',85.2,0,5.2),('32z',89.7,4.2,5.2),('33',95.4,0,5.2),('34',99.3,1.0,5.2),('35',103.7,0,5.2)],ring=(90.9,'H. & V.','Paris  1894')),
('es',3):dict(rng=(107.2,163.1),long={},act=('TERCER ACTO','Una hora para el amanecer'),shots=[
 ('21',None,0,4),('23',111.7,1,4),('14',115.3,2.4,5.2),('25',119.8,1,3.6),('32',124.1,0,5.2),('32z',129.6,4.2,5.2),('33',138.9,0,5.2),('34',146.4,1.0,5.2),('35',154.3,0,5.2)],ring=(131.2,'H. y V.','París  1894')),
}
GAME={'en':'The Last Heartbeat','es':'El último latido'}
AI={'en':'Made with AI','es':'Hecho con IA'}
SRC={'en':'en.mp3','es':'es.wav'}; CAP={'en':.85,'es':.62}; TEMPO={'en':1.0,'es':1.07}
def run(c): 
    r=subprocess.run(c,capture_output=True,text=True)
    if r.returncode: print(r.stderr[-3000:]); raise SystemExit(1)
def voice(lang,rng,long):
    x=load(SRC[lang]); a,b=rng; segs=[]
    for s,e in speech(x):
        s2,e2=max(s,a),min(e,b)
        if e2-s2>.08: segs.append((s2,e2))
    # tighten segment edges after split
    out=[];t=0;m=[];pad=.05
    for i,(s,e) in enumerate(segs):
        if i:
            g=min(s-segs[i-1][1],CAP[lang])
            for k,v in long.items():
                if abs(k-s)<.4: g=v
            z=int(max(0,g-2*pad)*SR); out.append(np.zeros(z,np.float32)); t+=z/SR
        c=x[max(0,int((s-pad)*SR)):int((e+pad)*SR)].copy(); f=int(.03*SR); c[:f]*=np.linspace(0,1,f); c[-f:]*=np.linspace(1,0,f)
        m.append((s-pad,e+pad,t)); out.append(c); t+=len(c)/SR
    y=np.concatenate(out)
    k=TEMPO[lang]
    def mp(q):
        for s,e,o in m:
            if q<s: return o/k
            if q<=e: return (o+q-s)/k
        return t/k
    return y,mp,t/k
def png_text(path,items):
    im=Image.new('RGBA',(W,H),(0,0,0,0))
    for txt,font,size,y,col,track,shadow in items:
        f=FT(font,size); ws=[f.getlength(c)+track for c in txt] if track else None
        w=sum(ws)-track if track else f.getlength(txt); x=(W-w)/2
        def put(d,col):
            if track:
                xx=x
                for c,q in zip(txt,ws): d.text((xx,y),c,font=f,fill=col); xx+=q
            else: d.text((x,y),txt,font=f,fill=col)
        if shadow:
            sh=Image.new('RGBA',(W,H),(0,0,0,0)); put(ImageDraw.Draw(sh),(0,0,0,230)); sh=sh.filter(ImageFilter.GaussianBlur(14)); im=Image.alpha_composite(im,sh); im=Image.alpha_composite(im,sh)
        l=Image.new('RGBA',(W,H),(0,0,0,0)); put(ImageDraw.Draw(l),col+(255,)); im=Image.alpha_composite(im,l)
    im.save(path)
def note(path,txt,y,dx):
    f=FT('aurore',190 if len(txt)<24 else 146); w=f.getlength(txt)
    l=Image.new('L',(W,H),0); ImageDraw.Draw(l).text(((W-w)/2+dx,y),txt,font=f,fill=255)
    l=l.rotate(4,resample=Image.BICUBIC,center=(W/2,H/2))
    g=np.random.default_rng(3).normal(.86,.16,(H,W)).clip(.35,1); a=(np.asarray(l)*g).astype(np.uint8)
    im=Image.new('RGBA',(W,H),(38,32,30,0)); im.putalpha(Image.fromarray(a)); im.save(path)
def main(lang,n):
    d=f'w/{lang}{n}'; os.makedirs(d,exist_ok=True); c=S[(lang,n)]
    y,mp,vd=voice(lang,c['rng'],c['long']); y.tofile(d+'/v.raw')
    T=lambda q:LEAD+mp(q); vend=LEAD+vd
    st=[0]+[T(s[1])-XF/2 for s in c['shots'][1:]]
    cardat=vend+1.0; total=cardat+CARD
    ends=st[1:]+[cardat]
    print(lang,n,'voice',round(vd,1),'total',round(total,1),[(s[0],round(a,1),round((b-a+XF)/(s[3]-s[2]),2)) for s,a,b in zip(c['shots'],st,ends)])
    if '-n' in sys.argv: return
    procs=[]
    for i,(s,a,b) in enumerate(zip(c['shots'],st,ends)):
        name,_,i0,i1=s; D=b-a+XF; src={'N':'23','32z':'32'}.get(name,name); k=D/(i1-i0); pts=f'setpts=(PTS-STARTPTS)*{k:.4f}'
        if name=='14' and n==1:   # wake exactly as the narrator says it is running
            wake=1.62; tw=T(29.9 if lang=='en' else 40.2)-.9-a; r1=tw/wake; r2=(D-tw)/(5.2-wake)
            pts=f"setpts='(if(lt(T,{wake}),T*{r1:.4f},{tw:.3f}+(T-{wake})*{r2:.4f}))/TB'"
        vf=f'{pts},fps={F},'
        if name=='N': vf+=f"crop=760:428:1130:560,scale={W}:{H}:flags=bicubic,gblur=sigma=22,eq=brightness=0.17:contrast=1.15:saturation=1.25,colorbalance=rm=.06:bm=-.06,vignette=PI/8,"
        if name=='32z': vf+=f"crop=1000:562:588:380,scale={W}:{H}:flags=lanczos,eq=brightness=-0.03,"
        vf+=f'tpad=stop_mode=clone:stop_duration=2,trim=duration={D:.3f},setsar=1,format=yuv420p'
        ov=[]
        if n==1 and i==0:
            png_text(d+'/t.png',[(GAME[lang],'caslon',150,430,IV,0,1)]); ov=[(d+'/t.png',.7,3.0+LEAD*.2,None)]
        if name=='N':
            for j,(q,txt) in enumerate(c['notes']): note(f'{d}/n{j}.png',txt,150+j*265,[-150,120,0][j]); ov.append((f'{d}/n{j}.png',T(q)-a,None,1.0))
        if name=='32z':
            q,t1,t2=c['ring']; png_text(d+'/r.png',[(t1,'caslon',170,130,(240,205,140),6,1),(t2,'caslon',92,340,(240,205,140),6,1)]); ov=[(d+'/r.png',T(q)-a-.2,None,None)]
        cmd=['ffmpeg','-v','error','-y','-threads','2','-ss',str(i0),'-t',str(i1-i0),'-i',f's50/{src}.mp4']; fc=f'[0:v]{vf}[b0]'
        for j,(p,t0,t1,wipe) in enumerate(ov):
            cmd+=['-loop','1','-framerate','25','-t',f'{D:.2f}','-i',p]
            o=f'[{j+1}:v]format=rgba,'
            if wipe: o+=f"geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='alpha(X,Y)*clip(((T-{t0:.2f})/{wipe}*(W+300)-X)/300,0,1)'" 
            else:
                o+=f'fade=in:st={t0:.2f}:d=0.9:alpha=1'
                if t1: o+=f',fade=out:st={t1:.2f}:d=0.8:alpha=1'
            fc+=f';{o}[o{j}];[b{j}][o{j}]overlay=format=auto,format=yuv420p[b{j+1}]'
        cmd+=['-filter_complex',fc,'-map',f'[b{len(ov)}]','-t',f'{D:.3f}','-r','25','-c:v','libx264','-preset','veryfast','-crf','15',f'{d}/{i}.mp4']
        if not (os.path.exists(f'{d}/{i}.mp4') and '-c' in sys.argv): run(cmd)
    # card
    png_text(d+'/c.png',[(c['act'][0],'caslont',38,392,IV,12,0),(c['act'][1],'caslon',132,460,IV,0,0),(GAME[lang],'caslonit',46,668,IV,0,0),(AI[lang],'caslont',24,1010,(140,132,118),0,0)])
    im=Image.new('RGB',(W,H),(9,7,7)); o=Image.open(d+'/c.png'); im.paste(o,(0,0),o); im.save(d+'/card.png')
    run(['ffmpeg','-v','error','-y','-loop','1','-framerate','25','-t',str(CARD+XF),'-i',d+'/card.png','-vf','format=yuv420p','-r','25','-c:v','libx264','-crf','15',d+'/card.mp4'])
    k=len(c['shots']); inp=[]; 
    for i in range(k): inp+=['-i',f'{d}/{i}.mp4']
    inp+=['-i',d+'/card.mp4']; fc='';prev='0:v'
    for i in range(1,k+1):
        off=(st+[cardat])[i]; fc+=f'[{prev}][{i}:v]xfade=transition=fade:duration={XF}:offset={off:.3f}[x{i}];'; prev=f'x{i}'
    fc+=f'[{prev}]fade=in:d=1,fade=out:st={total-1:.2f}:d=1,noise=alls=3:allf=t,format=yuv420p[v];'
    # audio: ambience per shot from clip sound
    na=k+1; am=[]
    for i,(s,a,b) in enumerate(zip(c['shots'],st,ends)):
        name,_,i0,i1=s; src={'N':'23','32z':None}.get(name,name)
        if src is None: src='32'; i0=3.8
        D=b-a+XF
        g=float(os.environ.get('G'+src,GAIN[src]))
        ss=i0
        inp+=['-stream_loop','3','-i',f'clips/{src}.wav']
        dl=int(a*1000); 
        if name=='14' and n==1:
            w0=T(29.9 if lang=='en' else 40.2)-.9-a
            fc+=f'[{na}:a]atrim={1.62}:{1.62+D-w0},asetpts=PTS-STARTPTS,afade=in:d=0.1,volume={g}dB,afade=out:st={max(0,D-w0-.6):.2f}:d=0.6,adelay={int((a+w0)*1000)}:all=1[a{i}];'
        elif name=='32':
            r=D/(i1-i0); fc+=f'[{na}:a]atrim=0:{i1},atempo={max(.5,1/r):.4f},volume={g}dB,afade=out:st={max(0,D-.6):.2f}:d=0.6,adelay={dl}:all=1[a{i}];'
        else:
            tp='atempo=1.35,' if (n==3 and name in('14','21')) else ''
            fc+=f'[{na}:a]atrim=start={ss},asetpts=PTS-STARTPTS,{tp}atrim=0:{D:.2f},afade=in:d=0.5,volume={g}dB,afade=out:st={max(0,D-.6):.2f}:d=0.6,adelay={dl}:all=1[a{i}];'
        am.append(f'[a{i}]'); na+=1
    inp+=['-f','f32le','-ar',str(SR),'-ac','1','-i',d+'/v.raw']; vi=na
    inp+=['-i','music.mp3','-i','music.mp3']; mi=na+1
    vg={'en':3.2,'es':-.4}[lang]
    fc+=f"[{vi}:a]atempo={TEMPO[lang]},highpass=f=70,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=120,volume={vg}dB,adelay={int(LEAD*1000)}:all=1,apad=whole_dur={total:.2f},pan=stereo|c0=c0|c1=c0,asplit[vo][sc];"
    duck=''
    if n==1:
        w=T(29.9 if lang=='en' else 40.2); duck=f",volume='1-0.9*min(clip((t-{w-2.0:.2f})/0.6,0,1),clip(({w+1.6:.2f}-t)/1.5,0,1))':eval=frame"
    fc+=f"[{mi}:a]atrim=0:38,asetpts=PTS-STARTPTS[m1];[{mi+1}:a]atrim=6:42,asetpts=PTS-STARTPTS[m2];[m1][m2]acrossfade=d=5,atrim=0:{total:.2f},volume=-5dB,afade=in:d=1.5,afade=out:st={total-3:.2f}:d=3{duck}[mm];[mm][sc]sidechaincompress=threshold=0.03:ratio=5:attack=60:release=700[mu];"
    fc+=''.join(am)+f"amix=inputs={k}:normalize=0:duration=longest,apad=whole_dur={total:.2f}[amb];[vo][mu][amb]amix=inputs=3:normalize=0:duration=longest,atrim=0:{total:.2f},loudnorm=I=-16:TP=-1.5:LRA=12,aresample=48000[a]"
    out=f'out/{lang}{n}.mp4'
    run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',fc,'-map','[v]','-map','[a]','-t',f'{total:.2f}','-c:v','libx264','-preset','medium','-crf','20','-c:a','aac','-b:a','192k','-movflags','+faststart',out])
GAIN={}
for l in open('gain.txt'): a,b=l.split(); GAIN[a]=float(b)
if __name__=='__main__': os.makedirs('out',exist_ok=True); main(sys.argv[1],int(sys.argv[2]))
