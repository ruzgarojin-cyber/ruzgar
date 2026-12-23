import sys, os, math, json, random, subprocess, numpy as np, skia, soundfile as sf
sys.path.insert(0,'/home/claude/ruzgar'); sys.path.insert(0,'.'); os.environ['KOKORO_DIR']='/tmp/kmodel'
from autopilot import audio
from kit import *
import cast, scenes
FPS=30; SR=audio.SR
LINES=json.load(open('lines.json')); N=len(LINES)
SAMP=skia.SamplingOptions(skia.FilterMode.kLinear)
def surf_img(w,h,fn):
    s=skia.Surface(int(w),int(h)); c=s.getCanvas(); c.clear(skia.Color(0,0,0,0)); fn(c); return s.makeImageSnapshot()
PUP={}
def person_img(who,expr,arms,lower,s):
    k=('p',who,expr,arms,lower,s)
    if k not in PUP:
        S=s*cast.LOOK[who]['h']
        def f(c): c.translate(360*S,700*S); c.scale(S,S); cast.person(c,who,expr,arms,lower)
        PUP[k]=(surf_img(720*S,760*S,f),360*S,700*S)
    return PUP[k]
def dog_img(pose,expr,s):
    k=('d',pose,expr,s)
    if k not in PUP:
        def f(c): c.translate(360*s,420*s); c.scale(s,s); cast.dog(c,pose,expr)
        PUP[k]=(surf_img(740*s,480*s,f),360*s,420*s)
    return PUP[k]
built={}
def build(i):
    if i not in built:
        if len(built)>2: built.clear(); PUP.clear()
        d=scenes.ALL[i]()
        cache={n:surf_img(W+2*M,H+2*M,lambda c,fn=it[2]:(c.translate(M,M),fn(c))) for n,it in enumerate(d['items']) if it[0]=='L'}
        built[i]=(d,cache)
    return built[i]
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def puppet(c,it,t,u):
    if it[0]=='P': _,d,who,expr,arms,x,y,s,k=it
    else: _,d,pose,expr,x,y,s,k=it
    an=k.get('anim'); mv=k.get('move',(0,0)); e=ease(u/.8); x+=mv[0]+(mv[1]-mv[0])*e; moving=e<1 and mv!=(0,0)
    rot=k.get('rot',0); sy=1
    if an=='breathe': sy=1+.012*math.sin(t*2.2+x)
    elif an in('walk','trot') and moving: y-=abs(math.sin(t*7))*16; rot+=math.sin(t*7)*3.5
    elif an=='gallop' and moving: y-=abs(math.sin(t*9))*60; rot+=math.sin(t*9)*5; pose=('run','run2')[int(t*9)%2]
    elif an=='tug': rot+=math.sin(t*7)*5; x+=math.sin(t*7)*14
    elif an=='hop': y-=abs(math.sin(t*4))*26
    elif an=='knock' and u<.4: rot+=max(0,math.sin(t*12))*3
    elif an=='shake': x+=math.sin(t*23)*5; y-=abs(math.sin(t*6))*10
    elif an=='headshake': rot+=math.sin(t*3.2+x)*4
    elif an=='shiver': x+=math.sin(t*31)*3.5
    img,ox,oy=person_img(who,expr,arms,k.get('lower',True),s) if it[0]=='P' else dog_img(pose,expr,s)
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(-1 if k.get('flip') else 1,sy); c.drawImage(img,-ox,-oy,SAMP); c.restore()
def draw_scene(c,i,t,u):
    d,cache=build(i); z0,x0,y0,z1,x1,y1=d['cam']; e=ease(u)*.85+u*.15
    z=z0+(z1-z0)*e; fx=x0+(x1-x0)*e; fy=y0+(y1-y0)*e
    for n,it in enumerate(d['items']):
        dp=it[1]; zz=1+(z-1)*min(dp,1.15); cx=960+(fx-960)*dp; cy=540+(fy-540)*dp
        c.save(); c.translate(960,540); c.scale(zz,zz); c.translate(-cx,-cy)
        if it[0]=='L': c.drawImage(cache[n],-M,-M,SAMP)
        elif it[0]=='F': it[2](c,t,u)
        else: puppet(c,it,t,u)
        c.restore()
def grain_vignette():
    rng=np.random.default_rng(2)
    a=np.zeros((H,W,4),np.uint8); n=rng.normal(0,1,(H,W))
    a[...,:3]=np.where(n>0,255,0)[...,None]; a[...,3]=np.clip(np.abs(n)*9,0,28)
    a[...,:3]=(a[...,:3].astype(np.uint16)*a[...,3:]//255).astype(np.uint8)
    g=skia.Image.fromarray(a,colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType)
    def f(c):
        c.drawImage(g,0,0)
        p=skia.Paint(Shader=skia.GradientShader.MakeRadial((960,540),1200,[C('000000',0),C('000000',0),C('0a0518',.55)],[0,.55,1])); c.drawPaint(p)
    return surf_img(W,H,f)
def caption(c,s):
    f=skia.Font(skia.Typeface('Crimson Text',skia.FontStyle.Bold()),54); words=s.split(); ls=[[]]
    for w in words:
        if ls[-1] and f.measureText(' '.join(ls[-1]+[w]))>1540: ls.append([])
        ls[-1].append(w)
    ls=[' '.join(l) for l in ls]; wd=max(map(f.measureText,ls))+90; hh=len(ls)*62+30
    box(c,960-wd/2,30,wd,hh,'fbf3df',10,3,len(s))
    for i,l in enumerate(ls): c.drawString(l,960-f.measureText(l)/2,88+i*62,f,P('2a1f2d'))
class Show:
    def __init__(s,seg,dur):
        s.seg=seg; s.dur=dur
        s.starts=[min(x['start'] for x in seg if x['scene']==i)-.3 for i in range(N)]; s.starts[0]=0; s.ends=s.starts[1:]+[dur]
        s.over=grain_vignette(); s.prev={}
        s.surf=skia.Surface(W,H)
    def last(s,i):
        if i not in s.prev:
            s.prev.clear(); s.prev[i]=surf_img(W,H,lambda c:draw_scene(c,i,s.ends[i],1.0))
        return s.prev[i]
    def frame(s,T):
        i=max(k for k in range(N) if s.starts[k]<=T); c=s.surf.getCanvas(); a=T-s.starts[i]; u=a/(s.ends[i]-s.starts[i])
        c.clear(C('121033'))
        ch=i in scenes.CHAPTERS
        if i>0 and not ch and a<.45:
            old=s.last(i-1); c.drawImage(old,0,0)
            x=(1-ease(a/.45))*(W+80)
            c.save(); c.translate(x,0)
            edge=torn([(0,-20),(W+100,-20),(W+100,H+20),(0,H+20)],9,30,i)
            c.drawPath(edge,P('0a0714',.45,blur=24)); c.clipPath(edge,True); draw_scene(c,i,T,u); c.restore()
        else: draw_scene(c,i,T,u)
        c.drawImage(s.over,0,0)
        for x in s.seg:
            if x['start']-.05<=T<x['end']+.15: caption(c,x['text']); break
        if ch and a<2.6:
            name=scenes.CHAPTERS[i]; k=ease(a/.4)*(1-ease((a-2.1)/.5)); f=font(46,italic=True); w=f.measureText(name)+80
            c.save(); c.translate(-w-80+(w+140)*k,940); box(c,0,0,w,88,'2a1f3d',14,3,i); text(c,name,w/2,60,46,'ffd98a',italic=True); c.restore()
        if T<.8: c.drawRect(skia.Rect.MakeWH(W,H),P('000000',1-T/.8))
        if T>s.dur-1.5: c.drawRect(skia.Rect.MakeWH(W,H),P('000000',min(1,(T-s.dur+1.5)/1.3)))
        return s.surf.makeImageSnapshot()
def soundtrack():
    story=dict(scenes=[dict(lines=l) for l in LINES])
    v,seg=audio.voice(story,'bm_george',.9); n=len(v); dur=n/SR
    st=[min(x['start'] for x in seg if x['scene']==i)-.3 for i in range(N)]; st[0]=0; en=st[1:]+[dur]
    marks=sorted(scenes.CHAPTERS); moods=['warm','playful','mystery','mystery','mystery','warm','warm']
    out=np.zeros(n,np.float32)
    for k,m in enumerate(marks):
        a=int(st[m]*SR); b=int(st[marks[k+1]]*SR) if k+1<len(marks) else n
        out[a:b]=audio.mix(v[a:b],moods[k])
    rng=np.random.default_rng(7)
    def smooth(x,w): return np.convolve(x,np.ones(w)/w,'same')
    for i in range(N):
        amb=scenes.ALL[i]()['amb']; a=int(st[i]*SR); b=min(n,int(en[i]*SR)); m=b-a; tt=np.arange(m)/SR
        x=np.zeros(m); env=np.minimum(1,np.minimum(tt/.6,(m/SR-tt)/.6)).clip(0)
        if amb=='wind': x=smooth(rng.standard_normal(m),40)*(.6+.4*np.sin(tt*1.3+i))*.09
        elif amb=='sea': x=smooth(rng.standard_normal(m),18)*(.5+.5*np.sin(tt*1.1))**2*.09
        elif amb=='rain': r=rng.standard_normal(m); x=(r-smooth(r,8))*.02
        elif amb=='bus': x=(np.sin(2*np.pi*55*tt)+.5*np.sin(2*np.pi*82*tt))*(.8+.2*np.sin(tt*31))*.014+smooth(rng.standard_normal(m),90)*.08
        elif amb in('ticks','birds','chime'):
            def add(at,f,dec,amp,sweep=0,ln=.5):
                j=int(at*SR); L_=min(int(ln*SR),m-j)
                if L_>0: q=np.arange(L_)/SR; x[j:j+L_]+=np.sin(2*np.pi*(f*q+sweep*q*q))*np.exp(-dec*q)*amp
            if amb=='ticks':
                for k in range(int(m/SR)): add(k+.2,1900 if k%2 else 1500,90,.05,0,.08)
            elif amb=='birds':
                for k in range(int(m/SR/1.7)+1):
                    for r_ in range(3): add(k*1.7+.3+r_*.11+(k%3)*.2,2600+300*(k%3),38,.025,4000,.09)
            else:
                for k,f in enumerate((784,988,1175,1568)): add(.1+k*.16,f,2.2,.045,0,2.0)
        out[a:b]+=(x*env).astype(np.float32)
        if i>0:
            L_=int(.45*SR); j=max(0,a); L_=min(L_,n-j); q=np.arange(L_)/SR
            out[j:j+L_]+=(smooth(rng.standard_normal(L_),6)*np.sin(np.pi*q/.45)**2*.05).astype(np.float32)
    out/=max(1,np.abs(out).max()/.95)
    sf.write('mix.wav',out,SR); json.dump(dict(seg=seg,dur=dur),open('timing.json','w'))
    return seg,dur
def video(seg,dur,a,b,name):
    show=Show(seg,dur)
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','23','-pix_fmt','yuv420p',name],stdin=subprocess.PIPE)
    for n in range(a,b):
        p.stdin.write(show.frame(n/FPS).tobytes())
        if n%600==0: print(name,n,b,flush=True)
    p.stdin.close(); assert p.wait()==0; print('PARTDONE',name,flush=True)
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='audio': seg,dur=soundtrack(); print('dur',dur)
    else:
        t=json.load(open('timing.json')); seg,dur=t['seg'],t['dur']; total=int(dur*FPS)
        if mode=='sheet':
            show=Show(seg,dur)
            for page,rng_ in enumerate((range(0,21),range(21,41))):
                sh=skia.Surface(1920,2520); cc=sh.getCanvas(); cc.clear(C('ffffff'))
                for j,i in enumerate(rng_):
                    im=show.frame(show.starts[i]+(show.ends[i]-show.starts[i])*.75)
                    cc.drawImageRect(im,skia.Rect.MakeXYWH((j%3)*640,(j//3)*360,636,356),SAMP)
                sh.makeImageSnapshot().save(f'sheet{page}.png',skia.kPNG); print('sheet',page,flush=True)
        else:
            k=int(mode); h=total//2; video(seg,dur,0 if k==0 else h,h if k==0 else total,f'part{k}.mp4')
