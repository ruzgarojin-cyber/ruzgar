from kit import *
import cast
NIGHT=('121033','4a3b6e'); DUSK=('3b2f63','e07a5f'); DAY=('8fc7cf','f6e3c0'); RAIN=('4a566e','9aa3b0'); GREY=('6b6f85','c9c2c4'); DAWN=('6c5b8e','f4b39a')
def sky(p,stars=False,moon=None,sun=None):
    def f(c):
        fill(c,*p)
        if stars:
            r=random.Random(3)
            for _ in range(130): ell(c,r.uniform(-200,2100),r.uniform(-200,600),*(2*[r.uniform(1.5,3.5)]),'fdf3d0',0,r.uniform(.4,1))
        if moon: glow(c,*moon,230,'dfe4ff',.35); ell(c,*moon,70,70,'f6f1dc',12); ell(c,moon[0]+28,moon[1]-14,60,60,p[0],0,.92)
        if sun: glow(c,*sun,260,'ffdf8a',.5); ell(c,*sun,82,82,'ffd166',12)
    return f
def cloud(x,y,s,col='fff3e6',a=.9):
    def f(c):
        for dx,dy,rx,ry in [(-90,14,80,42),(0,-10,100,62),(94,16,76,40),(0,26,150,30)]: ell(c,x+dx*s,y+dy*s,rx*s,ry*s,col,6,a)
    return f
def hills(col,base,amp,seed,d=16):
    def f(c):
        r=random.Random(seed); pts=[(-M,H+M),(-M,base)]
        for x in range(-M,W+M+1,300): pts.append((x+150,base+r.uniform(-amp,amp)))
        pts+=[(W+M,base),(W+M,H+M)]; poly(c,pts,col,d,4,seed)
    return f
def house(c,x,y,w,h,col,roof,lit=True,lean=0,seed=1):
    poly(c,[(x,y),(x+w,y),(x+w+lean,y-h),(x+lean,y-h)],col,14,3,seed)
    poly(c,[(x-28+lean,y-h+8),(x+w/2+lean*1.4,y-h-w*.55),(x+w+28+lean,y-h+8)],roof,12,3,seed+1)
    box(c,x+w*.68+lean,y-h-w*.46,w*.12,w*.3,roof,6,2,seed)
    for i in range(2):
        wx=x+w*(.16+.46*i)+lean*.6; wy=y-h*.72
        box(c,wx,wy,w*.22,h*.24,'ffd166' if lit else '6f8aa0',5,2,seed+i); line(c,[(wx+w*.11,wy),(wx+w*.11,wy+h*.24)],roof,5)
    box(c,x+w*.4,y-h*.3,w*.2,h*.3,roof,4,2,seed)
def village(cols,roofs,base,seed,lit,s=1.0):
    def f(c):
        r=random.Random(seed); x=-200
        while x<W+200:
            w=r.uniform(150,250)*s; house(c,x,base+r.uniform(-20,20),w,r.uniform(170,300)*s,r.choice(cols),r.choice(roofs),lit,r.uniform(-14,14),r.randint(1,999)); x+=w+r.uniform(30,130)
    return f
def lamp(c,x,y,s=1):
    box(c,x-48*s,y+62*s,96*s,24*s,'b9875a',5,2); ell(c,x,y+38*s,38*s,30*s,'8c5a3c',6)
    poly(c,[(x-40*s,y+22*s),(x-24*s,y-70*s),(x+24*s,y-70*s),(x+40*s,y+22*s)],'ffe9ad',6,2,a=.95)
    rrect(c,x-30*s,y-86*s,60*s,18*s,8*s,'8c5a3c',4)
def flame(x,y,s=1,g=300):
    def f(c,t,u):
        k=1+.08*math.sin(t*11)+.05*math.sin(t*17.3)
        glow(c,x,y,g*s*k,'ffb347',.38)
        p=skia.Path(); p.moveTo(x,y-44*s*k); p.quadTo(x+26*s,y-4*s,x,y+16*s); p.quadTo(x-26*s,y-4*s,x+math.sin(t*9)*5*s,y-44*s*k); paper(c,p,'ff8c32',0)
        ell(c,x,y+2*s,8*s,13*s,'fff0b0',0)
    return f
def willow_house(x=960,y=900,s=1.0,door_open=False,night=True):
    def f(c):
        c.save(); c.translate(x,y); c.scale(s,s)
        poly(c,[(-260,0),(260,0),(236,-520),(-240,-500)],'7b3f68' if night else '9c5580',18,3,11)
        poly(c,[(-320,-488),(30,-800),(310,-510),(250,-496),(20,-720),(-256,-470)],'3a2147',16,3,12)
        poly(c,[(-250,-500),(20,-730),(246,-514)],'5b2f56',0,3,13)
        box(c,120,-760,66,150,'3a2147',8)
        p=skia.Path(); p.addArc(skia.Rect.MakeLTRB(-120,-476,120,-236),180,180); p.lineTo(120,-150); p.lineTo(-120,-150); p.close(); paper(c,p,'ffce6b' if night else 'a9d3d8',8)
        line(c,[(-120,-300),(-52,-300)],'3a2147',10); line(c,[(52,-300),(120,-300)],'3a2147',10)
        box(c,-146,-156,292,30,'e8a87c',8)
        box(c,150,-190,84,190,'ffce6b' if door_open else '2f6f73',6); 
        if not door_open: ell(c,168,-96,9,9,'f2c14e',3)
        lamp(c,0,-226,.82); c.restore()
    return f
def willow_tree(x,y,s=1,col='46795a'):
    def f(c):
        poly(c,[(x-30*s,y),(x+34*s,y),(x+14*s,y-380*s),(x-12*s,y-380*s)],'4a2f26',14)
        ell(c,x,y-430*s,190*s,130*s,col,16)
        r=random.Random(int(x))
        for i in range(17):
            px=x+(i-8)*24*s+r.uniform(-8,8); ell(c,px,y-330*s+r.uniform(-20,60)*s,13*s,r.uniform(80,150)*s,col,6)
    return f
def snow(n=130,speed=1.0):
    def f(c,t,u):
        for i in range(n):
            z=1+i%3; ell(c,(i*263.7+math.sin(t*.7+i)*36)%(W+200)-100,(i*141.3+t*(34+z*22)*speed)%(H+100)-50,2+z*1.6,2+z*1.6,'ffffff',0,.35+z*.17)
    return f
def rain(c,t,u):
    for i in range(170):
        x=(i*197.3-t*220)%(W+300)-150; y=(i*89.7+t*1100)%(H+100)-50; line(c,[(x,y),(x-9,y+38)],'dbe6f2',3,.5)
def road(col='3b3550',y=900):
    def f(c):
        box(c,-M,y,W+2*M,H-y+M,col,14,4,21)
        for x in range(-M,W+M,190): box(c,x,y+78,90,12,'d9c7a0',0,1,x+999)
    return f
def floor(wall,board,y=820,pattern=None,seed=4):
    def f(c):
        fill(c,wall,wall)
        if pattern=='stripes':
            for x in range(-M,W+M,130): box(c,x,-M,44,y+M,'ffffff',0,2,x+500,a=.13)
        if pattern=='dots':
            for i,x in enumerate(range(-M,W+M,150)):
                for yy in range(-100,y,150): ell(c,x+(yy//150%2)*75,yy,10,10,'ffffff',0,.18)
        box(c,-M,y,W+2*M,H-y+M,board,16,3,seed)
        for k in range(1,5): line(c,[(-M,y+k*66),(W+M,y+k*66)],'000000',4,.18)
    return f
def window_in(x,y,w,h,sky_=('121033','4a3b6e'),curtain='c8553d'):
    def f(c):
        box(c,x-26,y-26,w+52,h+52,'6b4330',14)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(x,y,w,h))
        c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),skia.Paint(Shader=skia.GradientShader.MakeLinear([(x,y),(x,y+h)],[C(sky_[0]),C(sky_[1])])))
        house(c,x+20,y+h,w*.3,h*.3,'3a2a52','241a38'); house(c,x+w*.6,y+h+10,w*.33,h*.4,'3a2a52','241a38'); c.restore()
        line(c,[(x+w/2,y),(x+w/2,y+h)],'6b4330',16); line(c,[(x,y+h*.45),(x+w,y+h*.45)],'6b4330',16)
        for s,ex in ((1,x-60),(-1,x+w+60)): poly(c,[(ex-s*30,y-60),(ex+s*130,y-60),(ex+s*60,y+h*.55),(ex+s*96,y+h+70),(ex-s*30,y+h+70)],curtain,16,3,int(x))
        box(c,x-110,y-84,w+220,34,'4a2f26',10)
    return f
def armchair(x,y,col='5f7a5a',s=1):
    def f(c):
        rrect(c,x-150*s,y-340*s,300*s,260*s,90*s,col,16); rrect(c,x-190*s,y-150*s,84*s,130*s,36*s,col,10); rrect(c,x+106*s,y-150*s,84*s,130*s,36*s,col,10)
        rrect(c,x-130*s,y-130*s,260*s,96*s,30*s,col,10); 
        for d in (-150,130): box(c,x+d*s,y-24*s,24*s,34*s,'4a2f26',5)
    return f
def table(x,y,w=520):
    def f(c):
        for d in (.1,.84): box(c,x-w/2+w*d,y,30,170,'5a3826',8)
        rrect(c,x-w/2,y-26,w,44,18,'8c5a3c',14)
    return f
def mug(x,y,col='e9a93a',s=1):
    def f(c):
        c.drawOval(skia.Rect.MakeXYWH(x+26*s,y-52*s,40*s,38*s),P(col,1,11*s)); rrect(c,x-40*s,y-74*s,80*s,74*s,16*s,col,7); ell(c,x,y-72*s,34*s,9*s,'5a2f22',0)
    return f
def steam(x,y):
    def f(c,t,u):
        for k in range(3):
            path=skia.Path(); ox=x+(k-1)*24; path.moveTo(ox,y)
            for i in range(1,12): path.lineTo(ox+math.sin(t*2.4+i*.8+k*2)*11,y-i*13)
            c.drawPath(path,P('ffffff',.32,8,blur=4))
    return f
def clockface(x,y,r,h,m,col='6b4330'):
    def f(c):
        ell(c,x,y,r*1.13,r*1.13,col,16); ell(c,x,y,r,r,'fbf3df',6)
        for i in range(12):
            a=i*math.pi/6; ell(c,x+math.sin(a)*r*.84,y-math.cos(a)*r*.84,r*.035,r*.035,'2a1f2d',0)
        for v,L,w in (((h%12+m/60)/12,.5,.09),(m/60,.78,.055)):
            a=v*2*math.pi; line(c,[(x,y),(x+math.sin(a)*r*L,y-math.cos(a)*r*L)],'2a1f2d',r*w)
        ell(c,x,y,r*.08,r*.08,'c04a3e',3)
    return f
def bus(c,x,y,s=1,face_=None,flip=False):
    c.save(); c.translate(x,y); c.scale(-s if flip else s,s)
    rrect(c,-340,-330,680,290,70,'e9a93a',18); box(c,-340,-118,680,34,'c04a3e',0)
    for i in range(4): rrect(c,-292+i*142,-280,118,126,26,'bfe0e3',5)
    ell(c,322,-90,18,24,'fff0b0',4)
    for wx in (-210,210): ell(c,wx,-34,66,66,'221d2b',8); ell(c,wx,-34,28,28,'c9c2c4',3)
    if face_:
        c.save(); c.clipRect(skia.Rect.MakeXYWH(-8,-280,118,126)); c.translate(52,8); c.scale(.55,.55); cast.person(c,face_,'sad','down',False); c.restore()
    c.restore()
def stop_sign(x,y):
    def f(c):
        box(c,x-11,y-400,22,410,'3b4a52',8); ell(c,x,y-420,66,66,'c04a3e',10); ell(c,x,y-420,48,48,'fbf3df',3); text(c,'STOP',x,y-408,30,'2a1f2d')
    return f
def frame_pic(x,y,w,h,col='e8a87c'):
    def f(c):
        box(c,x,y,w,h,col,12); box(c,x+16,y+16,w-32,h-32,'a9d3d8',0); hills('46795a',y+h-60,10,5,0) if False else None
        ell(c,x+w*.5,y+h*.42,w*.14,w*.14,'f2c3a0',4); poly(c,[(x+w*.3,y+h-16),(x+w*.4,y+h*.6),(x+w*.6,y+h*.6),(x+w*.7,y+h-16)],'35639c',5)
        ell(c,x+w*.5,y+h*.3,w*.17,w*.09,'5a3420',3)
    return f
def ticket(c,x,y,ang,col,label='LAST STOP',s=1):
    c.save(); c.translate(x,y); c.rotate(ang); c.scale(s,s)
    box(c,-130,-60,260,120,col,9,2,int(x*7)%97); line(c,[(62,-52),(62,52)],'8c6a52',3,.6)
    text(c,'WILLOW LINE',-32,-18,22,'5a3826'); text(c,label,-32,18,26,'8c2f2a'); text(c,'DEC',96,8,24,'5a3826'); c.restore()
def hand(c,x,y,ang,sleeve,s=1):
    c.save(); c.translate(x,y); c.rotate(ang); c.scale(s,s)
    box(c,-90,60,180,620,sleeve,16); box(c,-96,46,192,56,'e8a87c',8)
    rrect(c,-78,-90,156,170,60,cast.SKIN,12)
    for i in range(4): rrect(c,-76+i*39,-170+abs(i-1.5)*14,35,130,17,cast.SKIN,5)
    c.save(); c.translate(78,0); c.rotate(38); rrect(c,-20,-90,42,120,20,cast.SKIN,5); c.restore()
    c.restore()
def label(x,y,s,size=54,col='fbf3df',ink='2a1f2d',ang=-2):
    def f(c):
        c.save(); c.translate(x,y); c.rotate(ang); w=font(size).measureText(s)+70
        box(c,-w/2,-size,w,size*1.55,col,12); text(c,s,0,size*.18,size,ink); c.restore()
    return f
