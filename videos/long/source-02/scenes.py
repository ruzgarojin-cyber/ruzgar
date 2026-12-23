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

def S0(): return sc(Z(1.0,1.5,960,540,1360,420),*night(2,(260,240)),L(.6,bighill()),F(.6,beacon(1350,330,'SOS',190,delay=.3)),L(1,snowground(940),willow_house(360,960,.5)),F(1,flame(360,845,.4,240)),F(1.2,snow(90)),F(1,big('9:00',1050,560,150,'ffd166',.05)),amb='wind')
def S1(): return sc(Z(1.0,1.15,960,540,1150,450),L(.4,room(),nightwindow(880,200,760,480)),F(.4,beacon(1352,373,'SOS',110)),Pp('eli',520,1010,1.55,'surprised','hold'),L(1,mug(560,860,'e9a93a',1.4)),F(1,steam(560,750)),amb='ticks')
def S2():
    def mugs(c,t,u): pass
    return sc(Z(1.1,1.0),L(.4,room('6b4a6a','dots'),nightwindow(1330,210,380,420)),F(.4,beacon(1565,362,'SOS',80)),L(.85,armchair(560,940,'8a4f66',1.45)),Pp('agnes',560,990,1.15,'calm','offer',anim='breathe'),Pp('eli',1070,995,1.3,'worry','point'),Dg(1600,1000,.75,'sleep'),amb='ticks')
def S3():
    def spill(c,t,u):
        k=min(1,u*3); c.save(); c.translate(1180,812); c.rotate(95*k); rrect(c,-40,-70,80,74,16,'2f6f73',7); c.restore()
        if k>.5:
            a=min(1,(u-.17)*2); poly(c,[(1190,820),(1190+260*a,806),(1190+300*a,836),(1190+90*a,858)],'5a2f22',0,6,4)
            for i in range(4): ell(c,1430+i*14,830+((t*170+i*40)%130),8,14,'5a2f22',0)
    return sc(Z(1.0,1.22,960,540,800,450),L(.4,room('35476e',None),clockface(1620,280,110,9,1)),Pp('thomas',700,1150,1.7,'surprised','up',lower=False,anim='shiver'),L(1,table(1200,840,640)),F(1,spill),amb=None)
def S4():
    def waves(c,t,u):
        for k,col in enumerate(['4f8f9a','3a7585','2a5d70']):
            poly(c,[(-M,H+M),(-M,700+k*110)]+[(x,700+k*110+math.sin(x/190+t*(1.2+k*.3)+k)*34) for x in range(-M,W+M,120)]+[(W+M,H+M)],col,14,3,k+5)
    def ship(c,t,u):
        c.save(); c.translate(1330+u*120,690+math.sin(t*1.4)*12); c.rotate(math.sin(t*1.1)*3)
        poly(c,[(-260,-60),(260,-60),(190,50),(-200,50)],'c04a3e',12); box(c,-90,-190,190,130,'fbf3df',8); box(c,-10,-300,54,110,'2a2440',6); c.restore()
        for i in range(3):
            f=(t*.3+i/3)%1; ell(c,1350+u*120-f*200,400-f*130,30+f*50,24+f*36,'e9e4f2',0,.8*(1-f))
    def radio(c):
        box(c,180,560,440,300,'8c5a3c',20); ell(c,310,710,90,90,'2a1f2d',8); ell(c,310,710,62,62,'b9875a',0)
        for i in range(3): ell(c,470+i*55,640,20,20,'f2c14e',4)
        line(c,[(560,560),(660,330)],'c9c2c4',12)
    return sc(Z(1.0,1.12),L(.1,sky(DUSK,True)),F(.6,ship),F(.8,waves),L(1,radio),Pp('tom',760,1150,1.35,'calm','chin',d=1.05,lower=False),amb='sea')
def S5(): return sc(Z(1.0,1.1),L(.2,lambda c:fill(c,'121033','2b2350')),F(1,lambda c,t,u:[glow(c,960,330,420,'ffe27a',.6 if lit('SOS',t) else .06),ell(c,960,330,80,80,'fff2b0' if lit('SOS',t) else '4a3b6e',10)]),
    F(1,lambda c,t,u:[marks(c,x,700,k,1.1,'ffd166') for i,(x,k) in enumerate(((420,'...'),(960,'---'),(1500,'...'))) if u>i*.25]),amb=None)
def S6(): return sc(Z(1.0,1.08),L(.3,lambda c:fill(c,'7a2f3c','3b2448')),F(1,cards((('S','...',420),('O','---',960),('S','...',1500)),520,1.15,(0,.12,.24))),Pp('thomas',250,1270,1.15,'worry','point',d=1.1,lower=False),amb='chime')
def S7():
    def scr(c,t,u):
        if u<.55:
            box(c,620,250,900,170,'fbf3df',14); text(c,'SAVE OUR SHIP ?',1070,360,82,'2a1f2d')
        else:
            box(c,620,250,900,170,'fbf3df',14); text(c,'SAVE OUR SHIP',1070,360,82,'8a8a9a'); line(c,[(690,330),(1450,330)],'c04a3e',20)
    return sc(Z(1.0,1.1,960,540,960,480),L(.4,room('2f4f73','dots')),F(.8,scr),Pp('eli',430,1010,1.5,'surprised','chin'),Pp('thomas',1520,1020,1.2,'calm','offer',flip=True,anim='headshake'),amb=None)
def S8():
    def storm(c,t,u):
        for k,col in enumerate(['35476e','283a60']):
            poly(c,[(-M,H+M),(-M,740+k*120)]+[(x,740+k*120+math.sin(x/140+t*3+k*2)*66) for x in range(-M,W+M,100)]+[(W+M,H+M)],col,16,4,k+15)
        c.save(); c.translate(960,700+math.sin(t*2.2)*40); c.rotate(math.sin(t*1.8)*9); poly(c,[(-280,-40),(280,-40),(200,70),(-210,70)],'8c2f2a',12); box(c,-20,-330,26,290,'5a3826',8); c.restore()
        if lit('SOS',t): glow(c,967,360,230,'ffe27a',.8); ell(c,967,370,26,26,'fff2b0',0)
    return sc(Z(1.0,1.15,960,540,960,450),L(.1,sky(('1b2036','4a566e'))),L(.2,cloud(380,260,1.8,'6b7488'),cloud(1500,220,2.1,'5a6378')),F(1,storm),F(1.2,rain),L(1.3,lambda c:(box(c,1430,200,330,100,'fbf3df',12),text(c,'1906',1595,278,80,'2a1f2d'))),amb='rain')
def S9(): return sc(Z(1.25,1.0,500,380,960,540),*night(21,(1700,200)),L(.6,bighill(1300,340)),F(.6,beacon(1250,340,'SOS',130)),L(1,snowground(900,5),lambda c:None),
    F(1,lambda c,t,u:text(c,'?',600,620,420,'ffd166',a=min(1,u*2))),F(1.2,snow(260,2.0)),amb='wind')
def S10(): return sc(Z(1.0,1.2,960,540,960,560),L(1,wood,lambda c:notebook(c,960,590),lambda c:(text(c,'MORSE',690,500,86,'2a1f2d'),text(c,'CODE',690,610,86,'2a1f2d'),marks(c,1230,480,'.-',.9,'2f4f8a'),marks(c,1230,590,'-...',.7,'2f4f8a'),marks(c,1230,700,'-.-.',.7,'2f4f8a'))),
    F(1.1,lambda c,t,u:hand(c,1560-u*60,960-u*40,-30,'24596b',.75)),amb='ticks')
def S11():
    def two(c,t,u):
        on=int(t*1.4)%2
        ell(c,520,500,110,110,'ffd166',14); text(c,'DOT',520,730,90,'fbf3df')
        if u>.35: rrect(c,1020,400,640,200,100,'e07a5f',14); text(c,'DASH',1340,730,90,'fbf3df')
    return sc(Z(1.0,1.08),L(.3,lambda c:fill(c,'2f4a5e','1d2c40')),F(1,two),amb='chime')
def S12():
    def race(c,t,u):
        p=(t%2.4)/2.4
        text(c,'DOT',300,430,90,'fbf3df'); text(c,'DASH',300,700,90,'fbf3df')
        rrect(c,480,372,1200,70,35,'241d4a',6); rrect(c,480,642,1200,70,35,'241d4a',6)
        rrect(c,480,372,min(1,p*3)*330+10,70,35,'ffd166',6); rrect(c,480,642,min(1,p)*990+70,70,35,'e07a5f',6)
        if u>.4: text(c,'1',830,340,90,'ffd166'); text(c,'3',1520,610,90,'e07a5f')
    return sc(Z(1.0,1.06),L(.3,lambda c:fill(c,'4a2f5e','2b2148')),F(1,race),Pp('eli',960,1220,1.1,'surprised','down',lower=False),amb='ticks')
def S13(): return sc(Z(1.0,1.1),L(.3,lambda c:fill(c,'2f6f73','1f4a52')),F(1,cards((('E','.',600),('T','-',1330)),500,1.4,(0,.3))),F(1,lambda c,t,u:text(c,'Why so short?',960,900,90,'ffd166',italic=True,a=min(1,max(0,(u-.6)*4)))),amb=None)
def S14():
    def bars(c,t,u):
        data=[('E',12.7),('T',9.1),('A',8.2),('O',7.5),('I',7.0),('N',6.7),('Z',.1)]
        box(c,240,210,1440,720,'fbf3df',20)
        for i,(k,v) in enumerate(data):
            g=min(1,max(0,u*2.2-i*.1)); h=max(8,v*40*g); x=330+i*190
            box(c,x,820-h,130,h,'c04a3e' if i<2 else '9fb4c8',8,2,i+2); text(c,k,x+65,900,70,'2a1f2d')
        text(c,'letters in English text',960,290,56,'2a1f2d',italic=True)
    return sc(Z(1.0,1.08,960,540,860,560),L(.3,lambda c:fill(c,'5a3850','3b2448')),F(1,bars),amb='chime')
def S15():
    def mess(c,t,u):
        r=random.Random(4)
        for i in range(int(u*30)):
            x=r.uniform(950,1800); y=r.uniform(220,620)
            if r.random()<.5: ell(c,x,y,20,20,'ffd166',5)
            else: rrect(c,x-55,y-18,110,36,18,'e07a5f',5)
        if u>.55: box(c,900,660,900,140,'fbf3df',14); text(c,'mind the gaps',1350,755,76,'2a1f2d',italic=True)
    return sc(Z(1.0,1.1),L(.4,room('3f4f73','stripes')),Pp('eli',420,1060,1.65,'worry','hold'),F(1.05,flasher(560,790,'TOPEG',1.0,-25)),F(1,mess),Pp('thomas',140,1000,.9,'happy','point',d=.6),amb='ticks')
def S16(): return sc(Z(1.3,1.0,1380,420,960,540),*night(31,(280,230)),L(.6,bighill(1380,300)),F(.6,beacon(1320,305,'HELP',210,delay=.25)),L(1,snowground(920,8),willow_tree(300,950,.9,'2f4a48')),F(1.2,snow(120)),F(1,big('!',960,520,300,'e07a5f',.5)),amb='wind')
def S17(): return sc(Z(1.0,1.12),L(1,wood,lambda c:notebook(c,960,600,1300,660)),F(1,lambda c,t,u:[marks(c,635,470,'....',1.15,'c04a3e',int(u*8)+1),text(c,'H',635,720,200,'2a1f2d') if u>.55 else None]),
    F(1.1,lambda c,t,u:hand(c,1330-u*160,930-u*60,-42,'2f6f73',.8)),amb='ticks')
def S18(): return sc(Z(1.0,1.1),L(.3,lambda c:fill(c,'2b2350','5a3d6e')),F(1,cards((('E','.',560),('L','.-..',1250)),500,1.3,(.02,.45))),Pp('eli',140,1150,1.1,'surprised','point',d=1.1,lower=False),amb='chime')
def S19():
    def word(c,t,u):
        if u<.45: card(c,960,520,'P','.--.',1.35,int(u*14)+1)
        else:
            for i,(k,code) in enumerate((('H','....'),('E','.'),('L','.-..'),('P','.--.'))):
                x=330+i*420; box(c,x-190,330,380,420,'fbf3df',16,3,i+9); text(c,k,x,570,210,'8c2f2a'); marks(c,x,680,code,.55,'2a1f2d')
    return sc(Z(1.0,1.14),L(.3,lambda c:fill(c,'7a2f3c','2b1830')),F(1,word),amb='chime')
def S20(): return sc(Z(1.0,1.15,960,540,860,500),L(.1,sky(('1b2036','4a566e'))),L(.3,hills('33355a',720,70,41)),L(.7,pole(1620,930),wire(((1620,450),(1300,640),(960,830)))),L(1,snowground(920,9),pole(820,960,True)),
    F(1,lambda c,t,u:[curve(c,(1060,800),(1090+math.sin(t*3)*30,900),(1010+math.sin(t*3)*50,960),'0d0a18',7)]+([ell(c,1060+i*30,790-i*26+math.sin(t*20+i)*8,7,7,'ffe27a',0) for i in range(3)] if int(t*3)%2 else [])),
    L(1,lambda c:(box(c,110,520,420,420,'6b4330',14),rrect(c,170,600,300,130,50,'2a2440',12),text(c,'...',320,520+190,80,'8a8a9a'))),Pp('thomas',640,1010,1.0,'worry','chin'),F(1.2,snow(200,2.2)),amb='wind')
def S21(): return sc(Z(1.0,1.18,960,540,760,480),L(.4,room('6b4a6a','dots'),nightwindow(1180,200,520,460)),F(.4,beacon(1502,366,'HELP',90)),Pp('agnes',660,1180,1.85,'calm','clasp',lower=False,anim='breathe'),amb='ticks')
def S22():
    def out(c):
        box(c,300,110,1320,800,'6b4330',22); c.save(); c.clipRect(skia.Rect.MakeXYWH(345,155,1230,710)); sky(NIGHT,True)(c); bighill(1280,330)(c); c.restore()
        line(c,[(960,155),(960,865)],'6b4330',18); box(c,240,880,1440,60,'8c5a3c',14)
    def beam(c,t,u):
        on=lit('UU',t)
        if on: poly(c,[(690,700),(1230,300),(1330,400)],'ffe27a',0,2,a=.25)
        torch(c,610,745,on,-30,1.25)
    return sc(Z(1.0,1.12),L(.5,out),F(1,beam),Pp('eli',330,1270,1.6,'worry','hold',d=1.05,lower=False),F(1.1,lambda c,t,u:[marks(c,960,1000,'..-',.8,'ffd166') if u>.3 else None]),amb=None)
def S23():
    def earth(c,t,u):
        glow(c,960,560,420,'4aa3ff',.35); ell(c,960,560,230,230,'3a7585',18)
        for x,y,rx,ry in ((900,490,90,60),(1040,620,70,90),(880,660,50,30),(1060,460,40,28)): ell(c,x,y,rx,ry,'7fa46a',4)
        for i in range(26):
            a=t*7.0-i*.11; ell(c,960+math.cos(a)*420,560+math.sin(a)*170,18-i*.6,18-i*.6,'ffe27a',0,1-i/28)
        if u>.45: text(c,'more than 7 laps in 1 second',960,950,66,'fbf3df')
    return sc(Z(1.0,1.1),L(.1,sky(('0b0a22','1d1a44'),True)),F(1,earth),amb='chime')
def S24():
    def fly(c,t,u):
        k=min(1,u*3.5); x=470+(1420-470)*k; y=760+(330-760)*k
        line(c,[(470,760),(x,y)],'ffe27a',14,.8); glow(c,x,y,90,'ffe27a',.8)
    return sc(Z(1.0,1.1),*night(51,(250,220)),L(.6,bighill(1440,320)),F(.6,fly),F(.6,beacon(1420,330,'E',120,stop=.62)),L(1,snowground(920,11),willow_house(440,950,.6)),F(1,flame(440,812,.45,280)),amb=None)
def S25():
    def count(c,t,u):
        n=min(10,int(u*11)); text(c,str(n) if n else '',960,560,330,'fbf3df',a=.9)
    return sc(Z(1.0,1.15),L(.4,room('241d3f',None),nightwindow(330,200,1260,500)),F(.6,count),Pp('eli',330,1150,1.4,'worry','clasp',lower=False),Pp('agnes',1600,1170,1.35,'worry','clasp',lower=False),amb='ticks')
def S26(): return sc(Z(1.15,1.0,1100,480),*night(61,(300,200)),L(.6,bighill(1330,310)),F(.6,lambda c,t,u:(glow(c,1290,320,120,'ffb347',.55 if lit('L',t*.6) else .05))),L(1,snowground(930,12)),
    F(1,cards((('L','.-..',420),('E','.',830),('G','--.',1240)),690,.75,(.2,.45,.65))),F(1.2,snow(150,1.6)),amb='wind')
def S27():
    def thermo(c):
        rrect(c,190,230,120,520,60,'fbf3df',14); ell(c,250,760,90,90,'fbf3df',12); ell(c,250,760,60,60,'4a7ab5',0); box(c,230,620,40,110,'4a7ab5',0); text(c,'-12°',250,200,80,'fbf3df')
        for i in range(8): line(c,[(280,300+i*52),(310,300+i*52)],'2a1f2d',6)
    return sc(Z(1.0,1.15,960,540,700,500),L(.1,sky(('15183a','35476e'),True)),L(.35,hills('2c3a60',720,90,71)),L(.6,bighill(520,380,'1f2448')),L(1,snowground(930,13),thermo),Pp('thomas',1120,1140,1.6,'worry','chin',lower=False),F(1.2,snow(180,1.8)),amb='wind')
def S28():
    def dark(c):
        fill(c,'0e0c24','1c1838'); house(c,620,900,680,560,'2a2450','1a1636',False,0,9)
        box(c,890,620,140,280,'3a2a52',8); box(c,-M,900,W+2*M,300,'cfc8e0',10)
    def knock(c,t,u):
        if u>.5 and int(t*4)%2: text(c,'knock  knock',1330,560,58,'fbf3df',italic=True)
    return sc(Z(1.3,1.0,960,700,960,540),L(.5,dark),L(1,stop_sign(380,930),lambda c:bus(c,1700,940,.8)),Pp('eli',820,960,1.05,'worry','point'),F(1,knock),F(1.2,snow(120)),amb='wind')
def S29(): return sc(Z(1.0,1.35,960,540,1280,420),L(.4,room('5a3850','stripes'),nightwindow(990,190,700,480)),F(.4,beacon(1424,368,'L',90)),Pp('agnes',900,1150,1.6,'worry','chin',lower=False,anim='breathe'),F(1,big('?',1130,480,200,'ffd166',.5)),amb='ticks')
def S30():
    def mp(c):
        fill(c,'3b2f4f','2a2240'); c.save(); c.rotate(1.2); box(c,190,110,1540,860,'f0dfb8',28)
        for x,y in ((420,760),(620,820),(820,700),(520,640)): house(c,x,y,80,80,'d9a48f','8c5a6a',False,0,int(x))
        poly(c,[(1080,560),(1320,250),(1600,560)],'8a9a78',8); c.restore()
    def lines_(c,t,u):
        cx,cy=1320,290
        for i,(x,y) in enumerate(((460,800),(660,860),(860,740),(560,680),(330,400),(900,330),(1600,860))):
            k=min(1,max(0,u*2.4-i*.15))
            if k>0: line(c,[(cx,cy),(cx+(x-cx)*k,cy+(y-cy)*k)],'c04a3e',9,.8)
        ell(c,cx,cy,34,34,'c04a3e',8); text(c,'LOOKOUT',cx,cy-60,60,'2a1f2d')
    return sc(Z(1.0,1.12,960,540,1100,480),L(1,mp),F(1,lines_),amb='chime')
def S31(): return sc(Z(1.0,1.2,960,540,900,460),L(.3,lambda c:fill(c,'24596b','17303f')),Pp('thomas',700,1280,2.2,'calm','hold',lower=False,anim='breathe'),
    F(1,lambda c,t,u:[curve(c,(520,720),(700,800+math.sin(t*5)*8),(900,720),'b8473d',70),curve(c,(540,760),(720,860),(880,760+math.sin(t*4)*20),'c9574b',60)]),Pp('eli',1500,1180,1.4,'sad','down',lower=False),amb=None)
def S32():
    return sc(Z(1.2,1.05,960,560,960,540),L(.4,room('35476e','dots'),nightwindow(560,170,800,560)),F(.4,beacon(1056,388,'L',90)),Pp('eli',960,1080,1.5,'happy','hold'),F(1,flasher(1010,800,'UE',1.1,-80)),F(1,lambda c,t,u:glow(c,960,620,520,'ffe27a',.22*min(1,u*2))),amb='chime')
def S33():
    def crew(c,t,u):
        x=-520+u*900
        for who,dx,arms,y in (('thomas',820,'point',950),('baker',520,'hold',955),('post',230,'offer',950)):
            lane_people(c,who,x+dx,y-abs(math.sin(t*5+dx))*14,.95,'calm',arms)
        curve(c,(x+270,900),(x+120,960),(x-20,930),'5a3826',8)
        poly(c,[(x-270,925),(x+10,925),(x+30,890),(x+52,905),(x+28,950),(x-260,950)],'8c5a3c',10)
        for i,col in enumerate(('c04a3e','2f6f73','e9a93a')): rrect(c,x-240+i*78,872,74,54,20,col,6)
    return sc(Z(1.05,1.05,900,540,1060,540),L(.1,sky(NIGHT,True,(1650,200))),L(.35,hills('2c2550',700,70,81),village(PLUM,ROOF,820,82,True,.7)),L(1,snowground(940,14)),F(1,crew),Dg(940,985,.8,'run','happy',move=(0,560),anim='gallop'),F(1.2,snow(120)),amb='wind')
def S34(): return sc(Z(1.0,1.1),L(.3,lambda c:fill(c,'2b2350','4a2f5e')),L(.6,lambda c:(box(c,1120,160,640,780,'6b4330',16),c.save(),c.clipRect(skia.Rect.MakeXYWH(1160,200,560,700)),fill(c,*NIGHT),c.restore())),F(1,cards((('K','-.-',560),),520,1.6,(.25,))),Pp('eli',1440,1120,1.35,'worry','hold',d=.6),F(.6,flasher(1370,800,'K',1.0,-35,.2)),
    F(1,lambda c,t,u:text(c,'go ahead, I am listening',560,900,62,'ffd166',italic=True,a=min(1,max(0,(u-.6)*4)))),amb='chime')
def S35():
    def man(c,t,u):
        lane_people(c,'driver',760,1150,1.45,'worry' if int(t*.8)%3 else 'closed','hold')
        on=lit('E',t*.5); torch(c,940,820,on,-20,1.0)
    return sc(Z(1.0,1.2,960,540,860,520),L(.1,sky(NIGHT,True)),L(.3,hills('2c2550',800,60,91)),L(.6,village(['3a2f5c'],['221a38'],1010,92,False,.25)),L(.9,lookout(720,1020,1.55)),F(1,man),L(1.05,lambda c:box(c,420,920,640,60,'5a3826',14)),F(1.2,snow(170,1.5)),amb='wind')
def S36():
    def white(c,t,u):
        r=random.Random(2)
        for i in range(70):
            x=(r.uniform(0,2300)-t*(380+i%5*60))%2300-200; y=r.uniform(0,1100)
            line(c,[(x,y),(x+110,y-18)],'ffffff',7,.55)
        c.drawRect(skia.Rect.MakeXYWH(-M,-M,W+2*M,H+2*M),P('e9e4f2',.42*min(1,u*1.6)))
    return sc(Z(1.0,1.25,960,540,900,650),L(.1,sky(GREY)),L(.5,hills('c9c4da',640,90,101)),L(1,hills('e9e4f2',880,30,102),willow_tree(1650,900,.8,'8a9a94')),Pp('thomas',720,990,1.15,'worry','chin',anim='shiver'),Dg(1180,1000,.8,'stand'),F(1.2,white),amb='wind')
def S37():
    def sniff(c,t,u):
        for i in range(16):
            f=(t*.6+i/16)%1; x=1750-f*780; y=640+math.sin(f*9+i)*90*(1-f); ell(c,x,y,10+9*math.sin(i)**2,10+9*math.sin(i)**2,'ffd166',0,.8)
        if u>.3: box(c,300,270,620,190,'fbf3df',16); text(c,'200,000,000+',610,380,70,'8c2f2a'); text(c,'smell sensors: dog',610,435,40,'2a1f2d')
    return sc(Z(1.0,1.1,960,540,900,600),L(.2,lambda c:fill(c,'3f5a7a','1f2f48')),L(1,snowground(930,15)),Dg(760,985,1.75,'stand','calm',anim='breathe'),F(1,sniff),F(1.2,snow(80)),amb=None)
def S38():
    def dots(c,t,u):
        def grid(x,n,col):
            r=random.Random(n)
            for i in range(int(n*min(1,u*1.6))): ell(c,x+(i%20)*32,330+(i//20)*32,11,11,col,0)
        box(c,150,200,720,640,'fbf3df',18); box(c,1050,200,720,640,'fbf3df',18)
        grid(208,240,'b97536'); grid(1108,6,'2f6f73')
        text(c,'DOG',510,290,56,'2a1f2d'); text(c,'PERSON',1410,290,56,'2a1f2d'); text(c,'200+ million',510,800,58,'8c2f2a'); text(c,'5-6 million',1410,800,58,'2f6f73')
    return sc(Z(1.0,1.08),L(.2,lambda c:fill(c,'5a3850','3b2448')),F(1,dots),amb='ticks')
def S39():
    def pull(c,t,u):
        k=math.sin(t*7)*12; curve(c,(1400,720),(1180,880+k),(1000+k,840),'b8473d',34)
    return sc(Z(1.0,1.15,960,540,860,540),L(.1,sky(NIGHT,True,(1600,190))),L(.5,lambda c:poly(c,[(-M,H+M),(-M,900),(500,760),(1200,620),(W+M,380),(W+M,H+M)],'cfc8e0',18,6,111),lookout(1760,500,.5,True)),
      Pp('thomas',1380,880,.95,'surprised','offer',move=(120,-60),flip=True),F(1,pull),Dg(880,1000,1.2,'run','calm',flip=True,move=(120,-80),anim='tug'),F(1.2,snow(150)),amb='wind')
def S40():
    def lights(c,t,u):
        pts=[(520,860),(690,770),(880,690),(1080,590),(1260,470)]
        gone=u>.62
        for i,(x,y) in enumerate(pts[:4]):
            if u>i*.12 and not gone: glow(c,x+u*90,y-u*40,70,'ffd166',.8); ell(c,x+u*90,y-u*40,9,9,'fff2b0',0)
    return sc(Z(1.0,1.1),L(.1,sky(NIGHT,True)),L(.5,bighill(1350,340)),F(.5,lights),L(.9,lambda c:(box(c,-M,-M,M+200,H+2*M,'6b4330',14),box(c,1760,-M,400,H+2*M,'6b4330',14),box(c,-M,900,W+2*M,300,'8c5a3c',16))),Pp('eli',420,1260,1.55,'sad','hold',lower=False),F(1,flasher(580,880,'K',1.0,-30)),amb='ticks')
def S41():
    def reply(c,t,u):
        if u>.2 and lit('OK',t): glow(c,1270,310,210,'ffe27a',.8); ell(c,1270,310,24,24,'fff2b0',0)
        card(c,330,460,'O','---',.8,int(u*12)+1) if u>.15 else None
        card(c,740,460,'K','-.-',.8,int(max(0,u-.4)*12)+1) if u>.4 else None
    return sc(Z(1.0,1.08),L(.1,sky(NIGHT,True)),L(.6,bighill(1300,320),lookout(1270,420,.3,True)),F(.7,reply),L(1,snowground(930,16)),Pp('agnes',1650,990,1.05,'laugh','clasp',anim='shiver'),Pp('eli',1360,995,1.05,'happy','up',anim='hop'),F(1.2,snow(100)),amb='chime')
def S42():
    def plaster(c):
        rrect(c,900,800,330,100,45,'fbf7ee',10); ell(c,1240,850,52,46,cast.SKIN,6); rrect(c,1190,900,150,60,20,'2f6f73',8)
    return sc(Z(1.0,1.12,960,540,820,520),L(.4,floor('d9a48f','8c5a3c',840,'dots'),window_in(150,180,400,430,DAY,'2f6f73'),clockface(1650,290,100,9,0)),L(.85,armchair(820,960,'5f7a5a',1.6)),Pp('driver',800,970,1.15,'happy','point'),L(1,plaster),Pp('eli',1520,995,1.35,'happy','clasp',flip=True),F(1,flame(1760,700,.001,260)),amb='birds')
def S43():
    def page(c,t,u):
        notebook(c,960,600,1300,660)
        text(c,'for the one who waited',640,430,44,'2a1f2d',italic=True)
        if u>.35: marks(c,1280,560,'..',1.0,'c04a3e'); 
        if u>.6: marks(c,1280,720,'.-..',.85,'c04a3e')
        c.save(); c.translate(640,640); c.rotate(-6); text(c,'?  ?  ?',0,0,100,'6b3a68'); c.restore()
    return sc(Z(1.0,1.15,960,540,960,580),L(1,wood),F(1,page),F(1.1,lambda c,t,u:hand(c,1650,1000-u*40,-36,'6b3a68',.7)),amb='chime')
def S44():
    def three(c,t,u):
        card(c,620,430,'I','..',.85,3)
        card(c,1150,430,'?','.-..',.85,5)
        text(c,'Three words. Can you solve it?',960,800,80,'ffd166',a=min(1,u*3))
        for i in range(3): box(c,560+i*290,860,220,26,'fbf3df',8,2,i+1)
    return sc(Z(1.0,1.08),L(.1,sky(NIGHT,True,(1700,200))),L(.6,village(PLUM,ROOF,1060,143,True,.55)),F(1,three),F(1.2,snow(80)),amb='chime')
CHAPTERS={0:'I.  Nine O\'Clock',4:'II.  Three Short, Three Long',10:'III.  The Code',16:'IV.  The Word',25:'V.  The Answer',33:'VI.  Up the Hill',42:'VII.  The Last Page'}
MOODS=['mystery','mystery','playful','mystery','mystery','warm','warm']
def TH():
    def win(c):
        box(c,960,150,780,640,'6b4330',20); c.save(); c.clipRect(skia.Rect.MakeXYWH(1000,190,700,560)); sky(NIGHT,True)(c); bighill(1360,330)(c); c.restore()
    return sc(Z(1.0,1.15,960,540,860,560),L(.4,room('2b2148',None),win),F(.4,lambda c,t,u:beacon(1310,335,'OK',120,delay=.55)(c,t,u)),F(1,lambda c,t,u:(torch(c,640,700,lit('K',t),-22,1.9),hand(c,540,810+(14 if lit('K',t) else 0),42,'2f6f73',1.25))),
      F(1,big('click',360,420,90,'ffd166',0)),amb='ticks')
ALL=[S0,S1,S2,S3,S4,S6,S7,S8,S9,S10,S12,S13,S14]+[globals()['S%d'%i] for i in range(15,39)]+[S40,TH,S41,S42,S43,S44]
CHAPTERS={0:'I.  Nine O\'Clock',4:'II.  Three Short, Three Long',9:'III.  The Code',14:'IV.  The Word',19:'V.  The Answer',29:'VI.  Up the Hill',40:'VII.  The Last Page'}
