from kit import *
from sets import *
import cast, math
def L(d,*fs): return ('L',d,lambda c:[f(c) for f in fs])
def Pp(who,x,y,s,expr='calm',arms='down',d=1.0,**k): return ('P',d,who,expr,arms,x,y,s,k)
def Dg(x,y,s,pose='stand',expr='calm',d=1.0,**k): return ('D',d,pose,expr,x,y,s,k)
def F(d,f): return ('F',d,f)
def sc(cam,*items,amb=None): return dict(cam=cam,items=list(items),amb=amb)
def Z(a,b,ax=960,ay=540,bx=960,by=540): return (a,ax,ay,b,bx,by)
PLUM=['6b4b7c','7d5a86','544373','8a5c74']; ROOF=['33244a','4a2b4d','2b2440']
CODE=dict(S='...',O='---',E='.',T='-',H='....',L='.-..',P='.--.',G='--.',K='-.-',I='..',U='..-')
def timeline_of(word):
    out=[]; t=0
    for ch in word:
        for s in CODE[ch]:
            d=.22 if s=='.' else .66; out.append((t,t+d)); t+=d+.22
        t+=.55
    return out,t+.8
def lit(word,t):
    tl,p=timeline_of(word); t%=p
    return any(a<=t<b for a,b in tl)
def beacon(x,y,word,r=150,col='fff2b0',delay=0,stop=None):
    def f(c,t,u):
        if stop is not None and u>stop: return
        if u>=delay and lit(word,t): glow(c,x,y,r,'ffe27a',.75); ell(c,x,y,r*.11,r*.11,col,0)
        else: ell(c,x,y,r*.06,r*.06,'6a5a78',0)
    return f
def marks(c,x,y,code,s=1,col='ffd166',n=None):
    w=sum((44 if k=='.' else 132)+26 for k in code)*s-26*s; px=x-w/2
    for i,k in enumerate(code):
        if n is not None and i>=n: break
        if k=='.': ell(c,px+22*s,y,22*s,22*s,col,6); px+=70*s
        else: rrect(c,px,y-22*s,132*s,44*s,22*s,col,6); px+=158*s
def card(c,x,y,letter,code,s=1,n=None,bg='fbf3df'):
    w=max(300,sum((70 if k=='.' else 158) for k in code)+60)*s
    box(c,x-w/2,y-170*s,w,300*s,bg,16,3,len(code)+ord(letter[0]))
    text(c,letter,x,y-20*s,150*s,'2a1f2d'); marks(c,x,y+72*s,code,s,'c04a3e',n)
def cards(items,y=420,s=1,at=(),bg_=None):
    def f(c,t,u):
        for i,(ltr,code,x) in enumerate(items):
            a=at[i] if at else .08+i*.22
            if u>=a: card(c,x,y+max(0,1-(u-a)*8)*60,ltr,code,s,int((u-a)*14)+1)
    return f
def night(seed=1,moon=(1650,230),stars=True): return [L(.1,sky(NIGHT,stars,moon)),L(.35,hills('2c2550',760,60,seed))]
def bighill(x=1400,top=330,col='221c46'):
    def f(c):
        poly(c,[(x-900,900),(x-520,640),(x-200,top+90),(x-60,top),(x+90,top+20),(x+300,top+200),(x+700,700),(x+900,900)],col,22,6,int(x))
        for i in range(26):
            r=random.Random(i+int(x)); px=x+r.uniform(-560,480); py=max(top+80,900-(1-abs(px-x)/800)*r.uniform(150,500))
            poly(c,[(px-22,py),(px,py-74),(px+22,py)],'18143a',4,2,i)
    return f
def room(wall='4d3a63',pat='stripes'): return floor(wall,'6b4330',840,pat)
def nightwindow(x,y,w,h):
    def f(c):
        box(c,x-26,y-26,w+52,h+52,'6b4330',14); c.save(); c.clipRect(skia.Rect.MakeXYWH(x,y,w,h))
        fill(c,*NIGHT); 
        r=random.Random(8)
        for _ in range(40): ell(c,x+r.uniform(0,w),y+r.uniform(0,h*.6),2.5,2.5,'fdf3d0',0)
        poly(c,[(x-40,y+h+40),(x+w*.3,y+h*.55),(x+w*.62,y+h*.36),(x+w*.85,y+h*.5),(x+w+40,y+h+40)],'241d4a',10,4,7); c.restore()
        line(c,[(x+w/2,y),(x+w/2,y+h)],'6b4330',14); box(c,x-60,y+h+14,w+120,36,'8c5a3c',10)
    return f
def torch(c,x,y,on,ang=0,s=1):
    c.save(); c.translate(x,y); c.rotate(ang); c.scale(s,s)
    rrect(c,-110,-32,170,64,20,'2f6f73',10); poly(c,[(50,-44),(110,-58),(110,58),(50,44)],'24505a',8); ell(c,112,0,14,56,'fff2b0' if on else '8a8a9a',4); ell(c,-30,-34,18,10,'c04a3e',3)
    if on: glow(c,135,0,230,'ffe27a',.6)
    c.restore()
def flasher(x,y,word,s=1,ang=-10,delay=0):
    return lambda c,t,u: torch(c,x,y,u>=delay and lit(word,t),ang,s)
def notebook(c,x,y,w=1100,h=640):
    box(c,x-w/2-30,y-h/2-26,w+60,h+52,'2f4f8a',24,4,31); box(c,x-w/2,y-h/2,w/2-6,h,'fbf3df',8,2,32); box(c,x+6,y-h/2,w/2-6,h,'f6ebd0',8,2,33)
    for k in range(1,8): line(c,[(x-w/2+30,y-h/2+k*h/8),(x-30,y-h/2+k*h/8)],'9fb4c8',3,.5); line(c,[(x+30,y-h/2+k*h/8),(x+w/2-30,y-h/2+k*h/8)],'9fb4c8',3,.5)
def wood(c):
    fill(c,'6b4330','4a2f26')
    for y in range(-100,1200,170): line(c,[(-M,y),(W+M,y+24)],'2a1a14',5,.45)
def lookout(x,y,s=1,lit_=False):
    def f(c):
        c.save(); c.translate(x,y); c.scale(s,s)
        for dx in (-150,150): line(c,[(dx,0),(dx*.6,-240)],'5a3826',30)
        box(c,-160,-440,320,200,'7a5a46',14); poly(c,[(-200,-436),(0,-580),(200,-436)],'33244a',14); box(c,-70,-400,140,100,'ffce6b' if lit_ else '1a1636',5)
        line(c,[(-180,-240),(180,-240)],'5a3826',22); c.restore()
    return f
def pole(x,y,broken=False):
    def f(c):
        if broken:
            poly(c,[(x-20,y),(x+22,y),(x+14,y-190),(x-8,y-160)],'5a3826',10); c.save(); c.translate(x+20,y-180); c.rotate(68); box(c,-18,-380,36,390,'5a3826',12); box(c,-100,-360,200,26,'5a3826',6); c.restore()
        else: box(c,x-18,y-520,36,530,'5a3826',12); box(c,x-100,y-500,200,26,'5a3826',6)
    return f
def wire(pts): return lambda c: curve(c,pts[0],pts[1],pts[2],'0d0a18',7)
def big(s,x,y,size,col='fbf3df',at=0):
    return lambda c,t,u: text(c,s,x,y,size,col,a=min(1,max(0,(u-at)*5)))
def lane_people(c,who,x,y,s,expr='calm',arms='down'):
    c.save(); c.translate(x,y); k=s*cast.LOOK[who]['h']; c.scale(k,k); cast.person(c,who,expr,arms); c.restore()
def snowground(y=910,seed=3): return hills('e9e4f2',y,12,seed)


# ---- episode 3 art ----
SNOW='e9e4f2'; INK='6a6490'
def paw(c,x,y,s,claws=True,ang=90,col=INK):
    c.save(); c.translate(x,y); c.rotate(ang); c.scale(s,s)
    ell(c,0,22,38,30,col,0)
    for i,(dx,dy) in enumerate(((-42,-14),(-16,-42),(16,-42),(42,-14))):
        ell(c,dx,dy,15,19,col,0)
        if claws: poly(c,[(dx-7,dy-24),(dx*1.12,dy-52),(dx+7,dy-24)],col,0,1,i+1)
    c.restore()
def mousep(c,x,y,s=1,col=INK):
    for dx,dy in ((0,-20),(0,20),(34,-32),(34,32)): ell(c,x+dx*s,y+dy*s,10*s,8*s,col,0)
def trail(kind,pts,s=1,tail=True,start=0,dur=.7):
    def f(c,t,u):
        n=len(pts) if u>=start+dur else int(max(0,(u-start)/dur)*len(pts))
        for i,(x,y) in enumerate(pts[:n]):
            if kind=='mouse':
                mousep(c,x,y,s)
                if tail and i: curve(c,(x-70*s,y+4),(x-40*s,y+16*s),(x-10*s,y),INK,6*s)
            else: paw(c,x,y+(16 if i%2 else -16)*(kind!='fox')*s,.6*s,kind=='dog')
    return f
def line_pts(x0,y0,x1,y1,n): return [(x0+(x1-x0)*i/(n-1),y0+(y1-y0)*i/(n-1)) for i in range(n)]
def wings(x,y,s=1,claws=False,at=0):
    def f(c,t,u):
        if u<at: return
        for d in (-1,1):
            for i in range(7):
                a=(24+i*16)*math.pi/180; L_=(290-i*22)*s
                curve(c,(x+10*s,y+d*30*s),(x+math.cos(a)*L_*.5+25*s,y+d*math.sin(a)*L_*.5+d*10),(x+math.cos(a)*L_,y+d*(30*s+math.sin(a)*L_*.75)),'9b95bd',11*s)
        if claws:
            for k in (-1,0,1): line(c,[(x-20+k*24,y-16),(x+18+k*24,y+18)],INK,7)
    return f
def snowfield(c): fill(c,'f2eef8','d9d3e8')
def owl(c,x,y,s=1,turn=0,wing=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    if wing:
        for d in (-1,1):
            poly(c,[(d*60,-220),(d*(200+170*wing),-300-60*wing),(d*(300+120*wing),-180),(d*(240+100*wing),-110),(d*70,-90)],'8a6a4a',12,5,3+d)
            for i in range(5): line(c,[(d*(120+i*42),-200-i*8),(d*(170+i*48),-130-i*6)],'e9d8b8',9)
    ell(c,0,-140,112,150,'8a6a4a',14); ell(c,0,-100,72,96,'e9d8b8',4)
    for i in range(9): line(c,[(-44+(i%3)*44-10,-130+(i//3)*40),(-44+(i%3)*44,-116+(i//3)*40),(-44+(i%3)*44+10,-130+(i//3)*40)],'8a6a4a',5)
    for d in (-1,1): ell(c,d*34,6,26,14,'e9a93a',4)
    c.translate(0,-270); hx=turn*46
    ell(c,0,0,110,96,'8a6a4a',12)
    for d in (-1,1): poly(c,[(d*96,-40),(d*92,-132),(d*40,-84)],'6b4a32',6)
    face_=max(0,1-abs(turn)*.55)
    ell(c,hx-42*face_,4,52,56,'e9d8b8',5); ell(c,hx+42*face_,4,52,56,'e9d8b8',5)
    for d in (-1,1): ell(c,hx+d*42*face_,0,24,28,'f2c14e',3); ell(c,hx+d*42*face_,0,12,16,'1d1420',0); ell(c,hx+d*42*face_+5,-6,4,4,'ffffff',0)
    poly(c,[(hx-16,28),(hx+16,28),(hx,66)],'d98a2b',4)
    c.restore()
def mouse(c,x,y,s=1,flip=False):
    c.save(); c.translate(x,y); c.scale(-s if flip else s,s)
    curve(c,(-90,-34),(-180,10),(-230,-46),'d98a8a',12)
    ell(c,0,-52,100,58,'a88a74',10); ell(c,6,-34,64,30,'e9d8c4',0)
    ell(c,72,-72,52,44,'a88a74',8); ell(c,56,-122,30,32,'a88a74',6); ell(c,56,-122,17,19,'f0b4ae',0)
    ell(c,92,-80,8,10,'1d1420',0); ell(c,122,-62,9,8,'d98a8a',2)
    for dy in (-8,4): line(c,[(108,-58),(168,-62+dy*2)],'5a4a4a',3)
    for dx in (-44,40): ell(c,dx,2,22,11,'d98a8a',3)
    c.restore()
def fox(c,x,y,s=1,step=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    curve(c,(-150,-160),(-300,-90),(-330,-200),'d96a2b',70); ell(c,-336,-206,40,36,'fbf3df',4)
    for i,px in enumerate((-110,-60,70,118)): line(c,[(px,-110),(px+math.sin(step+i*2)*30,-12)],'3a2228',30)
    rrect(c,-170,-200,330,110,55,'d96a2b',14)
    ell(c,180,-230,74,62,'d96a2b',10); poly(c,[(220,-240),(330,-200),(226,-176)],'fbf3df',6); ell(c,328,-200,14,13,'1d1420',2)
    for dx in (130,190): poly(c,[(dx,-270),(dx+20,-360),(dx+62,-268)],'d96a2b',6)
    ell(c,212,-244,9,11,'1d1420',0); c.restore()
def rabbit(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    ell(c,-110,-92,42,40,'fbf7ee',6); ell(c,-10,-96,116,84,'b9a58e',12); ell(c,88,-176,66,60,'b9a58e',10)
    for dx in (52,104): ell(c,dx,-290,24,86,'b9a58e',7); ell(c,dx,-290,11,62,'f0b4ae',0)
    ell(c,112,-186,9,12,'1d1420',0); ell(c,148,-158,10,8,'d98a8a',2); ell(c,40,-18,70,22,'a89480',5); ell(c,-50,-16,60,22,'a89480',5); c.restore()
def crumbs(x,y,n=12,gone=None):
    def f(c,t,u):
        r=random.Random(5)
        for i in range(n):
            a,b=r.uniform(-90,90),r.uniform(-18,18)
            if gone is None or u<gone+i*.03: ell(c,x+a,y+b,11,9,'c9884a',3)
    return f
def panel(title,x=240,y=190,w=1440,h=700):
    def f(c): box(c,x,y,w,h,'fbf3df',20,3,int(w)%91); text(c,title,x+w/2,y+86,58,'2a1f2d')
    return f
def morning(seed=1): return [L(.1,sky(DAWN,sun=(1600,260))),L(.35,hills('b9b0d0',740,60,seed)),L(.6,village(['8a6a9b','a06b7c','7d6a9a'],ROOF,820,seed+3,False,.6))]
def gnd(y=900,s=3): return snowground(y,s)
def flakes(x,y,r,col='4f7fb0',rot=0):
    def f(c,t,u):
        for i in range(6):
            a=i*math.pi/3+rot+t*.15
            ex,ey=x+math.cos(a)*r,y+math.sin(a)*r; line(c,[(x,y),(ex,ey)],col,r*.07)
            for k in (.45,.7):
                bx,by=x+math.cos(a)*r*k,y+math.sin(a)*r*k
                for d in (-.7,.7): line(c,[(bx,by),(bx+math.cos(a+d)*r*.22,by+math.sin(a+d)*r*.22)],col,r*.05)
        ell(c,x,y,r*.1,r*.1,col,0)
    return f
def underground(c):
    fill(c,'2a3a5a','1c2440'); poly(c,[(-M,430),(500,400),(1100,440),(W+M,400),(W+M,H+M),(-M,H+M)],'e4dff0',18,6,7)
    poly(c,[(-M,900),(700,880),(W+M,910),(W+M,H+M),(-M,H+M)],'6b4330',14,5,8)
    for a,m,b in (((200,860),(520,640),(860,820)),((860,820),(1150,930),(1420,720)),((860,820),(900,600),(1160,540))): curve(c,a,m,b,'8d88b0',120)
    for x,y in ((220,850),(1430,710),(1170,530)): ell(c,x,y,150,100,'8d88b0',0)
    for i in range(14): ell(c,1380+(i%5)*28,740+(i//5)*20,11,8,'c9884a',3)
    ell(c,1170,560,90,30,'c2a24a',4)
def M_(x,y,s=1,flip=False,move=0,bob=0):
    return lambda c,t,u: mouse(c,x+move*ease_(u),y-abs(math.sin(t*9))*bob,s,flip)
def ease_(u): u=max(0,min(1,u/.8)); return u*u*(3-2*u)
def O_(x,y,s=1,wing=0,turn=None,flap=False):
    def f(c,t,u):
        tr=0 if turn is None else max(0,min(1,(u-.3)*2.2))*turn
        owl(c,x,y,s,tr,(.6+.4*math.sin(t*3)) if flap else wing)
    return f

# ---- scenes ----
# ---- episode 4 art ----
ICE='a9cbdc'; DEEP='1f3a5f'
def pond(x,y,rx,ry,col=ICE):
    def f(c):
        ell(c,x,y,rx*1.07,ry*1.14,'f2eef8',14); ell(c,x,y,rx,ry,col,6)
        r=random.Random(int(x+rx))
        for i in range(14):
            px=x+r.uniform(-.7,.7)*rx; py=y+r.uniform(-.6,.6)*ry; line(c,[(px,py),(px+r.uniform(60,180),py-r.uniform(2,12))],'e4f2f8',6,.8)
    return f
def reeds(x,y,n=12,s=1):
    def f(c,t,u):
        for i in range(n):
            px=x+i*18*s; curve(c,(px,y),(px+(i%3-1)*14,y-90*s),(px+(i%5-2)*22*s+math.sin(t*1.7+i)*8,y-(150+(i%4)*24)*s),'8a7a4a',9*s)
    return f
def note(c,x,y,s,col):
    ell(c,x,y,20*s,15*s,col,4); line(c,[(x+17*s,y),(x+17*s,y-78*s)],col,7*s); curve(c,(x+17*s,y-78*s),(x+50*s,y-66*s),(x+46*s,y-36*s),col,8*s)
def song(x,y,n=5,col='ffd166',start=0,s=1,fall=True):
    def f(c,t,u):
        for k in range(3):
            q=(t*.8+k/3)%1
            if u>=start: ell_ring(c,x,y,(60+q*360)*s,(14+q*80)*s,'e4f2f8',(1-q)*.8)
        for i in range(n):
            q=(t*.35+i/n)%1
            if u>=start: note(c,x+(i-n/2)*110*s+q*90*s,y-330*s+(q if fall else -q)*200*s,s,col)
    return f
def ell_ring(c,x,y,rx,ry,col,a): c.drawOval(skia.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry),P(col,max(0,a),8))
def lantern(x,y,s=1):
    def f(c,t,u):
        glow(c,x,y,230*s*(1+.04*math.sin(t*9)),'ffb347',.45)
        curve(c,(x-34*s,y-60*s),(x,y-120*s),(x+34*s,y-60*s),'2a1f2d',9*s); rrect(c,x-46*s,y-62*s,92*s,124*s,18*s,'3b4a52',8); rrect(c,x-30*s,y-44*s,60*s,86*s,12*s,'ffce6b',0); ell(c,x,y+6*s,10*s,20*s,'fff0b0',0)
    return f
def boot(c,x,y,s=1):
    poly(c,[(x-34*s,y-150*s),(x+30*s,y-150*s),(x+30*s,y-50*s),(x+96*s,y-36*s),(x+100*s,y),(x-34*s,y)],'3a2620',12,2,5); box(c,x-40*s,y-168*s,76*s,28*s,'8a5a3a',5)
def crack(x,y,s=1,at=0,col='f8fdff',seed=2):
    def f(c,t,u):
        if u<at: return
        g=min(1,(u-at)*6); r=random.Random(seed)
        for b in range(4):
            a=b*math.pi/2+r.uniform(-.5,.5); px,py=x,y
            for i in range(int(6*g)):
                nx=px+math.cos(a+r.uniform(-.6,.6))*52*s; ny=py+math.sin(a+r.uniform(-.6,.6))*24*s; line(c,[(px,py),(nx,ny)],col,(9-i)*s); px,py=nx,ny
    return f
def pebble(x0,y0,x1,y1,dur=.45,h=260):
    def f(c,t,u):
        q=min(1,u/dur); x=x0+(x1-x0)*q; y=y0+(y1-y0)*q-math.sin(q*math.pi)*h; ell(c,x,y,22,17,'5a5266',5)
        if q>=1: ell_ring(c,x1,y1,40+(t*160)%180,10+(t*40)%44,'f8fdff',1-((t*160)%180)/180)
    return f
def wave(c,y,freq,col,x0,x1,t,amp=60,w=12):
    pts=[(x,y+math.sin((x-x0)*freq-t*9)*amp) for x in range(int(x0),int(x1),10)]
    if len(pts)>1: line(c,pts,col,w)
def fish(c,x,y,s=1,col='e98a4a',flip=False,t=0):
    c.save(); c.translate(x,y); c.scale(-s if flip else s,s)
    poly(c,[(-70,0),(-130,-46+math.sin(t*3)*8),(-120,0),(-130,46-math.sin(t*3)*8)],col,6,2,3); ell(c,0,0,86,44,col,9); ell(c,44,-10,9,9,'1d1420',0); curve(c,(20,-30),(4,0),(20,30),'8c4a2a',6); c.restore()
def frog(c,x,y,s=1):
    ell(c,x,y,60*s,36*s,'5a8a4a',7)
    for d in (-1,1): ell(c,x+d*28*s,y-34*s,18*s,18*s,'5a8a4a',5); curve(c,(x+d*28*s-10*s,y-34*s),(x+d*28*s,y-28*s),(x+d*28*s+10*s,y-34*s),'1d1420',5*s)
def pondcut(c):
    fill(c,'24305a','1a1636'); poly(c,[(-M,330),(W+M,330),(W+M,H+M),(-M,H+M)],'3f7a9a',6,2,3)
    poly(c,[(-M,620),(W+M,620),(W+M,H+M),(-M,H+M)],'2f5f85',0,3,4); poly(c,[(-M,820),(W+M,820),(W+M,H+M),(-M,H+M)],DEEP,0,3,5)
    box(c,-M,300,W+2*M,70,'d6ecf6',10,5,6)
    poly(c,[(-M,120),(150,330),(300,900),(600,1010),(1300,1020),(1640,900),(1780,320),(W+M,120),(W+M,H+M),(-M,H+M)],'6b4330',16,6,7)
def bottle(c,x,y,s=1,water=True,cracked=False,gap=0):
    for d in (-1,1) if cracked else (0,):
        c.save(); c.translate(x+d*gap,y)
        if d: c.clipRect(skia.Rect.MakeLTRB(-200*s if d<0 else 0,-600*s,0 if d<0 else 200*s,20))
        rrect(c,-80*s,-300*s,160*s,300*s,40*s,'8fc7cf',12); rrect(c,-34*s,-410*s,68*s,130*s,14*s,'8fc7cf',8); box(c,-40*s,-432*s,80*s,34*s,'c04a3e',5)
        if water: rrect(c,-62*s,-240*s,124*s,224*s,26*s,'eaf6fb' if cracked else '4f8fc0',0)
        c.restore()
    if cracked: line(c,[(x,y-430*s),(x-24*s,y-330*s),(x+20*s,y-240*s),(x-18*s,y-150*s),(x+16*s,y-70*s),(x,y)],'1d1420',9)
def jetty(x,y):
    def f(c):
        for dx in (0,150,300): box(c,x+dx,y-150,36,230,'5a3826',9)
        box(c,x-40,y-80,420,44,'8c5a3c',12)
    return f
def ring6(c,x,y,r,a=1,n=6):
    pts=[(x+math.cos(i*math.pi/3)*r,y+math.sin(i*math.pi/3)*r) for i in range(6)]
    for i in range(n): line(c,[pts[i],pts[(i+1)%6]],'fbf3df',10)
    for i in range(n): ell(c,*pts[i],r*.2,r*.2,'4f7fb0',6); ell(c,pts[i][0]-r*.18,pts[i][1]+r*.12,r*.1,r*.1,'fbf7ee',4); ell(c,pts[i][0]+r*.18,pts[i][1]+r*.12,r*.1,r*.1,'fbf7ee',4)
def therm(c,x,y,h,col,lab):
    box(c,x-40,y-360,80,360,'fbf3df',10); ell(c,x,y,66,66,'fbf3df',8); rrect(c,x-16,y-30-h,32,h+30,14,col,0); ell(c,x,y,44,44,col,0); text(c,lab,x,y+140,52,'fbf3df')
# night pond backdrop
def pondnight(seed=1,moon=(1600,210),lit=False,cy=760):
    return [L(.1,sky(NIGHT,True,moon)),L(.35,hills('2c2550',600,70,seed)),L(.6,village(PLUM,ROOF,640,seed+5,True,.34)),L(1,hills('e9e4f2',700,16,seed+9),pond(960,cy,820,120,'6f93b8')),L(1,hills('f2eef8',915,12,seed+21))]
def tx(s,x,y,size=64,col='fbf3df',at=0): return F(1,big(s,x,y,size,col,at))
def person_at(who,x,y,s,expr='calm',arms='down',**k): return Pp(who,x,y,s,expr,arms,**k)
def plain(a,b): return L(.3,lambda c:fill(c,a,b))

# ---- scenes ----
def S0(): return sc(Z(1.0,1.45,960,540,960,740),*pondnight(3),F(1,song(960,760,5,'ffd166',.35)),F(1,reeds(120,900)),F(1.2,snow(50,.5)),amb=None)
def S1(): return sc(Z(1.25,1.0),plain('1a1745','3b2f63'),F(1,lambda c,t,u:(owl(c,960,800,1.15) if False else None,wave(c,560,.02+ .0 ,'ffd166',300,300+min(1,u*1.7)*1320,t,140*(1-u*.6),18),[note(c,420+i*260,400+i*70,1.6,'fbf3df') for i in range(5) if u>i*.14])),tx('p e e e w',960,900,90,'ffd166',.4),amb='chime')
def S2(): return sc(Z(1.0,1.3,960,540,860,620),L(.4,room('2b2148',None),nightwindow(1100,200,600,450)),L(1,lambda c:(box(c,330,830,760,130,'8c5a3c',16),box(c,290,620,80,340,'6b4330',12))),Pp('eli',700,900,1.5,'surprised','up',lower=False,anim='hop'),L(1,lambda c:box(c,370,800,720,110,'4f7fb0',14,6,3)),tx('Pew. Pew.',1300,800,90,'ffd166',.2),amb='ticks')
def S3(): return sc(Z(1.1,1.0,900,560,960,540),L(.4,room('2f3560','stripes'),nightwindow(1180,200,520,420)),Pp('eli',720,1010,1.75,'worry','clasp',anim='shiver'),F(1,song(1440,520,3,'8fc7cf',0,.55)),amb=None)
def S4(): return sc(Z(1.0,1.12),L(.4,floor('6b4a6a','6b4330',850,'dots'),lambda c:(box(c,1300,230,360,640,'2f6f73',14),ell(c,1340,560,16,16,'f2c14e',4))),Pp('agnes',520,1000,1.2,'calm','point',anim='breathe'),Pp('eli',1100,1000,1.45,'surprised','down',move=(-260,0),anim='walk'),F(1,lambda c,t,u:boot(c,880+min(1,u/.8)*200,1005,1.2)),tx('with one boot?',960,260,80,'ffd98a',.55),amb='ticks')
def S5(): return sc(Z(1.0,1.15,960,540,900,600),L(.4,room('4d3a63'),window_in(1350,220,330,400)),Pp('agnes',560,1010,1.2,'calm','offer'),F(1,lantern(800,720,1.3)),Pp('thomas',1330,1020,1.2,'surprised','down'),Pp('eli',1000,1010,1.2,'worry','clasp'),amb='ticks')
def S6(): return sc(Z(1.0,1.12,960,540,960,640),*pondnight(11),Pp('thomas',900,1040,1.15,'worry','offer'),Pp('eli',470,1050,1.25,'surprised','down'),F(1,lantern(300,975,.9)),F(1,lambda c,t,u:(box(c,1230,330,420,120,'c04a3e',14),text(c,'STOP HERE',1440,412,62,'fbf3df')) if u>.4 else None),F(1.2,snow(60)),amb='wind')
def S7():
    def cut(c,t,u):
        poly(c,[(100,500),(600,500),(900,540),(1200,560),(1820,520),(1820,562),(1200,590),(900,640),(600,700),(100,700)],'d6ecf6',12,4,5)
        text(c,'thick',360,460,70,'fbf3df'); 
        if u>.3: text(c,'thin as a biscuit',1430,460,70,'ffd166'); ell(c,1520,548,70,30,'c9884a',5)
    return sc(Z(1.0,1.08),L(.3,pondcut),F(1,cut),amb=None)
def S8():
    def same(c,t,u):
        for x,lab,col in ((540,'thick?','6f93b8'),(1380,'thin?','6f93b8')):
            ell(c,x,640,360,190,'f2eef8',12); ell(c,x,640,330,165,col,5); line(c,[(x-150,610),(x+20,600)],'e4f2f8',8); text(c,lab,x,350,80,'2a1f2d')
        text(c,'they look the same',960,960,72,'8c2f2a',a=min(1,max(0,(u-.35)*4)))
    return sc(Z(1.0,1.1),plain('f2eef8','cfc8e4'),F(1,same),amb='ticks')
def S9(): return sc(Z(1.0,1.1),*pondnight(13,(300,200)),Pp('thomas',560,1040,1.15,'calm','point'),Pp('agnes',320,1050,1.05,'calm','down'),F(1,lambda c,t,u:(box(c,1050,240,640,330,'fbf3df',18),text(c,'BEFORE ANYONE WALKS',1370,340,40,'2a1f2d'),text(c,'a grown-up',1370,430,60,'8c2f2a'),text(c,'tests the ice',1370,510,60,'8c2f2a'))),amb='wind')
def S10():
    def items(c,t,u):
        for i,(x,kind) in enumerate(((520,'ball'),(960,'hat'),(1400,'friend'))):
            if u>i*.2:
                if kind=='ball': ell(c,x,560,90,90,'c04a3e',14); line(c,[(x-90,560),(x+90,560)],'fbf3df',12)
                elif kind=='hat': ell(c,x,610,150,40,'3b4a52',10); rrect(c,x-90,480,180,130,60,'46565e',10)
                else: lane_people(c,'eli',x,850,.95,'worry','up')
        text(c,'not even for these',960,240,76,'fbf3df')
    return sc(Z(1.0,1.08),plain('5a3850','2b1f3a'),F(1,items),amb=None)
def S11(): return sc(Z(1.0,1.15,960,540,1100,620),*pondnight(15),F(1,lambda c,t,u:(ell(c,1400,800,120,38,'24466a',0),lane_people(c,'post',1400,835,.0001),ell(c,1400,740+math.sin(t*3)*5,60,62,cast.SKIN,6),ell(c,1400,690,66,30,'22180f',4),ell_ring(c,1400,800,150+(t*60)%60,46,'f8fdff',.7),curve(c,(560,880),(980,720),(1330,795),'b8473d',34))),Pp('thomas',470,1040,1.1,'surprised','offer'),tx('HELP!',760,420,120,'ffd166',.1),amb='wind')
def S12():
    def things(c,t,u):
        if u>.02: curve(c,(230,520),(520,380),(900,470),'6b4330',30); curve(c,(520,430),(600,330),(690,300),'6b4330',18); text(c,'a branch',500,640,56,'2a1f2d')
        if u>.2: curve(c,(1060,480),(1300,350),(1700,470),'b8473d',46); text(c,'a scarf',1380,640,56,'2a1f2d')
        if u>.4:
            for y in (760,880): line(c,[(420,y),(1500,y)],'8c5a3c',24)
            for x in range(470,1500,130): line(c,[(x,760),(x,880)],'8c5a3c',18)
            text(c,'a ladder',960,1000,56,'2a1f2d')
        text(c,'REACH, do not walk',960,210,80,'8c2f2a')
    return sc(Z(1.0,1.06),plain('fbf3df','e8d8c0'),F(1,things),amb='chime')
def S13(): return sc(Z(1.0,1.2,960,540,800,600),*pondnight(17),Pp('eli',720,1050,1.4,'worry','down',anim='shiver'),Pp('thomas',1100,1045,1.15,'calm','chin'),Pp('agnes',1380,1050,1.05,'calm','clasp'),F(1,lambda c,t,u:ell(c,724,880,16,18,'e0555a',3)),F(1.2,snow(40,.5)),amb=None)
def S14(): return sc(Z(1.0,1.35,960,540,700,760),*pondnight(19,(350,220)),Dg(700,1040,1.2,'stand','calm',anim='knock'),Pp('eli',1200,1040,1.2,'surprised','down'),tx('AH-CHOO!',620,580,100,'ffd166',.1),tx('. . .',1350,600,140,'fbf3df',.6),amb=None)
def S15(): return sc(Z(1.0,1.2,960,540,900,720),*pondnight(21),Pp('thomas',720,1045,1.3,'happy','hold'),F(1,lambda c,t,u:(glow(c,920,785,70,'ffd166',.5),ell(c,900+math.sin(u*3)*10,790,26,20,'5a5266',6))),tx('a very small pebble',1290,530,62,'ffd98a',.3),amb='ticks')
def S16(): return sc(Z(1.0,1.1),*pondnight(23),Pp('thomas',320,1040,1.15,'happy','offer'),F(1,pebble(480,820,1350,770,.7)),tx('listen...',960,330,80,'fbf3df',.2),amb=None)
def S17(): return sc(Z(1.3,1.0,1200,760,960,540),*pondnight(25,(380,230)),F(1,crack(1250,860,.5,0)),F(1,song(1250,850,6,'ffd166',0,1.1)),tx('PEW! PEW! PEEEW!',860,260,100,'ffd166'),amb='chime')
def S18(): return sc(Z(1.15,1.0,960,500,960,540),L(.1,sky(NIGHT,True,(1650,200))),L(1,gnd(900,27),pond(1550,960,500,90,'6f93b8')),Pp('eli',820,1030,1.9,'surprised','down'),tx('the pebble?!',1380,480,88,'ffd98a',.5),amb=None)
def S19():
    def drum(c,t,u):
        hit=max(0,1-((t*1.4)%1)*4)
        poly(c,[(520,600),(560,900),(1360,900),(1400,600)],'8c2f2a',16,3,5)
        for x in range(580,1400,140): line(c,[(x,620),(x+70,880),(x+140,620)],'f2c14e',8)
        ell(c,960,600+hit*14,450,130,'f2eef8',12); ell(c,960,600+hit*14,410,108,ICE,4)
        for k in range(3): ell_ring(c,960,600,(t*220+k*140)%400,((t*220+k*140)%400)*.26,'f8fdff',1-((t*220+k*140)%400)/400)
        text(c,'the ice is like a drum skin',960,260,70,'fbf3df')
    return sc(Z(1.0,1.1),plain('2f4f73','1f2440'),F(1,drum),amb='ticks')
def S20():
    def many(c,t,u):
        box(c,180,460,1560,150,'d6ecf6',12); ell(c,300,440,30,24,'5a5266',6)
        for y,f_,col,a in ((300,.07,'ffd166',34),(760,.035,'e98a4a',50),(930,.014,'c04a3e',62)): wave(c,y,f_,col,300,300+min(1,u*1.5)*1420,t,a)
    return sc(Z(1.0,1.08),plain('24305a','121033'),F(1,many),tx('high and low together',960,180,66,'fbf3df',.2),amb=None)
def S21():
    def race(c,t,u):
        for y,col,lab,sp,f_ in ((420,'ffd166','HIGH: fast',1.6,.07),(760,'c04a3e','LOW: slower',.75,.016)):
            x=260+min(1,u*sp*.75)*1400; wave(c,y,f_,col,max(260,x-380),x,t,50); ell(c,x,y,44,44,col,8); text(c,lab,470,y-130,62,col)
        line(c,[(1680,250),(1680,900)],'fbf3df',12); text(c,'your ear',1680,960,52,'fbf3df')
    return sc(Z(1.0,1.05),plain('2b1f4a','1a1636'),F(1,race),amb='ticks')
def S22():
    def ear(c,t,u):
        ell(c,1400,560,170,230,cast.SKIN,14); curve(c,(1340,460),(1500,480),(1440,620),'d08a72',34); curve(c,(1360,560),(1310,640),(1410,660),'d08a72',26)
        for i in range(3):
            x=250+((u*1.3+i*.04)*900); 
            if x<1150: note(c,x,[330,560,790][i],2.0,['ffd166','e98a4a','c04a3e'][i])
            else: note(c,1150-i*30,[330,560,790][i],2.0,['ffd166','e98a4a','c04a3e'][i])
        text(c,'1st',1030,260,52,'ffd166'); text(c,'last',1030,900,52,'c04a3e')
    return sc(Z(1.0,1.08),plain('5a3850','3b2448'),F(1,ear),amb='chime')
def S23():
    def slide(c,t,u):
        k=min(1,u*1.4); pts=[(360+i*12, 300+520*(1-math.exp(-i/22.))) for i in range(int(100*k))]
        if len(pts)>1: line(c,pts,'ffd166',30); note(c,pts[-1][0],pts[-1][1]-30,1.8,'fbf3df')
        text(c,'one knock in',420,230,60,'fbf3df'); text(c,'a tune comes out',1300,950,60,'fbf3df')
        ell(c,250,330,40,32,'5a5266',8)
    return sc(Z(1.0,1.1),plain('1f4a5a','121033'),F(1,slide),amb='chime')
def S24(): return sc(Z(1.0,1.15,960,540,900,580),*pondnight(29,(1500,200)),Pp('eli',640,1045,1.4,'surprised','chin'),tx('who knocked?',1200,400,100,'ffd166',.4),F(1.2,snow(30,.4)),amb=None)
def S25(): return sc(Z(1.0,1.2,960,560,1000,420),L(.1,sky(NIGHT,True,(1500,230))),L(.6,hills('2c2550',860,60,31)),L(1,gnd(940,32)),Pp('thomas',560,1010,1.25,'calm','point'),F(1,lambda c,t,u:[line(c,[(700+i*150,640-i*40),(690+i*150,540-i*40-((t*50+i*20)%60))],'e07a5f',10,.8) for i in range(6) if u>.35]),tx('no clouds: warmth escapes',1150,290,58,'ffd98a',.4),amb='wind')
def S26():
    def shrink(c,t,u):
        k=min(1,u*1.3); w=1400-160*k
        box(c,960-w/2,520,w,170,'d6ecf6',14)
        for d in (-1,1):
            x=960+d*(w/2+80); poly(c,[(x,570),(x,640),(x-d*60,605)],'ffd166',6,1,3); line(c,[(x,605),(x+d*90,605)],'ffd166',20)
        therm(c,300,310,int(200-170*k),'4f7fb0','')
        if u>.65: line(c,[(960,515),(935,580),(980,620),(950,695)],'1d1420',12)
    return sc(Z(1.0,1.1),plain('2f4f73','1f2440'),F(1,shrink),tx('colder = smaller',1100,300,76,'fbf3df',.2),amb='ticks')
def S27(): return sc(Z(1.0,1.3,960,540,960,800),*pondnight(33),F(1,crack(520,760,.8,.05,seed=4)),F(1,crack(1350,780,.9,.4,seed=9)),F(1,crack(950,730,.6,.7,seed=12)),F(1,song(960,740,4,'8fc7cf',.3,.8)),tx('the night plays the pond',960,280,70,'fbf3df',.45),amb='wind')
def S28(): return sc(Z(1.2,1.0,800,600,960,540),*pondnight(35,(1400,240)),Pp('eli',760,1045,1.5,'worry','clasp'),F(1,lantern(1100,975,.9)),F(1.2,snow(70,.6)),amb=None)
def S29(): return sc(Z(1.0,1.1),L(.3,pondcut),F(1,lambda c,t,u:(fish(c,700+math.sin(t)*20,520,1.3,t=t),fish(c,1200,620,1.0,'d9b54a',True,t))),F(1,big('are they frozen too?',960,300,80,'ffd166',.2)),amb=None)
def S30(): return sc(Z(1.0,1.15,960,540,960,680),plain('f2eef8','cfc8e4'),F(1,lambda c,t,u:(curve(c,(560,640),(960,1100),(1360,640),'6a6490',16) if u>.1 else None, line(c,[(400,640),(1520,640)],'6a6490',16) if u>.3 else None, fish(c,900,780,.7,t=t) if u>.6 else None, line(c,[(1200+0,520),(1500,300)],'6b4330',20))),Pp('agnes',1620,1000,1.1,'happy','offer',flip=True),tx('a pond, drawn in snow',800,450,70,'2a1f2d',.2),amb='chime')
def S31():
    def heavy(c,t,u):
        k=min(1,u*1.4); therm(c,330,780,int(280-230*k),'4f7fb0','colder')
        y=420+360*k
        for i,x in enumerate((860,1120,1380)): ell(c,x,y+i*30,90,90,'4f7fb0' if k<.95 else '2f5f85',10)
        line(c,[(700,930),(1560,930)],'8c5a3c',20); text(c,'heavier... it sinks',1130,300,70,'fbf3df')
    return sc(Z(1.0,1.08),plain('3a2f63','1f2440'),F(1,heavy),amb='ticks')
def S32(): return sc(Z(1.0,1.12),plain('24466a','121033'),F(1,lambda c,t,u:(box(c,360,300,1200,620,'3f7a9a',16),box(c,360,700,1200,220,DEEP,0),[ell(c,520+i*300,720+i*0,0,0,'000000',0) for i in range(1)],text(c,'4 degrees: heaviest',960,830,70,'fbf3df'),[ell(c,520+i*220,700-min(1,u*1.5)*310+(i%2)*40,60,60,'bfe0e3',8) for i in range(5)])),tx('colder than 4: it rises',960,285,70,'ffd166',.3),amb='ticks')
def S33():
    def top(c,t,u):
        box(c,-100,370,2120,30+min(1,u*1.3)*90,'eaf6fb',8,6,9)
    return sc(Z(1.0,1.15,960,540,960,420),L(.3,pondcut),F(1,top),F(1,big('ice starts at the top',960,230,76,'ffd166',.35)),F(1,lambda c,t,u:fish(c,1000,900,.8,t=t)),amb=None)
def S34(): return sc(Z(1.0,1.1),plain('1f3a5f','121033'),F(1,lambda c,t,u:(ring6(c,620,560,260),[(ell(c,1220+i%5*110,400+i//5*110,42,42,'4f7fb0',7)) for i in range(20)],text(c,'ICE: open rings',620,290,56,'fbf3df'),text(c,'WATER: packed close',1440,290,56,'fbf3df'),text(c,'ice takes up MORE room',960,980,70,'ffd166',a=min(1,max(0,(u-.4)*4))))),amb='chime')
def S35():
    def life(c,t,u):
        fish(c,560+math.sin(t*.6)*30,900,1.1,t=t*.4); fish(c,1300,860,.8,'d9b54a',True,t*.4); frog(c,930,985,1.3)
        for i,(x,y) in enumerate(((760,860),(1520,780),(1060,900))): text(c,'z',x,y-((t*24+i*30)%80),56,'fbf3df')
    return sc(Z(1.0,1.3,960,540,960,780),L(.3,pondcut),F(1,life),F(1,big('a little above freezing',960,220,70,'fbf3df',.2)),amb=None)
def S36(): return sc(Z(1.0,1.1),L(.3,pondcut),F(1,lambda c,t,u:(fish(c,620+u*90,760,1.2,t=t*.3),fish(c,1200-u*70,930,.9,'d9b54a',True,t*.3))),F(1,lambda c,t,u:[ell(c,x,y,160-i*20,130-i*16,['f4b39a','9ac27a','e9a93a'][i],6) for i,(x,y) in enumerate(((1560,170),)) if u>.5]),F(1,big('waiting for spring',900,300,80,'ffd98a',.45)),amb='birds')
def S37():
    def speed(c,t,u):
        for y,lab,sp,col in ((420,'AIR',.09,'bfe0e3'),(760,'ICE',.9,'ffd166')):
            box(c,300,y-60,1360,120,'2a2450',10); x=330+min(1,u*sp*1.2)*1300; note(c,x,y+20,1.8,col); text(c,lab,180,y+20,70,'fbf3df')
        text(c,'about 10 times faster',960,300,70,'ffd166')
    return sc(Z(1.0,1.05),plain('3b2448','1a1636'),F(1,speed),amb='ticks')
def S38_(): pass
def S38(): return sc(Z(1.0,1.35,960,540,1000,720),*pondnight(37),L(1,jetty(1060,940)),Pp('eli',960,1040,1.2,'closed','chin',rot=12),F(1,crack(1600,790,.5,.2)),F(1,lambda c,t,u:note(c,1600-min(1,max(0,u-.25)*3)*470,800,1.3,'ffd166')),tx('wood first...',640,550,62,'ffd98a',.3),amb=None)
def S39(): return sc(Z(1.0,1.15,960,540,900,600),*night(39,(1600,200)),L(.6,village(PLUM,ROOF,900,141,True,.6)),L(1,gnd(930,40)),Pp('thomas',760,1020,1.2,'calm','down',move=(-200,0),anim='walk'),Pp('eli',1060,1020,1.3,'sad','down',move=(-200,0),anim='walk'),F(1,lantern(620,900,.8)),F(1.2,snow(90)),tx('I would have walked out there',1100,330,58,'fbf3df',.55),amb='wind')
def X40(): pass
def T0(): return sc(Z(1.0,1.2,960,540,960,620),L(.4,room('35476e'),window_in(150,180,420,430)),Pp('thomas',740,1010,1.35,'calm','offer'),Pp('eli',1160,1010,1.6,'sad','clasp',flip=True),amb='ticks')
def T1(): return sc(Z(1.0,1.18,960,540,700,760),L(.4,room('4d3a63','dots'),window_in(1260,180,420,420)),L(1,armchair(1350,960,'5f7a5a',1.4),table(1000,840,300),mug(950,816,'e9a93a',1.4),mug(1070,816,'c04a3e',1.4)),F(1,steam(1000,730)),Dg(560,1000,1.25,'sleep'),F(1,lambda c,t,u:boot(c,330,1000,1.3)),F(1,song(1470,480,2,'8fc7cf',0,.45)),amb='chime')
def T2(): return sc(Z(1.0,1.35,960,540,1150,700),*morning(51),L(1,gnd(880,52),lambda c:(box(c,1000,880,520,70,'8c8aa8',10),bottle(c,1260,880,1.1,True,True,26))),Pp('eli',560,990,1.35,'surprised','point'),tx('split!',1530,580,100,'8c2f2a',.55),amb='birds')
def T3():
    def q(c,t,u):
        bottle(c,960,880,1.6,True,True,20+6*math.sin(t*2))
        for i,(x,y) in enumerate(((420,420),(1500,380),(520,800),(1430,780))):
            if u>i*.18: text(c,'?',x,y,180,'ffd166')
    return sc(Z(1.0,1.15),plain('2b2350','121033'),F(1,q),amb=None)
def T4(): return sc(Z(1.0,1.1),L(.4,room('6b4a6a','stripes')),Pp('agnes',560,1020,1.4,'happy','offer'),F(1,lambda c,t,u:(ring6(c,1350,570,220,n=min(6,int(u*12))),text(c,'clue: rings of six',1350,300,60,'ffd166'))),L(1,table(880,860,260),mug(880,832,'e9a93a',1.4)),F(1,steam(880,720)),amb='chime')
def T5():
    def q(c,t,u):
        bottle(c,420,900,1.1,True,False); text(c,'>',720,720,120,'fbf3df'); text(c,'freezing night',720,840,44,'fbf3df'); bottle(c,1040,900,1.1,True,True,34)
        if u>.3: box(c,1340,330,480,500,'fbf3df',18); text(c,'WHAT',1580,440,70,'2a1f2d'); text(c,'HAPPENED?',1580,530,62,'2a1f2d'); text(c,'?',1580,760,200,'8c2f2a')
    return sc(Z(1.0,1.06),*night(55,(1650,190)),L(1,gnd(910,56)),F(1,q),F(1.2,snow(60)),amb='chime')
ALL=[globals()['S%d'%i] for i in [0,1,2,3,4,5,6,7,9,11,13,14,15,16,18,19,20,21,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39]]+[T0,T1,T2,T3,T4,T5]
CHAPTERS={0:'I.  The Pond That Sang',6:'II.  Stop at the Edge',12:'III.  One Small Pebble',19:'IV.  Who Knocked?',24:'V.  Under the Ice',31:'VI.  Listening',36:'VII.  The Bottle'}
MOODS=['mystery','mystery','playful','mystery','warm','warm','warm']
