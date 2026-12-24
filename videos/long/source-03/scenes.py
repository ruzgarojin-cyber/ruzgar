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
def S0(): return sc(Z(1.0,1.35,960,540,1060,640),*morning(3),L(1,gnd(760,4)),F(1,trail('mouse',line_pts(220,960,1180,840,11),1.5,True,.02,.5)),F(1,wings(1280,835,.9,at=.6)),F(1,big('?',1500,640,260,'8c2f2a',.7)),F(1.2,snow(70)),amb='wind')
def S1(): return sc(Z(1.5,1.15,1280,800,960,600),L(1,snowfield),F(1,trail('mouse',line_pts(100,760,1180,640,12),1.8,True,0,.001)),F(1,big('no more steps',1500,900,66,'6a6490',.45)),F(1.2,snow(60)),amb='wind')
def S2(): return sc(Z(1.0,1.18,960,540,780,620),L(.4,room('5a4a78','dots'),window_in(1050,170,560,470,DAWN)),Pp('eli',640,1000,1.6,'surprised','chin'),L(1,lambda c:(box(c,1150,880,620,70,'8c8aa8',8),ell(c,1430,880,150,26,'fbf7ee',6))),F(1,crumbs(1430,868,14,.45)),amb='birds')
def S3(): return sc(Z(1.0,1.1),L(.4,room('4d3a63')),Pp('eli',680,1000,1.55,'worry','clasp'),Pp('agnes',1300,1000,1.15,'calm','offer',flip=True,anim='breathe'),F(1,big('I fed somebody...',960,230,70,'ffd166',.05)),amb='ticks')
def S4(): return sc(Z(1.15,1.0),*morning(9),L(1,willow_house(1550,900,.55,True,False),gnd(890,6)),Pp('thomas',760,990,1.15,'happy','point'),F(1,lambda c,t,u:(box(c,1000,300,460,330,'fbf3df',14),text(c,'THE DAILY SNOW',1230,380,44,'2a1f2d'),[paw(c,1070+i*65,470+(i%2)*40,.38,False) for i in range(6) if u>i*.1],[line(c,[(1040,560+k*22),(1420,560+k*22)],'8a8a9a',6) for k in range(3)])),amb='birds')
def S5(): return sc(Z(1.0,1.2,960,540,960,700),L(1,snowfield),F(1,trail('mouse',line_pts(250,700,1650,660,12),1.4,True,0,.001)),
    F(1,lambda c,t,u:(c.save(),c.translate(1100,1250-ease_(u*1.3)*480),c.rotate(-14),box(c,-90,0,180,700,'2b2f3a',16),rrect(c,-120,-150,240,200,70,'3a2620',14),c.restore())),F(1,big('STOP! Look first.',960,400,84,'8c2f2a',.3)),amb=None)
def S6(): return sc(Z(1.0,1.15,960,540,800,640),L(.1,sky(DAY)),L(1,gnd(520,11)),F(1,trail('dog',line_pts(300,880,1080,700,6),1.8,False,0,.4)),Dg(1450,900,.95,'stand','happy',anim='hop'),F(1,big('claws!',520,620,84,'8c2f2a',.55)),amb='birds')
def S7(): return sc(Z(1.2,1.0,700,600,960,540),L(.1,sky(DAY,sun=(300,230))),L(.5,hills('c9c4da',700,70,13)),L(1,gnd(900,14)),Dg(960,1000,1.5,'stand','happy',anim='breathe'),F(1,lambda c,t,u:paw(c,1600,430,2.3,True,0)),F(1,big('DOG: claws show',560,300,70,'2a1f2d',.2)),amb='birds')
def S8(): return sc(Z(1.0,1.1),L(1,snowfield),F(1,lambda c,t,u:(paw(c,560,520,3.2,True,0),paw(c,1360,520,3.2,False,0) if u>.2 else None)),F(1,big('DOG',560,820,70,'2a1f2d')),F(1,big('CAT',1360,820,70,'2a1f2d',.2)),Pp('eli',960,1180,1.0,'surprised','chin',d=1.1,lower=False),amb=None)
def S9():
    def cat(c,t,u):
        k=u>.55; x,y=960,720
        curve(c,(x-200,y-60),(x-380,y-110),(x-330,y-300),'e08a3a',46); ell(c,x-30,y-80,210,120,'e08a3a',14); ell(c,x+190,y-190,105,92,'e08a3a',10)
        for d in (-1,1): poly(c,[(x+190+d*96,y-220),(x+190+d*84,y-340),(x+190+d*20,y-275)],'e08a3a',6)
        for d in (-1,1): curve(c,(x+190+d*38-18,y-200),(x+190+d*38,y-220),(x+190+d*38+18,y-200),'2a1f2d',8)
        ell(c,x+190,y-168,12,9,'8c2f2a',2)
        for px in (x-130,x+90):
            ell(c,px,y+20,62,40,'f0a45a',6)
            if k:
                for i in (-1,0,1): poly(c,[(px+i*28-9,y+48),(px+i*28,y+90),(px+i*28+9,y+48)],'fbf7ee',3)
        text(c,'claws tucked in' if not k else 'sharp for climbing!',960,940,70,'ffd98a')
    return sc(Z(1.0,1.15,960,540,1000,620),L(.3,lambda c:fill(c,'5a3850','2b1f3a')),F(1,cat),amb='chime')
def S10(): return sc(Z(1.0,1.2,960,540,1000,700),L(.1,sky(DAY)),L(.5,lambda c:[willow_tree(x,760,.55,'5a7a6a')(c) for x in range(100,2000,230)]),L(1,gnd(740,17)),F(1,trail('fox',line_pts(220,940,1700,850,15),1.0,False,.05,.7)),F(1,big('2 legs?',960,420,120,'8c2f2a',.6)),F(1.2,snow(60)),amb='wind')
def S11(): return sc(Z(1.0,1.1),L(.1,sky(DUSK,True)),L(.5,hills('6a5a80',720,70,18)),L(1,gnd(900,19)),F(1,trail('fox',line_pts(150,970,1100,960,9),1.0,False,0,.8)),F(1,lambda c,t,u:fox(c,400+u*900,940,1.15,t*7)),F(1,big('FOX',960,420,130,'ffd166',.25)),amb='wind')
def S12():
    def step(c,t,u):
        for i,x in enumerate((520,860,1200,1540)):
            paw(c,x,600,1.7,False)
            a=min(1,max(0,(u-.2-i*.14)*6))
            if a>0: ell(c,x,610,135,115,'d96a2b',0,.35*a)
        text(c,'front foot first...',740,840,56,'2a1f2d'); 
        if u>.5: text(c,'...back foot, same hole',1300,900,56,'8c2f2a')
    return sc(Z(1.0,1.1),L(1,snowfield),F(1,step),amb='ticks')
def S13(): return sc(Z(1.0,1.15,960,540,900,620),L(.1,sky(GREY)),L(.5,hills('c9c4da',660,80,20)),L(1,gnd(780,21)),Pp('thomas',560,1010,1.15,'worry','down',move=(-260,0),anim='walk'),Pp('eli',1060,1010,1.3,'surprised','point'),F(1,lambda c,t,u:fox(c,1550,900,.7,t*4)),F(1,big('save strength + stay quiet',960,260,60,'2a1f2d',.5)),F(1.2,snow(150)),amb='wind')
def S14(): return sc(Z(1.0,1.3,960,540,900,780),L(.4,room('3b3060',None),willow_house(1600,900,.01)),L(1,gnd(640,22)),F(1,trail('mouse',line_pts(300,900,1500,830,9),2.0,True,.1,.8)),Pp('eli',520,1000,1.1,'happy','point'),F(1,big('hop... hop...',1200,460,80,'ffd98a',.3)),amb='chime')
def S15(): return sc(Z(1.0,1.1),L(1,snowfield),F(1,lambda c,t,u:[curve(c,(300+i*300,620),(450+i*300,660),(590+i*300,620),INK,16) for i in range(4) if u>i*.1]),F(1,lambda c,t,u:[mousep(c,300+i*300,620,3.2) for i in range(5) if u>i*.1]),F(1,M_(560,930,1.5,move=700,bob=26)),F(1,big('the tail line',960,320,80,'8c2f2a',.3)),amb=None)
def S16(): return sc(Z(1.0,1.2,900,600,1150,650),*morning(23),L(1,gnd(720,24)),F(1,trail('mouse',line_pts(100,980,1600,800,14),1.3,True,0,.9)),Pp('eli',320,900,1.0,'worry','down',move=(0,800),anim='walk'),F(1,M_(1150,720,.6,move=360,bob=30)),amb='ticks')
def S17(): return sc(Z(1.0,1.45,960,540,1200,700),L(1,snowfield),F(1,trail('mouse',line_pts(100,820,1100,720,9),1.7,True,0,.25)),F(1,wings(1180,715,1.5,at=.5)),amb=None)
def S18(): return sc(Z(1.3,1.0,960,700,960,540),L(.1,lambda c:fill(c,'121033','3b2448')),F(1,lambda c,t,u:owl(c,960,820,1.5,0,min(1,u*2))),F(1,big('WINGS',960,1000,130,'ffd98a',.2)),amb=None)
def S19(): return sc(Z(1.0,1.15,960,540,1100,500),*night(25,(400,230)),L(.6,bighill(1500,420)),L(.9,willow_tree(1250,930,1.1,'2f4a48'),gnd(930,26)),F(.95,lambda c,t,u:owl(c,1250,560,.75,math.sin(t*.8)*.5)),Pp('thomas',560,1010,1.1,'worry','point'),F(1.2,snow(80)),amb='wind')
def S20(): return sc(Z(1.0,1.1),*night(27,(1600,220)),L(1,gnd(880,28)),F(1,lambda c,t,u:owl(c,-200+u*1900,620+math.sin(u*3)*60,1.0,0,.5+.5*math.sin(t*3))),F(1,M_(1500,940,.8)),F(1,big('. . .',520,300,160,'fbf3df',.3)),amb=None)
def S21():
    def comb(c,t,u):
        curve(c,(380,760),(900,330),(1600,360),'8a6a4a',150); line(c,[(380,760),(700,560),(1100,420),(1600,360)],'5a3f2c',14)
        for i in range(34):
            f=i/33; x=(1-f)**2*380+2*(1-f)*f*900+f*f*1600; y=(1-f)**2*760+2*(1-f)*f*330+f*f*360-70
            if u>f*.5: poly(c,[(x-16,y+8),(x-30,y-52),(x+10,y)],'d9c4a0',4,1,i+1)
        text(c,'front edge: a tiny comb',700,230,64,'fbf3df')
    return sc(Z(1.0,1.15,960,540,860,480),L(.3,lambda c:fill(c,'2f4f73','1f2440')),F(1,comb),amb='chime')
def S22():
    def air(c,t,u):
        curve(c,(300,640),(900,420),(1500,520),'8a6a4a',130)
        for i in range(40):
            f=i/39; x=(1-f)**2*300+2*(1-f)*f*900+f*f*1500; y=(1-f)**2*640+2*(1-f)*f*420+f*f*520+60
            line(c,[(x,y),(x+14+math.sin(t*5+i)*8,y+70)],'d9c4a0',9)
        for k in range(5):
            y=260+k*46
            curve(c,(200+(t*260+k*170)%900,y),(330+(t*260+k*170)%900,y-26),(460+(t*260+k*170)%900,y),'cfe6ee',7,.6)
        text(c,'back edge: a soft fringe',960,900,70,'fbf3df')
    return sc(Z(1.05,1.0),L(.3,lambda c:fill(c,'3a2f63','1f2440')),F(1,air),amb='wind')
def S23(): return sc(Z(1.0,1.35,960,540,960,620),L(.1,sky(GREY)),L(.5,hills('c9c4da',690,60,29)),L(1,gnd(880,30)),Pp('eli',960,1030,1.8,'sad','clasp',anim='shiver'),F(1,crumbs(1500,950,8)),F(1.2,snow(110)),amb='wind')
def S24(): return sc(Z(1.0,1.15),L(.1,sky(DUSK)),L(.5,hills('8a7aa0',680,60,31)),L(1,gnd(890,32)),Pp('agnes',780,1010,1.3,'calm','offer'),Pp('eli',1200,1010,1.35,'sad','down',flip=True),F(1,lambda c,t,u:(ell(c,1600,300,170,150,'fbf3df',10),owl(c,1600,420,.55,0,0))),F(1.2,snow(70)),amb=None)
def S25(): return sc(Z(1.0,1.2,960,540,1000,520),*morning(33),L(1,gnd(880,34)),Pp('thomas',960,1010,1.35,'calm','chin'),F(1,big('not finished yet...',440,380,70,'2a1f2d',.3)),amb='ticks')
def S26():
    def clues(c,t,u):
        for i,(s,ok) in enumerate((('2 wing marks',True),('claw scratches',True),('blood',False),('fur',False))):
            if u>i*.17:
                y=270+i*120; box(c,1230,y-60,560,96,'fbf3df',12,2,i+3); text(c,s,1540,y+6,44,'2a1f2d')
                if ok: line(c,[(1260,y-14),(1285,y+12),(1325,y-34)],'3f7d4a',13)
                else: line(c,[(1265,y-34),(1315,y+12)],'c04a3e',13); line(c,[(1315,y-34),(1265,y+12)],'c04a3e',13)
    return sc(Z(1.0,1.08,960,540,900,560),L(1,snowfield),F(1,trail('mouse',line_pts(80,620,520,580,5),1.7,True,0,.001)),F(1,wings(660,575,1.35,True)),F(1,clues),amb='ticks')
def S27():
    def tuft(c,t,u):
        ell(c,1350,800,70,52,'3b3560',0)
        for i in range(19):
            x=1240+i*13; curve(c,(x,790),(x+(i-9)*5,690),(x+(i-9)*14+math.sin(t*2+i)*7,610+(i%4)*24),'c2a24a',9)
    return sc(Z(1.0,1.6,960,540,1350,760),L(.1,sky(DAY)),L(.5,hills('c9c4da',560,60,35)),L(1,gnd(700,36)),F(1,tuft),Dg(880,960,1.15,'stand','calm',move=(-500,0),anim='walk'),F(1,big('sniff sniff',1180,480,80,'8c2f2a',.35)),amb='birds')
def S28(): return sc(Z(1.0,1.25,960,540,960,500),L(.1,sky(DAWN)),L(1,gnd(900,37)),Pp('thomas',560,1010,1.2,'calm','offer'),Pp('eli',1140,1010,1.6,'surprised','clasp'),F(1,big('shhh...',960,260,110,'fbf3df',.3)),F(1,lambda c,t,u:ell(c,1600,930,56,30,'3b3560',0)),amb=None)
def S29():
    def rings(c,t,u):
        for k in range(3):
            f=(t*1.1+k/3)%1; curve(c,(960-120-f*260,520-f*60),(960,470-f*220),(960+120+f*260,520-f*60),'e9a93a',11,1-f)
    return sc(Z(1.3,1.0,960,700,960,540),L(1,underground),F(1,rings),F(1,M_(960,720,1.5,bob=10)),F(1,big('scritch... scratch...',960,340,76,'fbf3df',.2)),amb='chime')
def S30():
    def dive(c,t,u):
        k=min(1,u*1.6)
        mouse(c,620+k*330,380+k*340,1.0)
        owl(c,900+max(0,u-.45)*900,420-max(0,u-.45)*400,.75,0,.5+.5*math.sin(t*6))
    return sc(Z(1.0,1.1),L(1,underground),F(1,dive),amb='wind')
def S31(): return sc(Z(1.0,1.18,960,540,860,720),L(1,underground),F(1,M_(330,880,.85,move=420,bob=14)),F(1,M_(1330,760,.75,True,bob=6)),F(1,M_(1150,580,.6)),F(1,lambda c,t,u:[text(c,s,x,y,46,'2a1f2d') for i,(s,x,y) in enumerate((('bedroom',1170,460),('pantry',1450,620),('long roads',520,610))) if u>.3+i*.17]),F(1.2,snow(60)),amb='chime')
def S32():
    def therm(c,x,h,col,lab,temp):
        box(c,x-60,300,120,500,'fbf3df',14); ell(c,x,800,90,90,'fbf3df',10); rrect(c,x-22,760-h,44,h,20,col,0); ell(c,x,800,60,60,col,0); text(c,lab,x,285,56,'fbf3df'); text(c,temp,x,970,56,'fbf3df')
    def air(c,t,u):
        r=random.Random(9)
        for i in range(60): ell(c,r.uniform(620,1300),r.uniform(560,880)+math.sin(t*2+i)*7,r.uniform(10,26),r.uniform(10,22),'bfe0e3',0,.9)
    return sc(Z(1.0,1.08),L(.3,lambda c:fill(c,'2f4f73','1f2440')),L(1,lambda c:box(c,580,520,760,400,'eeeaf6',16)),F(1,air),F(1,lambda c,t,u:(therm(c,300,60+min(1,u*2)*30,'4f7fb0','above','very cold'),therm(c,1620,90+min(1,u*2)*240,'c04a3e','under','milder'))),F(1,big('trapped air',960,470,70,'ffd98a',.2)),amb='ticks')
def S33():
    def blanket(c,t,u):
        curve(c,(100,700),(960,430),(1820,700),'fbf7ee',190)
        for i,x in enumerate((520,960,1400)):
            mouse(c,x,860,.75,i==2); text(c,'z',x+110,700-((t*40+i*30)%90),60,'fbf3df')
    return sc(Z(1.0,1.12,960,540,960,620),*night(39,(1650,220)),L(1,lambda c:box(c,-M,730,W+2*M,600,'3b3560',14)),F(1,blanket),F(1.2,snow(170)),amb='wind')
def S34(): return sc(Z(1.0,1.5,960,540,1270,520),L(.1,sky(('4a566e','8a9ab8'))),L(1,gnd(930,40)),Pp('eli',700,1030,1.55,'surprised','offer'),F(1,flakes(1320,500,260,'fbf7ee')),F(1,big('6 sides',1320,880,90,'ffd166',.4)),F(1.2,snow(90)),amb='chime')
def S35():
    def water(c,t,u):
        pts=[(620+math.cos(i*math.pi/3)*240,540+math.sin(i*math.pi/3)*240) for i in range(6)]
        for i in range(6):
            a,b=pts[i],pts[(i+1)%6]
            if u>i*.08: line(c,[a,b],'fbf3df',14)
        for i,(x,y) in enumerate(pts):
            if u>i*.08: ell(c,x,y,56,56,'4f7fb0',8); ell(c,x-52,y+30,26,26,'fbf7ee',5); ell(c,x+52,y+30,26,26,'fbf7ee',5)
    return sc(Z(1.0,1.1),L(.3,lambda c:fill(c,'24305a','121033')),F(1,water),F(1,flakes(1420,540,270,'bfe0e3')),F(1,big('water in rings of six',960,970,66,'ffd98a',.3)),amb='chime')
def S36():
    def hedge(c):
        for x in range(1100,2100,120): ell(c,x,700,130,170,'2f5a48',12)
    def seeds(c,t,u):
        r=random.Random(4)
        for i in range(26):
            if u>i*.02: ell(c,1350+r.uniform(-130,130),852+r.uniform(-10,8),9,7,'5a3826',3)
    return sc(Z(1.0,1.12,960,540,1150,640),*morning(41),L(.95,hedge),L(1,gnd(930,42),table(1350,890,360)),Pp('agnes',760,1020,1.2,'happy','offer'),Pp('eli',520,1020,1.35,'happy','hold'),F(1,seeds),amb='birds')
def S37():
    def hedge(c):
        for x in range(-100,900,120): ell(c,x,640,130,190,'2f5a48',12)
    def bird(c,t,u):
        r=random.Random(4)
        for i in range(20): ell(c,520+r.uniform(-120,120),812+r.uniform(-8,8),9,7,'5a3826',3)
        if u>.15: mouse(c,400,822,.45)
    return sc(Z(1.0,1.1,960,540,860,620),L(.1,sky(DUSK)),L(.8,hedge),L(1,gnd(930,43),table(520,850,360)),F(1,bird),Dg(1320,1000,1.2,'stand','calm',anim='breathe'),F(1,big('not for you!',1320,430,76,'ffd98a',.5)),amb='birds')
def S38():
    def post(c): box(c,1230,640,120,380,'5a3826',12); box(c,1200,610,180,44,'7a5a46',10)
    return sc(Z(1.0,1.35,960,540,1200,450),*night(44,(380,240)),L(.9,lambda c:nightwindow(190,460,460,400)(c),post),F(.9,lambda c,t,u:cast_eli(c,u)),L(1,gnd(980,45)),F(1,O_(1290,610,.95,turn=1.0)),F(1.2,snow(70)),amb='ticks')
def cast_eli(c,u):
    c.save(); c.clipRect(skia.Rect.MakeXYWH(190,460,460,400)); lane_people(c,'eli',420,1130,1.25,'closed' if u>.7 else 'calm'); c.restore()
def S39(): return sc(Z(1.2,1.0,900,500,960,540),*night(46,(1550,220)),L(1,lambda c:(box(c,1330,700,120,380,'5a3826',12),box(c,1300,670,180,44,'7a5a46',10)),gnd(960,47)),Pp('eli',560,1030,1.5,'happy','wave'),F(1,lambda c,t,u:owl(c,1390+max(0,u-.5)*700,670-max(0,u-.5)*650,.95,0,(.5+.5*math.sin(t*4)) if u>.5 else 0)),F(1,big('Good night.',600,280,90,'fbf3df')),F(1.2,snow(60)),amb=None)
def rset(c,x,y,a):
    for d in (-1,1): ell(c,x+150,y+d*56,62,32,INK,0,a); ell(c,x-60,y+d*26,26,24,INK,0,a)
def S40():
    def tr(c,t,u):
        for i in range(4):
            if u>i*.16: rset(c,340+i*400,700-i*26,1)
    return sc(Z(1.0,1.15,960,540,960,620),L(1,snowfield),F(1,tr),F(1,big('a new story in the snow',960,300,76,'2a1f2d')),amb='birds')
def S41():
    def q(c,t,u):
        for k,x in enumerate((620,)): rset(c,x-40,610,1)
        text(c,'back feet',760,790,52,'8c2f2a'); text(c,'front feet',520,500,52,'8c2f2a')
        if u>.45:
            box(c,1080,330,620,520,'fbf3df',18); text(c,'WHO CAME',1390,450,68,'2a1f2d'); text(c,'TO DINNER?',1390,540,68,'2a1f2d'); text(c,'?',1390,760,200,'8c2f2a')
    return sc(Z(1.0,1.08),L(1,snowfield),F(1,q),Pp('thomas',260,1180,.9,'happy','point',lower=False),amb='chime')

ALL=[globals()['S%d'%i] for i in list(range(0,13))+list(range(14,20))+list(range(21,42))]
CHAPTERS={0:'I.  The Line That Stops',4:'II.  Reading the Snow',13:'III.  A Tiny Visitor',18:'IV.  Silent Wings',23:'V.  The Last Word',32:'VI.  Six Sides',36:'VII.  Who Came to Dinner?'}
MOODS=['mystery','playful','playful','mystery','warm','warm','warm']
