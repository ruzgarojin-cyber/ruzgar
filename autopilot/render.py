"""Data-driven 1080x1920 renderer: any validated story JSON -> MP4."""
import math, subprocess, tempfile, os, skia, soundfile as sf
W, H, FPS, GROUND = 1080, 1920, 30, 1330
def C(h,a=1): return skia.Color(int(h[0:2],16),int(h[2:4],16),int(h[4:6],16),int(255*a))
def P(h,a=1,stroke=0):
    p=skia.Paint(AntiAlias=True,Color=C(h,a))
    if stroke: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke); p.setStrokeCap(skia.Paint.kRound_Cap)
    return p
def rr(c,x,y,w,h,r,col,a=1): c.drawRoundRect(skia.Rect.MakeXYWH(x,y,w,h),r,r,P(col,a))
def circ(c,x,y,r,col,a=1): c.drawCircle(x,y,r,P(col,a))
def oval(c,l,t,r,b,col,a=1): c.drawOval(skia.Rect.MakeLTRB(l,t,r,b),P(col,a))
def line(c,x1,y1,x2,y2,col,w,a=1): c.drawLine(x1,y1,x2,y2,P(col,a,w))
def poly(c,pts,col,a=1):
    p=skia.Path(); p.addPoly([skia.Point(*q) for q in pts],True); c.drawPath(p,P(col,a))
def rect(c,t,b,col): c.drawRect(skia.Rect.MakeLTRB(-100,t,W+100,b),P(col))
def sky(c,top,bot):
    c.drawRect(skia.Rect.MakeLTRB(-100,-100,W+100,H+100),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,1300)],[C(top),C(bot)])))
def tree(c,x,y,s=1,col='3f7d4a'):
    rr(c,x-18*s,y-190*s,36*s,200*s,10,'6d4626')
    for dx,dy,r in [(0,-260,110),(-70,-200,80),(70,-200,80)]: circ(c,x+dx*s,y+dy*s,r*s,col)
def background(c,bg,t):
    if bg=='room':
        sky(c,'f3d9b1','e8c49a'); rr(c,110,480,340,380,20,'8a5a3c'); rr(c,132,502,296,336,10,'9fd3ea')
        line(c,280,502,280,838,'8a5a3c',14); rr(c,660,560,300,26,8,'8a5a3c'); rr(c,700,470,60,92,8,'7a5ea8'); rr(c,790,490,110,72,30,'c8553d')
        rect(c,GROUND-90,H+100,'a9713f')
        for y in range(GROUND-20,H,110): line(c,-100,y,W+100,y,'8f5d33',6)
        return
    night = bg in ('village_night','city_night','forest')
    if night:
        sky(c,'141b3c','3b4a75'); circ(c,850,330,70,'f4f1d0')
        for k in range(45): circ(c,(k*263)%W,(k*151)%900,3+2*abs(math.sin(t*2+k)),'ffffff',.7)
    else:
        sky(c,*(('5b5f97','f7b267') if bg=='village_dusk' else ('7ec8e3','fde9c4')))
        circ(c,860,320,80,'ffd66b')
        for i,(x,y) in enumerate([(120,300),(560,190),(940,540)]):
            x=(x+t*16*(1+i*.3))%1300-110
            for dx,dy,r in [(-60,10,45),(0,-10,62),(65,12,42)]: circ(c,x+dx,y+dy,r,'ffffff',.75)
    ground = {'forest':'23402f','village_night':'2e4a43','city_night':'2a2f45','village_dusk':'6d8f6a'}.get(bg,'8fbf7f')
    if bg.startswith('village'):
        for x,y,w,h,col,roof in [(40,960,230,220,'f2d9b1','b4533c'),(800,930,250,260,'e9c6a0','7d4a3a'),(330,1030,170,160,'f6e3c2','a8503f')]:
            rr(c,x,y,w,h,8,'7d7590' if night else col); poly(c,[(x-25,y+5),(x+w/2,y-120),(x+w+25,y+5)],roof)
            rr(c,x+w*.18,y+50,55,65,8,'ffd66b' if night else '6d8fa3')
    elif bg=='forest':
        for k,x in enumerate(range(20,1120,150)): tree(c,x,1200+(k%2)*60,1.3,'1d3b30')
    elif bg=='city_night':
        for k,x in enumerate(range(-20,1100,190)):
            h=420+(k*137)%380; rr(c,x,1200-h,165,h,8,'20263f')
            for yy in range(1230-h,1160,90):
                for xx in (x+28,x+100): rr(c,xx,yy,36,46,4,'ffd66b' if (xx+yy)%3 else '39425f')
    else:
        circ(c,200,1700,640,'a9d18e'); tree(c,120,1180,1.1); tree(c,960,1200,.9)
    rect(c,1180,H+100,ground); rect(c,1400,1490,'6d6f78' if bg.startswith(('village','city')) else ground)
def person(c,t,look,action,moving):
    shirt,hair,s={'old_man':('556b5d','e8e8e8',1),'old_woman':('7a5ea8','d9d9d9',.95),'adult':('3f7cac','5a3825',1),
                  'woman':('c8553d','2d2018',.97),'child':('d97b4a','c98a3d',.72)}[look]
    c.scale(s,s); skin='f0c29a'; sw=math.sin(t*9)*45 if moving else 0
    for sgn,off in [(-1,sw),(1,-sw)]:
        line(c,sgn*25,-130,sgn*28+off,-18,'34495e',38); rr(c,sgn*28+off-22,-24,58,24,12,'2b2b2b')
    line(c,-52,-245,-85-sw*.6,-150,shirt,32); circ(c,-85-sw*.6,-142,18,skin)
    if look in ('woman','old_woman'): poly(c,[(-55,-270),(55,-270),(95,-95),(-95,-95)],shirt)
    else: rr(c,-62,-280,124,170,42,shirt)
    hx,hy={'wave':(115+math.sin(t*9)*25,-360),'point':(165,-285),'angry':(105,-370)}.get(action,(85+sw*.6,-150))
    line(c,52,-245,hx,hy,shirt,32); circ(c,hx,hy,19,skin)
    if look in ('woman','old_woman'): circ(c,-20,-385,70,hair)
    circ(c,0,-345,76,skin)
    p=skia.Path(); p.addArc(skia.Rect.MakeLTRB(-80,-428,80,-268),180,190); p.quadTo(0,-385,-80,-348); c.drawPath(p,P(hair))
    for ex in (8,48):
        circ(c,ex,-355,9,'22303c')
        if look.startswith('old'): c.drawCircle(ex,-355,21,P('6b7785',1,5))
    if look=='old_man':
        for dx,dy,r in [(-30,-305,28),(5,-290,36),(40,-305,28)]: circ(c,dx,dy,r,'eeeeee')
    if action=='angry':
        line(c,-6,-385,22,-374,'22303c',7); line(c,62,-385,36,-374,'22303c',7); oval(c,14,-330,44,-300,'7a2e2e')
    elif look!='old_man':
        m=skia.Path(); m.addArc(skia.Rect.MakeLTRB(6,-345,52,-305),20,140); c.drawPath(m,P('7a3b2e',1,7))
def animal(c,t,kind,moving):
    body,head,dark={'raccoon':('8a8f99','a5aab3','333844'),'dog':('c98a3d','d9a15b','6d4626'),'cat':('e59a45','efae60','8a4b20')}[kind]
    bob=math.sin(t*5)*4
    for k in range(5): circ(c,-105-k*24,-95-k*(20 if kind!='dog' else 34),34-k*3,dark if kind=='raccoon' and k%2 else body)
    for x in (-60,45):
        off=math.sin(t*10+x)*22 if moving else 0; line(c,x,-70,x+off,-12,dark,40)
    oval(c,-115,-185,95,-40,body)
    hy=-215+bob
    if kind=='dog':
        oval(c,-20,hy-60,40,hy+55,dark); oval(c,140,hy-60,200,hy+55,dark)
    else:
        for x in (25,155): poly(c,[(x-38,hy-45),(x,hy-130),(x+38,hy-45)],dark)
    circ(c,90,hy,88,head)
    if kind=='raccoon': oval(c,22,hy-32,92,hy+22,dark); oval(c,90,hy-32,160,hy+22,dark)
    for ex in (60,122):
        circ(c,ex,hy-6,17,'ffffff'); circ(c,ex+3,hy-4,11,'161a22'); circ(c,ex+7,hy-9,4,'ffffff')
    oval(c,76,hy+22,108,hy+46,'161a22')
def prop(c,p,t,x):
    k=p['type']; y=GROUND
    if k=='tree': tree(c,x,y,1.2)
    elif k=='lamp':
        for i in range(5): circ(c,x,y-520,70+i*38,'ffd66b',.09)
        rr(c,x-110,y-640,220,250,20,'5a4638'); rr(c,x-92,y-622,184,214,10,'ffdf8a')
        rr(c,x-32,y-470,64,45,12,'8a5a3c'); oval(c,x-20,y-550+math.sin(t*13)*4,x+20,y-470,'f28c28')
    elif k=='jar':
        rr(c,x-90,y-240,180,230,45,'d8f1f7',.85); rr(c,x-70,y-270,140,45,14,'c8553d')
        for i in range(7):
            cx,cy=x-45+(i%3)*45,y-55-(i//3)*55; circ(c,cx,cy,30,'c98a3d'); circ(c,cx-8,cy-5,6,'5a3825'); circ(c,cx+9,cy+8,6,'5a3825')
    elif k=='clock':
        cy=y-560; rr(c,x-16,cy,32,560,10,'3c4a57'); circ(c,x,cy,165,'2f3b46'); circ(c,x,cy,145,'fff8e7')
        h,m=map(int,p.get('time','8:00').split(':'))
        for val,L,wd in [((h%12+m/60)/12,70,16),(m/60,115,10)]:
            a=val*2*math.pi; line(c,x,cy,x+math.sin(a)*L,cy-math.cos(a)*L,'22303c',wd)
    elif k=='ladder':
        for d in (-60,60): line(c,x+d,y,x+d*.6,y-500,'a9713f',18)
        for i in range(1,8): line(c,x-55,y-i*65,x+55,y-i*65,'c08a53',14)
    elif k=='chair':
        line(c,x-60,y,x-60,y-230,'8a5a3c',20); line(c,x+60,y,x+60,y-100,'8a5a3c',20); rr(c,x-75,y-115,155,24,10,'a9713f')
    elif k=='bus':
        rr(c,x-250,y-220,500,260,45,'f2b134')
        for i in range(4): rr(c,x-222+i*115,y-185,95,95,16,'bfe3f0')
        for wx in (x-150,x+150): circ(c,wx,y+40,55,'252a33'); circ(c,wx,y+40,22,'cfd6dd')
    elif k=='snow':
        for i in range(90): circ(c,(i*197+math.sin(t+i)*40)%W,(i*233+t*(120+i%5*30))%H,4+i%4,'ffffff',.8)
def scene(c,sc,t,u):
    c.save(); z=1+.06*u; c.translate(540,1000); c.scale(z,z); c.translate(-540,-1000)
    background(c,sc['bg'],t)
    props=sc.get('props',[])
    for p in props:
        if p['type']!='snow': prop(c,p,t,p.get('x',.5)*W)
    for a in sc.get('actors',[]):
        act=a.get('action','idle'); x0=a.get('x',.5); x1=a.get('to_x',x0)
        e=min(1,u/.75); x=(x0+(x1-x0)*e*e*(3-2*e))*W; moving=act=='walk' and e<1
        y=GROUND+90-(abs(math.sin(t*4.5))*190 if act=='jump' else 0)
        c.save(); c.translate(x,y); oval(c,-95,-14,95,18,'000000',.18)
        if x1<x0: c.scale(-1,1)
        if a['type']=='person': c.scale(1.15,1.15); person(c,t,a.get('look','adult'),act,moving)
        else: c.scale(1.25,1.25); animal(c,t,a['type'],moving or act=='jump')
        c.restore()
    for p in props:
        if p['type']=='snow': prop(c,p,t,0)
    c.restore()
FONT=None
def font(size):
    return skia.Font(skia.Typeface('Inter',skia.FontStyle(900,5,skia.FontStyle.kUpright_Slant)),size)
def captions(c,seg,T):
    for n,s in enumerate(seg):
        nxt=seg[n+1]['start'] if n+1<len(seg) else 1e9
        if not s['start']-.05<=T<min(s['end']+.3,nxt-.05): continue
        f=font(70); words=s['text'].split(); lines=[[]]
        for w in words:
            if lines[-1] and f.measureText(' '.join(lines[-1]+[w]))>880: lines.append([])
            lines[-1].append(w)
        prog=(T-s['start'])/(s['end']-s['start'])*sum(len(w)+1 for w in words); acc=0
        for i,l in enumerate(lines):
            wd=[f.measureText(w) for w in l]; x=540-(sum(wd)+20*(len(l)-1))/2
            for w,ww in zip(l,wd):
                col='ffd23f' if acc<=prog<acc+len(w)+1 else 'ffffff'; acc+=len(w)+1
                o=P('14202b',1,14); o.setStrokeJoin(skia.Paint.kRound_Join)
                c.drawString(w,x,260+i*86,f,o); c.drawString(w,x,260+i*86,f,P(col)); x+=ww+20
def timeline(story,seg,dur):
    starts=[min(s['start'] for s in seg if s['scene']==i)-.3 for i in range(len(story['scenes']))]; starts[0]=0
    return starts, starts[1:]+[dur]
def render(story,seg,wav,out):
    dur=sf.info(wav).duration; starts,ends=timeline(story,seg,dur)
    surf=skia.Surface(W,H)
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',str(wav),
        '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-shortest','-movflags','+faststart',str(out)],stdin=subprocess.PIPE)
    for n in range(int(dur*FPS)):
        T=n/FPS; c=surf.getCanvas(); i=max(k for k in range(len(starts)) if starts[k]<=T)
        scene(c,story['scenes'][i],T,(T-starts[i])/(ends[i]-starts[i])); captions(c,seg,T)
        p.stdin.write(surf.makeImageSnapshot().tobytes())
    p.stdin.close()
    if p.wait()!=0: raise RuntimeError('ffmpeg failed')
    return dur
