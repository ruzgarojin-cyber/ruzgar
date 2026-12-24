from base import *
import base, cast, math, random
def pole(x,y,broken=False):
    def f(c):
        poly(c,[(x-20,y),(x+22,y),(x+14,y-190),(x-8,y-160)],'5a3826',10); c.save(); c.translate(x+20,y-180); c.rotate(68); box(c,-18,-380,36,390,'5a3826',12); box(c,-100,-360,200,26,'5a3826',6); c.restore()
    return f
def cap_t(s,x,y,size=70,col='ffd98a',at=.3): return F(1,lambda c,t,u:text(c,s,x,y,size,col,a=min(1,max(0,(u-at)*4))))
def fx(f,d=1): return F(d,f)
def ly(f,d=1): return L(d,f)
def night(seed=1,moon=(1620,190),stars=True,lit=True,s=.75):
    return [L(.1,sky(NIGHT,stars,moon)),L(.3,hills('2c2550',700,70,seed)),L(.55,village(PLUM,ROOF,820,seed+4,lit,s))]
def ground(seed=5,y=915): return ly(hills('e9e4f2',y,12,seed))
def storm(seed=1): return [L(.1,sky(('3a3c58','8a8598'))),L(.3,hills('66647e',700,70,seed)),L(.55,village(['8d88a0','7c7890'],['4f465f'],830,seed+4,False,.7))]
BL=F(1.2,snow(190,1.7))
def inside(wall='4d3a63',pat='stripes'): return ly(floor(wall,'6b4330',840,pat))
def dim(a=.45): return F(1,lambda c,t,u:c.drawRect(skia.Rect.MakeXYWH(-M,-M,W+2*M,H+2*M),P('05030f',a)))
def oillamp(x,y,s,size,g=420,die=False):
    def f(c,t,u):
        lamp(c,x,y,s)
        k=size*(max(0,1-u*1.3) if die else 1)
        if k>.04: flame(x,y-48*s,k,g*k/size)(c,t,u)
    return F(1,f)
def candle(c,x,y,t,s=1,on=True):
    rrect(c,x-18*s,y-90*s,36*s,90*s,8*s,'fbf3df',6); line(c,[(x,y-90*s),(x,y-104*s)],'2a1f2d',5*s)
    if on: glow(c,x,y-125*s,110*s,'ffc24d',.55); ell(c,x+math.sin(t*9+x)*3,y-126*s,12*s,24*s,'ffd166',0); ell(c,x,y-118*s,6*s,11*s,'fff3c0',0)
def pine(x,y,s=1):
    def f(c):
        box(c,x-30*s,y-140*s,60*s,150*s,'5a3826',9)
        for i,(w,h) in enumerate(((330,0),(270,150),(200,290))):
            poly(c,[(x-w*s,y-(110+h)*s),(x,y-(400+h)*s),(x+w*s,y-(110+h)*s)],['1f4a48','255552','2b605c'][i],14,5,i+3)
            poly(c,[(x-w*s*.35,y-(300+h)*s),(x,y-(400+h)*s),(x+w*s*.35,y-(300+h)*s)],'e9e4f2',4,4,i+9)
    return f
def nell(x,y,s,expr='worry',arms='clasp',**k): return Pp('flora',x,y,s,expr,arms,**k)
def door(open_=True):
    def f(c):
        fill(c,'2b2148','4a3566'); box(c,660,120,600,820,'e8a87c',18); box(c,700,160,520,780,'121033' if open_ else '2f6f73',0)
        box(c,-M,930,W+2*M,300,'3b2418',10)
    return f
def windows(n=7,start=0,dur=.7,y=720):
    def f(c,t,u):
        for i in range(n):
            x=170+i*(1580/(n-1)); yy=y+(i%2)*46
            on=u>=start+dur*i/n
            house(c,x-90,yy+190,180,190,['6b4b7c','544373','7d5a86'][i%3],'33244a',False,0,i+3)
            box(c,x-42,yy+50,84,84,'ffce6b' if on else '1a1636',5)
            if on: glow(c,x,yy+92,150,'ffb347',.45); candle(c,x,yy+130,t,.5)
    return f

def S0(): return sc(Z(1.0,1.4,960,540,960,620),*night(8),ly(willow_house(960,930,.95)),ground(3),F(1,lambda c,t,u:flame(960,700,.82*max(0,1-max(0,u-.62)*4),520)(c,t,u) if u<.86 else None),F(1.2,snow(50)),amb='wind')
def S1(): return sc(Z(1.15,1.0,800,600,960,540),inside('4d3a63'),ly(window_in(1180,200,460,440)),Pp('agnes',760,1010,1.2,'happy','offer'),Pp('thomas',380,1020,1.15,'happy','chin'),ly(table(1400,760,340)),oillamp(1400,650,1.1,1.0),Dg(1010,1010,.75,'sleep'),amb='ticks')
def S2(): return sc(Z(1.0,1.15,960,540,800,620),*daybase(21),ly(willow_house(1500,915,.7,night=False)),ly(road('8a7a8c')),nell(150,1000,1.15,'happy','wave',move=(0,520),anim='walk'),
    F(1,lambda c,t,u:[poly(c,[(x-30,980),(x,900),(x+30,980),(x,1000)],'8c5a3c',7,3,i) for i,x in enumerate((900,990,1080)) if u>.3+i*.15]),amb='birds')
def S3(): return sc(Z(1.0,1.12),*storm(23),ly(clockface(1450,430,150,4,0)),ly(willow_tree(330,930,1.0,'5a6a66')),ground(6),BL,amb='wind')
def S4(): return sc(Z(1.0,1.1),L(.1,sky(('1d1c38','3a3560'))),L(.3,hills('252044',700,70,24)),F(.55,lambda c,t,u:village(['3a2f5c','453766'],['221a38'],830,28,u<.45,.75)(c)),ly(pole(1500,930,True)),ground(7),
    F(1,lambda c,t,u:text(c,'CRACK!',1180,420,120,'fbf3df') if .2<u<.7 else None),BL,amb='wind')
def S5(): return sc(Z(1.0,1.3,960,540,1200,620),inside('2b2148'),ly(table(1300,760,420)),oillamp(1300,650,1.4,1.1,460,False),Pp('eli',720,1010,1.6,'happy','point'),F(1,lambda c,t,u:dim(max(0,u-.55)*1.0)[2](c,t,u)),amb='ticks')
def S6():
    def can(c,t,u):
        c.save(); c.translate(960,520); c.rotate(100*min(1,u*2)); rrect(c,-150,-190,300,380,40,'7d8f4e',14); line(c,[(60,-190),(200,-290)],'7d8f4e',36); box(c,-90,-60,180,110,'fbf3df',5); text(c,'OIL',0,25,64,'2a1f2d'); c.restore()
        if u>.55: q=min(1,(u-.55)*2.2); ell(c,880,720+q*220,16,24,'f2c14e',5)
    return sc(Z(1.0,1.1),ly(lambda c:fill(c,'3b2f4f','6b4a5a')),F(1,can),amb=None)
def S7(): return sc(Z(1.2,1.0,900,620,960,540),inside('241d44'),ly(window_in(1120,230,480,440)),ly(table(620,760,360)),oillamp(620,650,1.4,.8,300,True),Dg(1050,1010,1.3,'stand','calm'),amb='wind')
def S8(): return sc(Z(1.0,1.2,960,540,960,600),ly(door(True)),F(1,snow(90,1.5)),Pp('mum',960,1000,1.35,'surprised','clasp',anim='shiver'),F(1,lambda c,t,u:text(c,'knock! knock! knock!',960,260,72,'fbf3df') if u<.3 else None),amb='wind')
def S9(): return sc(Z(1.0,1.15,960,540,900,600),*night(31,stars=False,lit=False),ground(9),Pp('eli',820,1010,1.45,'worry','down'),Pp('thomas',1180,1030,1.3,'worry','offer',flip=True),BL,amb='wind')
def S10():
    def shout(c,t,u):
        for i in range(4):
            q=(u*1.6+i*.22)%1; text(c,'NELL!',760+q*900,520-i*60+math.sin(i)*30,90*(1-q*.6),'fbf3df',a=1-q)
    return sc(Z(1.0,1.08),*night(33,stars=False,lit=False),ground(10),Pp('thomas',420,1030,1.3,'surprised','up'),Pp('eli',700,1030,1.4,'worry','up'),F(1,shout),BL,amb='wind')
def S11():
    def air(c,t,u):
        r=random.Random(11)
        for i in range(70):
            x=r.uniform(560,1740); y=r.uniform(620,1000); ell(c,x,y,r.uniform(26,48),r.uniform(20,38),'fbf7ff',5)
        q=(u*2.2)%1
        for k in range(3):
            a=max(.35,1-q-k*.2); x=250+(q+k*.1)*700; curve(c,(x,420+k*20),(x+70,560),(x,700+k*20),'ffd166',14*a+1,a)
        text(c,'snow soaks up sound',960,300,76,'2a1f2d')
    return sc(Z(1.0,1.1),ly(lambda c:fill(c,'bfc8e4','8a94bc')),F(1,air),amb=None)
def S12():
    def far(c,t,u):
        candle(c,260,800,t,2.0)
        k=min(1,u*1.5)
        for i in range(int(30*k)): ell(c,360+i*40,720,8,8,'ffd166',0)
        ell(c,1650,720,110,80,'fbf3df',12); ell(c,1650,720,40,44,'2f6f73',6); ell(c,1650,720,18,20,'121033',0)
        text(c,'more than a mile',960,450,80,'ffd98a',a=min(1,max(0,(u-.35)*4)))
    return sc(Z(1.0,1.06),L(.1,sky(NIGHT,True,(1600,170))),ly(hills('2c2550',900,50,35)),F(1,far),amb='chime')
def S13(): return sc(Z(1.0,1.15,960,540,960,620),inside('241d44'),ly(table(960,780,420)),F(1,lambda c,t,u:(candle(c,960,780,t,1.3),None)),Pp('agnes',480,1020,1.25,'worry','clasp'),Pp('thomas',1450,1030,1.15,'worry','chin'),Pp('eli',1180,1030,1.2,'sad','down'),dim(.15),amb='ticks')
def S14(): return sc(Z(1.0,1.2,960,540,1100,600),*night(37,stars=False,lit=False),ly(base.house if False else (lambda c:(house(c,1180,930,460,450,'544373','33244a',False,0,9),box(c,1330,700,170,230,'2f6f73',9)))),ground(11),
    Pp('thomas',560,1020,1.2,'calm','down',move=(-300,0),anim='walk'),Pp('eli',820,1020,1.3,'calm','point',move=(-300,0),anim='walk'),F(1,lambda c,t,u:text(c,'knock knock',1400,430,66,'fbf3df') if u>.6 else None),BL,amb='wind')
def S15(): return sc(Z(1.0,1.12),inside('6b4a5a'),Pp('baker',460,1010,1.25,'happy','offer'),Pp('eli',960,1020,1.35,'happy','hold'),Pp('flora',1460,1010,1.25,'happy','offer',flip=True),
    F(1,lambda c,t,u:([mug(700,760,'e9a93a',1.6)(c)] if u>.15 else None,[candle(c,1150+i*60,800,t,1.0) for i in range(3) if u>.5+i*.1])),amb='chime')
def S16():
    def jar(c,t,u):
        candle(c,1180,850,t,2.4)
        rrect(c,1020,430,320,460,50,'8fc7cf',0,.35); line(c,[(1020,460),(1020,840)],'e4f2f8',12); line(c,[(1340,460),(1340,840)],'e4f2f8',12); line(c,[(1030,885),(1330,885)],'e4f2f8',14); ell(c,1180,440,165,32,'e4f2f8',0,.5)
        for k in range(3):
            q=(t*.7+k/3)%1; line(c,[(1180+(k-1)*60,400-q*130),(1180+(k-1)*60,370-q*130)],'ffd166',10,1-q)
        text(c,'open top: it can breathe',1180,270,56,'ffd98a',a=min(1,max(0,(u-.5)*4)))
    return sc(Z(1.0,1.08),inside('3b2f4f'),Pp('post',440,1030,1.3,'calm','point'),F(1,jar),amb='ticks')
def S17():
    def doors(c,t,u):
        for i,x in enumerate((330,960,1590)):
            house(c,x-230,900,460,440,['6b4b7c','544373','7d5a86'][i],'33244a',False,0,i+5)
            on=u>.15+i*.2
            box(c,x-80,650,160,250,'ffce6b' if on else '2f6f73',8)
            if on: glow(c,x,760,240,'ffb347',.4)
    return sc(Z(1.0,1.1),*night(39,lit=False),F(1,doors),ground(12),Pp('eli',100,1030,1.0,'happy','up',move=(0,700),anim='walk'),F(1.2,snow(80)),amb='chime')
def S18(): return sc(Z(1.0,1.35,960,540,1100,640),inside('4d3a63'),ly(table(1180,780,420)),oillamp(1180,670,1.6,1.25,520),Pp('agnes',720,1020,1.3,'happy','offer'),
    F(1,lambda c,t,u:[mug(1400+i*90,745,['e9a93a','c04a3e','2f6f73'][i],1.0)(c) for i in range(3)]),amb='chime')
def S19(): return sc(Z(1.3,1.0,500,700,960,540),L(.1,sky(NIGHT,True,(1600,180))),L(.3,hills('2c2550',620,90,41)),F(1,windows(7,.05,.75,620)),ground(13,880),F(1.2,snow(90)),amb='chime')
def S20(): return sc(Z(1.0,1.3,960,540,1000,700),L(.1,sky(NIGHT,False,None)),L(.3,hills('1f1a40',720,80,43)),ly(pine(960,960,1.15)),ground(14),nell(960,1010,1.0,'worry','clasp',anim='shiver'),dim(.12),F(1.2,snow(150,1.4)),amb='wind')
def S21():
    def rule(c,t,u):
        box(c,900,330,840,420,'fbf3df',20,3,21); text(c,'IF YOU ARE LOST',1320,440,66,'2a1f2d'); text(c,'STAY',1320,570,120,'c04a3e'); text(c,'WHERE YOU ARE',1320,680,66,'2a1f2d')
    return sc(Z(1.0,1.06),ly(lambda c:fill(c,'2f4a5e','1d2c40')),Pp('flora',500,1120,1.8,'calm','chin',lower=False),F(1,rule),amb=None)
def S22(): return sc(Z(1.2,1.0,900,700,960,540),L(.1,sky(NIGHT)),ly(pine(760,980,1.25)),ground(15,930),ly(lambda c:(rrect(c,840,950,240,70,30,'c04a3e',9))),nell(960,1000,1.05,'closed','clasp'),F(1.2,snow(120,1.3)),amb='wind')
def S23():
    def eyes(c,t,u):
        g=min(1,u*1.2)
        for d in (-1,1):
            ell(c,960+d*330,620,230,150,'fbf3df',14); ell(c,960+d*330,620,110,120,'4f7fb0',6); ell(c,960+d*330,620,35+75*g,38+75*g,'121033',0); ell(c,960+d*330+30,580,18,18,'ffffff',0)
        text(c,f'{int(20*g)} minutes',960,940,80,'ffd98a')
        for i in range(int(40*g)):
            r=random.Random(i); ell(c,r.uniform(200,1720),r.uniform(240,420),5,5,'fdf3d0',0)
    return sc(Z(1.0,1.08),ly(lambda c:fill(c,'15122f','0c0a1e')),F(1,eyes),amb=None)
def S24(): return sc(Z(1.0,1.25,960,540,1100,620),L(.1,sky(NIGHT,False)),L(.3,hills('1f1a40',700,60,45)),
    F(.6,lambda c,t,u:[(glow(c,1000+i*110,660+(i%2)*14,44,'ffd166',.8),ell(c,1000+i*110,660+(i%2)*14,9,9,'fff0b0',0)) for i in range(8) if u>.15+i*.09]),ly(pine(230,1000,1.2)),ground(16),nell(580,1010,1.15,'surprised','down'),amb='chime')
def S25():
    def blow(c,t,u):
        rrect(c,1010,610,130,66,28,'c9d2da',9); box(c,950,620,80,40,'c9d2da',6)
        for i in range(3):
            if u>.25+i*.2:
                for r in (90,160,230): curve(c,(1130+r,560-r*.4),(1180+r*1.3,640),(1130+r,720+r*.4),'ffd166',9,.5)
                text(c,'FWEEE!',1300+i*130,330+i*130,76,'fbf3df')
    return sc(Z(1.0,1.1),L(.1,sky(NIGHT)),ly(pine(250,1010,1.2)),ground(17),nell(800,1070,1.7,'calm','offer'),F(1,blow),F(1.2,snow(80)),amb=None)
def S26():
    def three(c,t,u):
        for i,x in enumerate((500,960,1420)):
            if u>i*.18: ell(c,x,560,150,150,'fbf3df',16); text(c,str(i+1),x,610,150,'c04a3e')
        text(c,'three blasts = HELP',960,290,84,'ffd98a',a=min(1,max(0,(u-.45)*4)))
    return sc(Z(1.0,1.08),ly(lambda c:fill(c,'2c4a6e','1a1636')),F(1,three),amb='ticks')
def S27(): return sc(Z(1.6,1.25,900,800,960,700),inside('4d3a63','dots'),ly(window_in(1200,260,420,400)),ly(lambda c:ell(c,900,960,420,90,'c04a3e',10)),F(1,lambda c,t,u:None),
    Dg(900,970,1.5,'stand','calm') ,cap_t('?!',1150,620,130,'ffd166',.35),amb=None)
def S28(): return sc(Z(1.0,1.12),*night(47,stars=False),ly(willow_house(330,920,.7)),ground(18),F(1,lambda c,t,u:curve(c,(470,860),(800,980),(1500-min(1,u)*0-420*(1-min(1,u)),900),'c9a06a',16)),
    Dg(1100,980,1.2,'run','happy',move=(-200,450),anim='gallop'),Pp('thomas',780,1020,1.25,'worry','offer',move=(0,380),anim='walk'),BL,amb='wind')
def S29(): 
    def rope(c,t,u):
        pts=[(300,800),(600,880),(900,820),(1200,890),(1500,830)]; line(c,pts,'c9a06a',20); text(c,'porch',300,720,60,'fbf3df'); text(c,'you',1520,750,60,'fbf3df'); text(c,'follow it home',960,400,84,'ffd98a',a=min(1,max(0,(u-.3)*4)))
        box(c,270,780,50,230,'5a3826',9); ell(c,1520,830,28,28,cast.SKIN,6)
    return sc(Z(1.0,1.08),L(.1,sky(('2b2a48','6a6680'))),ground(19,960),F(1,rope),BL,amb='wind')
def S30(): return sc(Z(1.0,1.2,960,540,960,700),L(.1,sky(NIGHT)),ly(pine(620,980,1.2)),ground(20),nell(900,1010,1.15,'laugh','up',anim='hop'),Dg(1180,1000,1.1,'stand','happy',flip=True,anim='knock'),Pp('thomas',1520,1030,1.2,'happy','offer',flip=True),F(1.2,snow(70)),amb='chime')
def S31(): return sc(Z(1.0,1.12),L(.1,sky(NIGHT,True)),L(.3,hills('2c2550',600,70,49)),F(1,windows(7,0,.01,560)),ground(21,880),nell(720,1040,1.1,'surprised','point'),Pp('agnes',1160,1050,1.15,'happy','offer',flip=True),F(1.2,snow(60)),amb='chime')
def S32():
    def sill(c,t,u):
        for i,x in enumerate((420,960,1500)):
            box(c,x-200,300,400,520,'e8a87c',16); box(c,x-165,335,330,450,'243056',5); line(c,[(x,335),(x,785)],'e8a87c',16); box(c,x-230,800,460,50,'8c5a3c',10)
            candle(c,x,800,t,1.7,u>.15+i*.2)
    return sc(Z(1.0,1.08),ly(lambda c:fill(c,'4a3566','2b2148')),F(1,sill),amb='chime')
def S33(): return sc(Z(1.0,1.2,960,540,900,600),inside('241d44'),ly(window_in(1250,210,460,460)),nell(760,1030,1.6,'worry','clasp'),F(1,lambda c,t,u:(glow(c,1480,450,120,'8fd0ff',.8),ell(c,1480,450,14,14,'e4f6ff',0)) if u>.45 and int(t*2.4)%2 else None),amb=None)
def S34():
    def mp(c,t,u):
        box(c,330,230,1260,740,'f0dfb8',26,6,34)
        for x,y in ((560,760),(720,730),(880,770),(1040,740)): house(c,x-50,y,100,100,'d9a48f','8c5a6a',False,0,x)
        poly(c,[(930,570),(980,450),(1030,570)],'255552',7); text(c,'pine',980,625,44,'2a1f2d'); text(c,'Willow Lane',800,930,46,'2a1f2d')
        if u>.45: text(c,'?',1330,470,200,'c04a3e'); text(c,'nothing here',1330,570,52,'8c2f2a')
    return sc(Z(1.0,1.1),ly(wood),F(1,mp),amb='ticks')
def wood(c):
    fill(c,'6b4330','4a2f26')
    for y in range(-100,1200,170): line(c,[(-M,y),(W+M,y+24)],'2a1a14',5,.45)
def S35(): return sc(Z(1.0,1.12,960,540,1040,500),L(.1,sky(NIGHT,True,(240,180))),L(.3,hills('201b42',640,110,53)),F(.6,lambda c,t,u:(glow(c,1500,500,130,'8fd0ff',.85),ell(c,1500,500,13,13,'e4f6ff',0)) if int(t*2.4)%2 else None),ly(pine(1050,900,.7)),ground(22,940),
    Pp('agnes',260,1040,1.15,'worry','clasp'),Pp('thomas',500,1045,1.15,'worry','down'),Pp('eli',740,1040,1.2,'surprised','point'),cap_t('what did Nell see?',1000,340,80,'ffd98a',.55),F(1.2,snow(70)),amb='wind')
ALL=[globals()['S%d'%i] for i in range(36)]
CHAPTERS={0:'I.  The Night It Went Out',8:'II.  Nell',13:'III.  Borrowed Light',20:'IV.  Under the Pine',27:'V.  Biscuit',33:'VI.  One More Light'}
MOODS=['mystery','mystery','warm','mystery','warm','mystery']
