from kit import *
from sets import *
import cast
def L(d,*fs): return ('L',d,lambda c:[f(c) for f in fs])
def Pp(who,x,y,s,expr='calm',arms='down',d=1.0,**k): return ('P',d,who,expr,arms,x,y,s,k)
def Dg(x,y,s,pose='stand',expr='calm',d=1.0,**k): return ('D',d,pose,expr,x,y,s,k)
def F(d,f): return ('F',d,f)
def sc(cam,*items,amb=None): return dict(cam=cam,items=list(items),amb=amb)
def Z(a,b,ax=960,ay=540,bx=960,by=540): return (a,ax,ay,b,bx,by)
PLUM=['6b4b7c','7d5a86','544373','8a5c74']; ROOF=['33244a','4a2b4d','2b2440']
WARM=['f2d9b1','e9b89a','d9c2a0','cfa0a0']; RED=['b4533c','7d4a3a','8c5a6a']
def nightbase(seed=1,stars=True,moon=(1620,190)):
    return [L(.1,sky(NIGHT,stars,moon)),L(.3,hills('2c2550',720,70,seed)),L(.55,village(PLUM,ROOF,830,seed+4,True,.75))]
def daybase(seed=1,p=DAY,sun=(1610,200)):
    return [L(.1,sky(p,False,None,sun)),L(.2,cloud(360,190,1),cloud(1120,120,.7)),L(.3,hills('7fa46a',720,80,seed)),L(.55,village(WARM,RED,830,seed+7,False,.75))]
def S0(): # the one window
    return sc(Z(1.0,1.55,960,540,960,600),L(.1,sky(NIGHT,True,(1600,180))),L(.3,hills('241d44',660,90,8)),
      L(.55,village(['3a2f5c','453766'],['221a38'],820,31,False,.8)),L(1,hills('e9e4f2',905,12,3),willow_house(960,930,.95)),F(1,flame(960,700,.82,520)),F(1.2,snow()),amb='wind')
def S1(): # Agnes and Biscuit on porch
    return sc(Z(1.05,1.15,900,560,1020,560),*daybase(2),L(1,road('8a7a8c'),willow_house(520,915,1.0,night=False),willow_tree(1760,915,.9)),
      Pp('agnes',1000,930,.95,'happy','wave',anim='breathe'),Dg(1340,940,.8,'stand','happy',anim='breathe'),F(1.2,lambda c,t,u:None),amb='birds')
def S2(): # sleeping through the goose
    def goose(c,t,u):
        x=1950-u*900; hop=abs(math.sin(t*9))*24
        c.save(); c.translate(x,830-hop); c.scale(-1,1) if False else None
        ell(c,0,0,110,72,'f7f3ea',14); curve(c,(-70,-20),(-150,-40),(-130,-180),'f7f3ea',44); ell(c,-140,-190,46,40,'f7f3ea',8)
        poly(c,[(-178,-202),(-250,-180),(-176,-166)],'e9a93a',5); ell(c,-150,-200,7,8,'2a1f2d',0)
        for d in (-20,40): line(c,[(d,60),(d-10+math.sin(t*9+d)*18,118)],'e9a93a',14)
        c.restore()
        if int(t*2.5)%2: text(c,'HONK!',x-260,500,74,'c04a3e')
    def zz(c,t,u):
        for k in range(3):
            f=(t*.45+k/3)%1; text(c,'z',800+f*130,640-f*240,30+f*56,'fbf3df',a=1-f)
    return sc(Z(1.1,1.0,700,640,960,540),L(.4,floor('d9a48f','8c5a3c',800,'dots'),window_in(1300,170,380,400,DAY,'2f6f73'),clockface(300,250,100,2,20)),
      L(1,lambda c:ell(c,620,920,430,90,'c04a3e',10),lambda c:ell(c,620,918,340,66,'e8a87c',0)),Dg(620,915,1.45,'sleep',anim='breathe'),F(1,zz),F(1.1,goose),amb='ticks')
def S3(): # six o'clock
    return sc(Z(1.0,1.12,960,540,1150,500),L(.4,floor('4d3a63','6b4330',830,'stripes'),window_in(1050,190,520,500),clockface(330,290,150,6,0)),
      L(1,table(1310,720,420),lambda c:lamp(c,1310,610,1.2)),Dg(120,940,1.05,'run','happy',move=(0,640),anim='trot'),F(1,flame(1310,565,1.1,420)),amb='ticks')
def S4(): # Eli notices
    def lens(c):
        for x,y in ((1500,330),): c.drawCircle(x,y,118,P('fbf3df',1,16)); line(c,[(x+84,y+84),(x+170,y+170)],'fbf3df',26)
    return sc(Z(1.25,1.0,620,620,960,540),*daybase(3,DUSK,(1640,300)),L(.75,willow_house(1500,860,.55)),F(.75,flame(1500,736,.45,260)),L(1,road(),stop_sign(1020,915)),
      Pp('eli',520,950,1.45,'surprised','chin',anim='breathe'),amb='birds')
def S5(): # knocking
    def door(c):
        fill(c,'9c5580','7b3f68')
        for y in range(-100,900,74): line(c,[(-M,y),(W+M,y)],'3a2147',4,.3)
        box(c,760,120,520,790,'e8a87c',18); box(c,792,150,456,760,'2f6f73',10)
        for yy in (200,540): box(c,850,yy,340,270,'275d61',6)
        ell(c,850,510,26,26,'f2c14e',7); box(c,-M,900,W+2*M,300,'6b5a6e',14)
    def knock(c,t,u):
        if u<.4 and int(t*4)%2: text(c,'knock  knock',480,300,64,'fbf3df',italic=True)
    return sc(Z(1.0,1.1,960,540,860,560),L(.6,door),Pp('eli',560,970,1.3,'worry','point',anim='knock'),Pp('agnes',1420,960,1.05,'surprised','clasp',move=(260,0)),F(1,knock),amb=None)
def S6(): # cocoa and box
    return sc(Z(1.18,1.0,960,640,960,540),L(.4,floor('c9785f','6b4330',850,'stripes'),window_in(160,160,400,430),frame_pic(1450,220,240,300)),
      Pp('agnes',600,985,1.12,'happy','offer',d=.9),Pp('eli',1400,985,1.3,'happy','hold',d=.9,flip=True),L(1,table(990,850,760),mug(1190,826),
      lambda c:(box(c,790,742,230,84,'8c5a3c',12),box(c,780,716,250,34,'b9875a',8),ell(c,905,780,14,14,'f2c14e',3))),F(1,steam(1190,742)),amb='ticks')
def S7(): # box of tickets
    def base(c):
        fill(c,'6b4330','4a2f26')
        for y in range(-100,1200,190): line(c,[(-M,y),(W+M,y+30)],'2a1a14',5,.5)
        box(c,330,170,1260,760,'8c5a3c',26); box(c,380,215,1160,670,'3b2418',6)
        r=random.Random(9)
        for i in range(46): ticket(c,r.uniform(470,1450),r.uniform(300,800),r.uniform(-60,60),r.choice(['f6e7c1','e9d3a0','d9e0d0','f1cfc0']),r.choice(['LAST STOP','1 SEAT','ONE WAY','RETURN']))
    def lift(c,t,u): hand(c,1500-u*60,900-u*130,-24,'6b3a68',.9); ticket(c,1390-u*60,700-u*130,-8+math.sin(t)*3,'fbf0cc','LAST STOP',1.35)
    return sc(Z(1.0,1.18,960,540,1150,560),L(1,base),F(1.1,lift),amb='ticks')
def memory(c,*a):
    r=random.Random(5)
    for i in range(70):
        x=r.uniform(-M,W+M); y=r.choice([r.uniform(-40,70),r.uniform(1010,1120)]); ell(c,x,y,r.uniform(40,110),r.uniform(30,70),'f4e6cf',8)
def S8(): # young Thomas, last bus
    return sc(Z(1.05,1.05,800,540,1120,540),L(.1,sky(DAWN,False,None,(380,420))),L(.3,hills('8c6f8f',700,110,12)),L(.55,willow_tree(300,860,.8,'6f7f68')),L(1,road('6a5670')),
      L(1,lambda c:bus(c,1420,930,1.0),stop_sign(1010,920)),Pp('tom',260,950,1.05,'happy','wave',move=(0,520),anim='walk'),L(1.3,memory),amb='bus')
def S9(): # quarrel
    def split(c):
        fill(c,'b4533c','e07a5f'); poly(c,[(1090,-M),(W+M,-M),(W+M,H+M),(830,H+M),(1010,620),(880,470)],'35476e',24,8,44)
    def marks(c,t,u):
        for i in range(5):
            x=900+math.sin(i*2.1)*90; y=220+i*130; k=1+.25*math.sin(t*10+i)
            line(c,[(x-34*k,y),(x,y-22*k),(x+6,y+14),(x+40*k,y-10)],'fbf3df',11)
    return sc(Z(1.0,1.15),L(.3,split),Pp('nessa',520,1330,2.0,'angry','point',anim='shake'),Pp('tom',1420,1340,2.0,'angry','up',flip=True,anim='shake'),F(1.1,marks),L(1.3,memory),amb=None)
def S10(): # bus pulls away
    def lane(c):
        poly(c,[(880,640),(1040,640),(1800,H+M),(120,H+M)],'54435f',14)
        for k in range(7): y=670+k*k*11; box(c,952-k*2,y,16+k*5,10+k*6,'d9c7a0',0)
    def go(c,t,u):
        s=.95-.72*min(1,u*1.15); bus(c,960,700+s*170,s,'tom')
    return sc(Z(1.0,1.2,960,540,960,620),L(.1,sky(NIGHT,True,(300,170))),L(.35,hills('33295a',650,60,5),village(PLUM,ROOF,660,71,True,.4)),L(.6,lane),F(.6,go),
      Pp('nessa',430,1120,1.55,'sad','offer'),F(1.2,snow(100)),amb='bus')
def S11(): # first lamp
    def pane(c):
        fill(c,'1a1540','3d2f63')
        box(c,430,60,1060,860,'6b4330',22); c.save(); c.clipRect(skia.Rect.MakeXYWH(475,105,970,770))
        sky(NIGHT,True,(1300,230))(c); hills('2c2550',760,70,4)(c); village(PLUM,ROOF,900,15,True,.6)(c); c.restore()
        line(c,[(960,105),(960,875)],'6b4330',22); box(c,380,870,1160,56,'8c5a3c',14)
    return sc(Z(1.3,1.0,960,720,960,540),L(.7,pane),L(1,lambda c:lamp(c,960,780,1.3)),F(1,flame(960,732,1.2,600)),Pp('nessa',420,1180,1.7,'sad','offer',lower=False,anim='breathe'),amb='wind')
def S12(): # asking drivers
    def pic(c):
        c.save(); c.translate(1010,600); c.rotate(-5); frame_pic(-85,-110,170,220,'fbf3df')(c); c.restore()
    return sc(Z(1.0,1.2,960,540,1000,600),L(.1,sky(GREY)),L(.3,hills('8d8fa3',690,60,19),village(['b9a7b0','a99aae'],['6b5a72'],770,23,False,.55)),L(1,road('55506a'),lambda c:bus(c,1500,925,1.05),stop_sign(250,920)),
      Pp('driver',1420,930,.8,'calm','down',flip=True),Pp('agnes',760,950,1.2,'worry','offer'),L(1.05,pic),F(1.2,snow(60)),amb='bus')
def S13(): # tired is not finished
    return sc(Z(1.0,1.14,960,540,820,480),L(.4,floor('3f4f73','4a2f26',850,'dots'),window_in(1280,170,400,430),frame_pic(120,190,200,250,'b9875a')),
      L(.85,armchair(620,930,'8a4f66',1.45)),Pp('agnes',620,975,1.15,'calm','clasp',anim='breathe'),Pp('eli',1110,990,1.25,'sad','chin'),Dg(1570,985,.85,'sleep'),
      L(1,table(330,830,220),lambda c:lamp(c,330,720,.9)),F(1,flame(330,686,.8,330)),amb='ticks')
def S14(): # bed
    def room(c):
        fill(c,'1c1a3d','2e2a55'); window_in(1220,120,480,520)(c); box(c,-M,880,W+2*M,300,'241c38',12)
        willow_house(1460,640,.34)(c)
    def bed(c):
        box(c,120,560,90,400,'6b4330',14); box(c,190,760,900,150,'8c5a3c',14); rrect(c,220,690,260,110,50,'fbf3df',10)
    def cover(c):
        poly(c,[(330,800),(560,740),(900,750),(1100,790),(1100,890),(330,900)],'2f6f73',16)
        for i in range(5): box(c,420+i*130,800,60,60,'e9a93a',4,2,i+1)
    return sc(Z(1.0,1.12,960,540,1060,540),L(.5,room),F(.5,flame(1460,562,.3,150)),L(1,bed),Pp('eli',400,1010,1.05,'worry','down',lower=False,rot=-10,anim='breathe'),L(1,cover),F(1.2,lambda c,t,u:glow(c,1460,380,500,'6c7bd0',.12)),amb='wind')
def S15(): # thinking
    def bubble(c,t,u):
        for i,r in enumerate((20,32,46)): ell(c,760+i*80,520-i*80,r,r,'fbf3df',8,min(1,max(0,u*4-i*.5)))
        if u>.3:
            ell(c,1340,330,360,220,'fbf3df',20); c.save(); c.translate(1340,330); ticket(c,-80,20,-10,'f6e7c1'); c.restore()
            text(c,'?',1500,380,190,'6b3a68')
    return sc(Z(1.15,1.0,700,640,960,540),*daybase(12),L(.8,willow_tree(180,930,1.05)),L(1,road('8a7a8c')),
      Pp('eli',620,990,1.5,'calm','chin',anim='breathe'),Dg(1150,985,.95,'stand','calm'),F(1,bubble),amb='birds')
def S16(): # postcard
    def card(c):
        fill(c,'8c5a6a','5a3850')
        c.save(); c.translate(960,520); c.rotate(-4)
        box(c,-640,-400,1280,800,'fbf3df',30); c.save(); c.clipRect(skia.Rect.MakeXYWH(-600,-360,1200,720))
        c.drawRect(skia.Rect.MakeXYWH(-600,-360,1200,720),P('f4b39a')); ell(c,230,-40,120,120,'ffd166',10)
        for k,col in enumerate(['4f8f9a','3a7585','2a5d70','1f4a5e']): hills(col,90+k*75,26,60+k,10)(c)
        poly(c,[(-330,90),(-130,90),(-170,140),(-290,140)],'c04a3e',8); poly(c,[(-230,80),(-230,-90),(-130,70)],'fbf3df',8); c.restore(); c.restore()
    def words(c,t,u):
        if u>.62:
            a=min(1,(u-.62)*5); c.save(); c.translate(960,800); c.rotate(-4); text(c,'Keep it lit.',0,0,110,'fbf3df',italic=True,a=a); c.restore()
    return sc(Z(1.0,1.12),L(1,card),F(1,words),amb='sea')
def S17(): # asking around
    def stall(c):
        for x,col,n in ((380,'c8553d','BREAD'),(960,'3a4a7a','POST'),(1540,'7fa46a','FLOWERS')):
            box(c,x-210,300,420,600,'f2d9b1',16); box(c,x-170,380,340,330,'6b4330',6)
            for i in range(6): poly(c,[(x-240+i*80,240),(x-160+i*80,240),(x-160+i*80,350),(x-200+i*80,385),(x-240+i*80,350)],col if i%2 else 'fbf3df',8,2,i+3)
            label(x,450,n,50)(c)
        box(c,-M,900,W+2*M,300,'8a7a8c',14)
    return sc(Z(1.3,1.3,500,600,1420,600),L(.8,stall),Pp('baker',430,940,.9,'calm','chin'),Pp('post',1010,940,.9,'surprised','down'),Pp('flora',1590,940,.9,'worry','clasp'),
      Pp('eli',90,985,.95,'happy','offer',move=(0,1240),anim='walk'),amb='birds')
def S18(): # shaking heads
    def bg(c):
        fill(c,'7a6a8f','b9a0a8')
        for i in range(3): box(c,100+i*620,60,480,900,['8c7b9c','6f6488','80718f'][i],18,4,i+2)
    return sc(Z(1.0,1.1,960,540,960,620),L(.3,bg),Pp('baker',340,1190,1.5,'sad','down',anim='headshake'),Pp('post',960,1200,1.5,'sad','chin',anim='headshake'),
      Pp('flora',1580,1185,1.5,'sad','clasp',anim='headshake'),Pp('eli',960,1240,1.05,'sad','down',d=1.2),amb='wind')
def S19(): # the bus driver knows: map
    def mp(c):
        fill(c,'3b2f4f','2a2240'); c.save(); c.rotate(-1.5); box(c,200,90,1520,860,'f0dfb8',28)
        for x,y in ((470,330),(640,620),(880,300),(1010,700),(1280,420)): house(c,x,y,90,90,'d9a48f','8c5a6a',False,0,int(x))
        for x,y in ((380,720),(760,480),(1180,230),(1450,760)): ell(c,x,y,52,60,'7fa46a',7)
        label(560,200,'Willow Lane',44)(c); label(1500,330,'Edge of town',40)(c); c.restore()
    def route(c,t,u):
        pts=[(520,360),(700,420),(830,560),(1060,560),(1230,600),(1400,520),(1530,420)]
        n=min(1,u/.8)*(len(pts)-1)
        for i in range(len(pts)-1):
            for k in range(8):
                if i+k/8<n:
                    ax,ay=pts[i]; bx,by=pts[i+1]; ell(c,ax+(bx-ax)*k/8,ay+(by-ay)*k/8,9,9,'c04a3e',0)
        i=min(int(n),len(pts)-2); f=n-i; ax,ay=pts[i]; bx,by=pts[i+1]; bus(c,ax+(bx-ax)*f,ay+(by-ay)*f,.22)
    return sc(Z(1.0,1.12,960,540,1060,520),L(1,mp),F(1,route),Pp('driver',300,1330,1.55,'calm','chin',d=1.15,lower=False),amb='bus')
def S20(): # man in bus window at night
    def win(c):
        box(c,-M,-M,W+2*M,H+2*M,'b97c2c',0); rrect(c,260,120,1400,820,150,'5a3a22',20); rrect(c,310,165,1300,730,120,'243056',0)
        line(c,[(-M,990),(W+M,990)],'c04a3e',60)
    def refl(c,t,u):
        for i in range(9):
            x=(1700-(t*170+i*260)%1900); glow(c,x,330+(i%3)*90,60,'ffd166',.3)
        if u>.55:
            a=min(1,(u-.55)*3); c.saveLayerAlpha(None,int(150*a)); willow_house(560,800,.55)(c); c.restore(); glow(c,560,676,180,'ffb347',.4*a)
    return sc(Z(1.0,1.2,960,540,900,520),L(.8,win),Pp('thomas',1100,1230,1.75,'sad','down',lower=False,anim='breathe'),F(1,refl),
      L(1,lambda c:(line(c,[(960,150),(960,900)],'5a3a22',26),line(c,[(380,230),(640,200)],'ffffff',14,.25))),amb='bus')
def S21(): # making sign
    def top(c):
        fill(c,'c9785f','b46a55')
        for x in range(-M,W+M,170): line(c,[(x,-M),(x+40,H+M)],'8c4a3a',4,.4)
        c.save(); c.translate(960,540); c.rotate(3); box(c,-640,-330,1280,660,'c9a06a',26,7)
        line(c,[(-640,-250),(640,-260)],'a67e4c',5); c.restore()
        for x,y,a,col in ((200,900,20,'c04a3e'),(330,960,-10,'2f6f73'),(1700,180,70,'35639c')):
            c.save(); c.translate(x,y); c.rotate(a); rrect(c,-160,-24,320,48,20,col,9); poly(c,[(160,-24),(220,0),(160,24)],col,4); c.restore()
    def write(c,t,u):
        words=['THE LAMP IS','STILL LIT']; total=sum(map(len,words)); n=int(min(1,max(0,(u-.3)/.55))*total); cur=None
        for i,w in enumerate(words):
            s=w[:max(0,n)]; n-=len(w); f=font(150); x=960-f.measureText(w)/2; y=500+i*200
            c.save(); c.translate(x,y); c.rotate(2 if i else -1); c.drawString(s,0,0,f,P('5a1f2a')); c.restore()
            if 0<len(s)<len(w): cur=(x+f.measureText(s),y)
        if cur: c.save(); c.translate(*cur); c.rotate(35); rrect(c,0,-20,260,40,16,'c04a3e',9); c.restore(); hand(c,cur[0]+220,cur[1]+190,-40,'2f6f73',.8)
    return sc(Z(1.0,1.08),L(1,top),F(1,write),amb=None)
def S22(): # secret
    return sc(Z(1.0,1.25,960,540,720,460),L(.2,lambda c:fill(c,'2f4a5e','1d2c40')),L(.6,lambda c:(box(c,1080,120,620,790,'e8a87c',16),box(c,1120,160,540,750,'ffcf7a',0))),
      Pp('agnes',1390,950,1.0,'happy','hold',d=.6,anim='breathe'),F(.6,lambda c,t,u:glow(c,1390,500,520,'ffb347',.18)),
      Pp('eli',620,1290,2.3,'worry','chin',d=1.1,lower=False,anim='breathe'),Dg(250,990,.9,'stand'),amb='ticks')
def S23(): # waiting day one, clock spins
    def clk(c,t,u):
        m=u*120; clockface(1500,300,170,3+int(m//60),int(m%60))(c)
    return sc(Z(1.15,1.0,700,650,960,540),L(.1,sky(GREY)),L(.3,hills('9a98b0',700,50,33)),L(.55,willow_tree(150,880,.7,'7d8a80')),L(1,hills('eeeaf4',900,10,6),stop_sign(1000,920)),
      F(.8,clk),Pp('eli',720,950,1.25,'worry','clasp',anim='shiver'),F(1.2,snow(150,1.4)),amb='wind')
def S24(): # days: calendar + mum
    def cal(c,t,u):
        for i,(d,x) in enumerate((('MON',340),('TUE',720),('WED',1100),('SUN',1480))):
            if u<i*.14: continue
            box(c,x-160,200,320,310,'fbf3df',16); box(c,x-160,200,320,80,'c04a3e',0); text(c,d,x,260,56,'fbf3df'); text(c,str([2,3,4,8][i]),x,450,150,'2a1f2d')
            if i<2: line(c,[(x-100,310),(x+100,480)],'6b3a68',18); line(c,[(x+100,310),(x-100,480)],'6b3a68',18)
    return sc(Z(1.0,1.08),L(.3,floor('5a6b80','6b4330',850,'stripes')),F(.8,cal),Pp('mum',620,1010,1.15,'worry','point'),Pp('eli',1310,1010,1.25,'sad','clasp',flip=True),F(1,rain) if False else F(1,lambda c,t,u:None),amb='rain')
def S25(): # Sunday, sign
    def sign(c,t,u):
        c.save(); c.translate(960+math.sin(t*22)*5,372); c.rotate(math.sin(t*3)*2); box(c,-330,-112,660,224,'c9a06a',20,6)
        text(c,'THE LAMP IS',0,-16,70,'5a1f2a'); text(c,'STILL LIT',0,78,70,'5a1f2a'); c.restore()
        for s in (-1,1): ell(c,960+s*318+math.sin(t*22)*5,480,36,36,cast.SKIN,8)
    return sc(Z(1.0,1.18,960,540,960,480),L(.1,sky(('4a4d6a','a7a0ae'))),L(.3,hills('77758f',760,60,51),village(['9d93a8','8d8aa0'],['4f465f'],850,52,True,.55)),
      Pp('eli',960,1100,1.6,'worry','up',anim='shiver'),F(1,sign),F(1.2,snow(120)),amb='wind')
def S26(): # arrival
    def arrive(c,t,u):
        e=min(1,u/.55); e=1-(1-e)**3; x=2600-e*1440; bus(c,x,950,1.45,'thomas')
        if u<.6: glow(c,x-520,850,240,'fff0b0',.3)
    return sc(Z(1.0,1.3,960,540,1240,620),L(.1,sky(DUSK,True)),L(.3,hills('4a3a66',690,80,61),village(PLUM,ROOF,800,62,True,.6)),L(1,road('3b3550'),stop_sign(230,925)),
      Pp('eli',430,960,1.0,'surprised','up',anim='hop'),F(1,arrive),F(1.2,snow(70)),amb='bus')
def S27(): # are you Thomas - two shot closeups
    def bg(c):
        fill(c,'3b2f63','c06a62'); box(c,975,-M,W,H+2*M,'2c4a5e',30,6)
    return sc(Z(1.0,1.1,960,540,1100,520),L(.3,bg),Pp('eli',470,1320,2.3,'worry','down',lower=False,anim='breathe'),Pp('thomas',1450,1360,2.1,'surprised','down',lower=False),F(1.2,snow(60)),amb='chime')
def S28(): # hat drops
    def hat(c,t,u):
        e=min(1,max(0,(u-.55)/.25)); x=1130+e*250; y=380+e*e*560
        c.save(); c.translate(x,y); c.rotate(e*170); c.scale(1.6,1.6); ell(c,0,0,104,34,'3b4a52',10); rrect(c,-68,-64,136,68,30,'46565e',6); c.restore()
    def bare(c,t,u):
        c.save(); c.translate(1130+math.sin(t*24)*(6 if u>.35 else 0),1150); c.scale(1.6,1.6); cast.NOHAT=True; cast.person(c,'thomas','sad','hold'); cast.NOHAT=False; c.restore()
        box(c,1000,690,260,120,'c9a06a',12); text(c,'STILL LIT',1130,768,42,'5a1f2a')
    return sc(Z(1.2,1.0,1100,620,960,540),L(.1,sky(DUSK)),L(.3,hills('594873',720,80,71)),L(.6,willow_tree(300,900,1.0,'4f6258')),L(1,road()),F(1,bare),F(1,hat),Pp('eli',520,980,1.2,'worry','point'),amb='wind')
def S29(): # fifty years
    def years(c,t,u):
        for i in range(10):
            f=(i/10+t*.04)%1; text(c,str(1976+i*5),120+f*1700,290+math.sin(i*2.3)*90+i%2*80,52,'fbf3df',a=.45)
    return sc(Z(1.0,1.2,960,540,1100,560),L(.1,sky(('2b2350','7b4f6e'),True)),F(.2,years),L(.35,hills('3c2f5c',760,90,81)),L(.7,willow_house(360,900,.45)),F(.7,flame(360,798,.35,220)),L(1,road()),
      Pp('thomas',1240,970,1.3,'worry','chin',flip=True,anim='breathe'),Pp('eli',820,965,1.15,'sad','offer'),amb='wind')
def S30(): # flashback in thought
    def ghost(c,t,u):
        c.saveLayerAlpha(None,int(170*min(1,u*2.5))); ell(c,520,420,380,330,'f4e6cf',20); c.save(); c.translate(520,760); c.scale(.95,.95); cast.person(c,'nessa','sad','offer',False); c.restore(); bus(c,610,720,.4); c.restore()
    return sc(Z(1.0,1.15,960,540,800,500),L(.1,sky(NIGHT,True,(1660,180))),L(.35,hills('2c2550',800,60,91)),F(.6,ghost),L(1,hills('e9e4f2',960,10,7)),Pp('thomas',1390,1180,1.75,'sad','clasp',anim='breathe'),F(1.2,snow(100)),amb='wind')
def S31(): # pointing up the lane (low angle)
    return sc((1.45,620,800,1.0,960,470),L(.1,sky(NIGHT,True)),L(.3,hills('2c2550',700,60,101)),L(.55,village(['3a2f5c'],['221a38'],880,102,False,.5)),
      L(.8,lambda c:poly(c,[(1180,560),(1420,560),(1100,H+M),(150,H+M)],'cfc8e0',14),willow_house(1320,610,.62)),F(.8,flame(1320,470,.55,340)),
      Pp('eli',430,1050,1.2,'happy','point'),Pp('thomas',760,1070,1.25,'surprised','down'),F(1.2,snow()),amb='wind')
def S32(): # Biscuit runs
    def dust(c,t,u):
        for i in range(12):
            f=(t*2+i/12)%1; x=1500-min(1,u)*900; ell(c,x+160+f*240,930-f*70+math.sin(i*3)*30,26*(1-f)+4,20*(1-f)+4,'ffffff',0,1-f)
    return sc(Z(1.1,1.1,1250,600,700,600),L(.1,sky(NIGHT,True,(250,180))),L(.3,hills('2c2550',710,70,111)),L(.55,village(PLUM,ROOF,830,112,True,.75)),L(1,hills('e9e4f2',905,12,8)),
      Dg(1700,975,1.45,'run','happy',flip=True,move=(0,-1100),anim='gallop'),F(1,dust),F(1.2,snow(170,1.5)),amb='wind')
def S33(): # pulls scarf
    def pull(c,t,u):
        k=math.sin(t*7)*14
        curve(c,(1270,600),(1080,760+k),(900+k,720),'b8473d',42)
    return sc(Z(1.2,1.0,1000,700,960,540),L(.1,sky(NIGHT,True)),L(.3,hills('33295a',740,70,121)),L(.6,willow_tree(1750,900,1.0,'2f4a48')),L(1,hills('e9e4f2',930,10,9)),
      Pp('thomas',1270,1090,1.35,'laugh','up',move=(120,-120),anim='hop'),F(1,pull),Dg(600,990,1.45,'run2','happy',move=(70,-190),anim='tug'),F(1.2,snow(100)),amb='wind')
def S34(): # young again under window
    def young(c,t,u):
        a=min(1,max(0,(u-.45)*3))
        c.save(); c.translate(960,1010); c.scale(1.25,1.25); cast.person(c,'thomas','surprised','down'); c.restore()
        if a>0:
            c.saveLayerAlpha(None,int(255*a)); c.save(); c.translate(960,1010); c.scale(1.3,1.3); cast.person(c,'tom','surprised','down'); c.restore(); c.restore()
        for i in range(30):
            f=(t*.3+i/30)%1; ell(c,960+math.sin(i*4)*260,1000-f*760,5,5,'ffd166',0,a*(1-f))
    return sc(Z(1.0,1.2,960,540,960,520),L(.1,sky(NIGHT,True)),L(.5,willow_house(960,760,.95)),F(.5,flame(960,545,.75,560)),L(1,hills('e9e4f2',950,10,10)),F(1,young),F(1.2,snow(100)),amb='chime')
def S35(): # door opens
    def door(c,t,u):
        fill(c,'2b2148','4a3566'); o=min(1,u*2.6)
        box(c,660,70,600,860,'e8a87c',18); box(c,700,110,520,820,'ffd98a',0)
        c.save(); c.translate(960,985); c.scale(1.2,1.2); cast.person(c,'agnes','surprised','clasp'); c.restore()
        if o<1: box(c,700,110,520*(1-o)+1,820,'2f6f73',14)
        poly(c,[(700,930),(1220,930),(1500,H+M),(420,H+M)],'ffd98a',0,2,a=.35*o)
    return sc(Z(1.0,1.22,960,540,960,480),F(.8,door),Pp('thomas',300,1300,1.9,'worry','hold',d=1.1,lower=False),F(1.2,snow(60)),amb='chime')
def S36(): # you are late - extreme closeups split, diagonal
    def bg(c):
        fill(c,'e07a5f','f4b39a'); poly(c,[(1150,-M),(W+M,-M),(W+M,H+M),(770,H+M)],'2c4a6e',26,6,131)
    return sc(Z(1.1,1.0,620,520,960,540),L(.3,bg),Pp('agnes',520,1520,2.8,'sad','down',lower=False,anim='breathe'),Pp('thomas',1430,1590,2.6,'sad','down',lower=False,flip=True,anim='breathe'),amb=None)
def S37(): # hands
    def hands(c,t,u):
        e=min(1,u*2.2)
        glow(c,960,540,620,'ffb347',.3*e)
        hand(c,620+e*190,600,78,'24596b',1.15); hand(c,1300-e*190,560,-78,'6b3a68',1.0)
    return sc(Z(1.0,1.2,960,540,960,560),L(.3,lambda c:(fill(c,'3b2f4f','6b3a58'),)),L(.5,lambda c:[ell(c,x,y,r,r,'ffd166',0,.13) for x,y,r in ((300,220,90),(1650,300,130),(1420,880,70),(420,840,110),(1100,150,60))]),F(1,hands),amb='chime')
def S38(): # two bundles of tickets
    def both(c,t,u):
        r=random.Random(3)
        for side,x in ((0,560),(1,1360)):
            n=int(min(1,u/(.45 if side==0 else .75))*14)
            for i in range(n): ticket(c,x+r.uniform(-30,30),780-i*27,r.uniform(-10,10),r.choice(['f6e7c1','e9d3a0','f1cfc0'] if side==0 else ['d9e0d0','e3e8f0','f6e7c1']),'ONE WAY' if side else 'RETURN',1.25)
        line(c,[(400,640),(720,630)],'c04a3e',16); line(c,[(1200,640),(1520,630)],'35639c',16)
    return sc(Z(1.0,1.12,960,540,960,520),L(.4,floor('5a3850','8c5a3c',830)),F(1,both),Pp('agnes',290,1200,1.35,'surprised','clasp',d=1.1,lower=False),Pp('thomas',1640,1210,1.35,'happy','offer',d=1.1,flip=True,lower=False),Pp('eli',960,1180,1.1,'happy','up',d=1.15,lower=False),amb='chime')
def S39(): # two chairs, cocoa
    return sc(Z(1.25,1.0,960,660,960,540),L(.4,floor('d9a48f','6b4330',850,'stripes'),window_in(690,110,540,520,DUSK,'7fa46a'),frame_pic(130,210,220,270),clockface(1650,300,100,4,45)),
      L(.85,armchair(520,950,'5f7a5a',1.4),armchair(1400,950,'8a4f66',1.4)),Pp('agnes',520,990,1.12,'laugh','point',anim='hop'),Pp('thomas',1400,990,1.05,'laugh','up',anim='hop',flip=True),
      L(1,table(960,860,360),mug(880,838,'2f6f73'),mug(1040,838,'c04a3e'),lambda c:lamp(c,960,660,.55) if False else None),F(1,steam(880,750)),F(1,steam(1040,750)),Dg(940,1060,.7,'sleep',d=1.15),amb='ticks')
def S40(): # ending: the whole lane
    def wave(c,t,u): pass
    return sc((1.7,960,620,1.0,960,540),L(.1,sky(NIGHT,True,(1620,170))),L(.25,hills('2c2550',660,100,141)),L(.45,village(PLUM,ROOF,740,142,True,.45)),L(.7,village(PLUM,ROOF,860,143,True,.65)),
      L(1,hills('e9e4f2',950,10,11),willow_house(960,975,.8),willow_tree(330,985,.8,'2f4a48')),F(1,flame(960,790,.68,620)),Pp('eli',1500,1010,.8,'happy','wave',anim='breathe'),Dg(1700,1020,.55,'stand','happy'),F(1.2,snow()),amb='chime')
ALL=[globals()['S%d'%i] for i in range(41)]
CHAPTERS={0:'I.  The Window',4:'II.  The Boy',8:'III.  The Last Bus',15:'IV.  The Search',23:'V.  Waiting',26:'VI.  The Old Man',35:'VII.  Home'}
