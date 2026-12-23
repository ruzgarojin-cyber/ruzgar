from kit import *
SKIN='f2c3a0'
NOHAT=False
LOOK=dict(
 agnes=dict(h=1.0,coat='6b3a68',trim='e8a87c',hair='ece6e2',pants='3d2b47'),
 eli=dict(h=.72,coat='2f6f73',trim='e9a93a',hair='c2502a',pants='27354f'),
 thomas=dict(h=1.08,coat='24596b',trim='b9c4c9',hair='eeeeee',pants='2b2f3a'),
 nessa=dict(h=.98,coat='c04a3e',trim='f0d9b5',hair='2a1a1f',pants='3a2430'),
 tom=dict(h=1.05,coat='35639c',trim='d8b45a',hair='5a3420',pants='2a3148'),
 mum=dict(h=1.0,coat='7d8f4e',trim='f0e2c0',hair='8a4a2a',pants='3c4430'),
 baker=dict(h=.98,coat='e8e0d0',trim='c8553d',hair='3b2a20',pants='6a5a50'),
 post=dict(h=1.04,coat='3a4a7a',trim='d94f4f',hair='22180f',pants='232a44'),
 flora=dict(h=.95,coat='d9748a',trim='7fa46a',hair='d9a441',pants='5a3b52'),
 driver=dict(h=1.0,coat='5a5f6b',trim='e9a93a',hair='9a9a9a',pants='2d3038'))
def face(c,who,expr,hy):
    L=LOOK[who]; ink='2a1f2d'
    for ex in (-30,34):
        if expr in('closed','laugh'): curve(c,(ex-14,hy-6),(ex,hy-20 if expr=='laugh' else hy+6),(ex+14,hy-6),ink,7)
        else:
            ry=17 if expr=='surprised' else 12
            ell(c,ex,hy-8,9,ry,ink,0); ell(c,ex+3,hy-13,3,3,'ffffff',0)
    b={'sad':(-6,-18),'angry':(-20,-2),'surprised':(-22,-24),'worry':(-4,-20)}.get(expr,(-8,-12))
    line(c,[(-48,hy-36+b[0]+6),(-16,hy-36+b[1]+12)],ink,7); line(c,[(20,hy-36+b[1]+12),(52,hy-36+b[0]+6)],ink,7)
    ell(c,6,hy+16,14,17,'e58d76',3)
    ell(c,-52,hy+24,17,10,'ee8f8a',0,.55); ell(c,62,hy+24,17,10,'ee8f8a',0,.55)
    if expr in('happy','laugh'): 
        p=skia.Path(); p.moveTo(-24,hy+44); p.quadTo(6,hy+84,36,hy+44); p.close(); paper(c,p,'7a2f3c',0)
    elif expr in('sad','worry'): curve(c,(-18,hy+60),(6,hy+42),(30,hy+60),ink,7)
    elif expr=='surprised': ell(c,6,hy+57,13,17,'5a2530',0)
    elif expr=='angry': ell(c,6,hy+56,24,13,'5a2530',0)
    else: curve(c,(-16,hy+50),(6,hy+62),(28,hy+50),ink,7)
    if who=='agnes':
        for ex in (-30,34): c.drawCircle(ex,hy-8,28,P('b9875a',1,6))
        line(c,[(-2,hy-10),(6,hy-10)],'b9875a',6)
    if who=='thomas':
        for s in (-1,1): ell(c,6+s*26,hy+36,30,13,'f4f4f4',5)
def person(c,who,expr='calm',arms='down',lower=True):
    L=LOOK[who]; hy=-405
    if who=='nessa': poly(c,[(-70,-450),(-120,-330),(-112,-150),(-76,-150),(-62,-320)],L['hair'],6)
    if lower:
        for s in (-1,1):
            box(c,s*34-21,-150,42,135,L['pants'],4,2); ell(c,s*40,-10,38,19,'231b22',4)
    # coat, bell-shaped cut paper
    poly(c,[(-58,-318),(58,-318),(112,-96),(60,-82),(0,-100),(-60,-82),(-112,-96)],L['coat'],12,3,len(who))
    line(c,[(0,-300),(0,-108)],L['trim'],6,.9)
    for k in range(3): ell(c,16,-260+k*52,8,8,L['trim'],3)
    A={'down':((-112,-160),(112,-160)),'wave':((-112,-160),(150,-420)),'point':((-112,-160),(205,-300)),'hold':((-40,-200),(44,-200)),
       'up':((-105,-520),(108,-520)),'clasp':((-18,-215),(22,-215)),'offer':((60,-225),(170,-235)),'chin':((-112,-160),(34,-330))}[arms]
    for s,(hx_,hy_) in zip((-1,1),A):
        sx=s*52; mx=(sx+hx_)/2+s*34; my=(-285+hy_)/2+22
        curve(c,(sx+3,-280),(mx+3,my+8),(hx_+3,hy_+8),'0a0714',42,.22)
        curve(c,(sx,-285),(mx,my),(hx_,hy_),L['coat'],40)
        ell(c,hx_,hy_,23,23,SKIN,5)
    if who=='agnes':
        poly(c,[(-92,-308),(92,-308),(0,-190)],L['trim'],8,3,7); ell(c,0,hy-112,52,46,L['hair'],8); line(c,[(-40,hy-150),(48,hy-96)],'b9875a',7)
    if who=='eli':
        poly(c,[(-72,-330),(72,-330),(64,-282),(-64,-282)],L['trim'],8); poly(c,[(34,-300),(86,-296),(104,-170),(62,-166)],L['trim'],8,4,3)
        for k in range(4): line(c,[(68+k*11,-170),(70+k*11,-146)],L['trim'],7)
    if who=='thomas': poly(c,[(-60,-326),(60,-326),(48,-288),(-48,-288)],'b8473d',6); poly(c,[(-46,-300),(-6,-298),(-18,-182),(-58,-190)],'b8473d',7)
    if who in ('agnes','mum','flora'): ell(c,0,hy-22,102,104,L['hair'],9)
    ell(c,0,hy,88,94,SKIN,10)
    if who=='agnes': poly(c,[(-90,hy-22),(-60,hy-92),(0,hy-102),(64,hy-90),(90,hy-22),(40,hy-60),(0,hy-70),(-44,hy-56)],L['hair'],5)
    elif who=='eli': poly(c,[(-96,hy-4),(-106,hy-76),(-62,hy-92),(-54,hy-136),(-10,hy-106),(30,hy-146),(48,hy-104),(100,hy-96),(90,hy-50),(108,hy-14),(64,hy-52),(10,hy-60),(-52,hy-46)],L['hair'],7,4,2)
    elif who=='thomas' and NOHAT:
        for s in (-1,1): ell(c,s*84,hy-6,22,42,L['hair'],4)
        curve(c,(-40,hy-86),(0,hy-108),(30,hy-90),L['hair'],9)
    elif who=='thomas':
        for s in (-1,1): ell(c,s*84,hy-6,22,42,L['hair'],4)
        ell(c,0,hy-76,104,34,'3b4a52',9); rrect(c,-68,hy-140,136,68,30,'46565e',6)
    elif who=='tom':
        ell(c,0,hy-70,92,44,L['hair'],4); rrect(c,-78,hy-134,156,66,30,'2c4f7c',8); box(c,30,hy-84,96,18,'223d61',5)
    elif who=='nessa': poly(c,[(-92,hy+6),(-74,hy-88),(0,hy-106),(76,hy-84),(92,hy-4),(52,hy-54),(-10,hy-62),(-60,hy-40)],L['hair'],5)
    elif who=='baker': ell(c,0,hy-134,86,52,'fbf7ee',8); box(c,-66,hy-118,132,44,'fbf7ee',5); ell(c,-70,hy-40,26,34,L['hair'],0)
    elif who=='post': rrect(c,-84,hy-130,168,62,24,'2b3760',8); box(c,-96,hy-80,192,18,'d94f4f',4)
    elif who=='driver': rrect(c,-86,hy-122,172,56,26,'2d3038',8); box(c,-40,hy-106,80,16,'e9a93a',3)
    else:
        poly(c,[(-90,hy-10),(-70,hy-90),(0,hy-108),(72,hy-88),(92,hy-10),(40,hy-58),(-30,hy-50)],L['hair'],5)
        if who=='flora': ell(c,62,hy-86,24,24,'fbe3ea',5); ell(c,62,hy-86,9,9,'e9a93a',0)
    face(c,who,expr,hy)
def dog(c,pose='stand',expr='calm'):
    body,ear,belly='b97536','6b3a22','e9c08a'
    if pose=='sleep':
        ell(c,0,-70,210,78,body,14); ell(c,-6,-42,170,40,belly,0)
        curve(c,(-190,-70),(-270,-20),(-150,-14),body,30)
        ell(c,160,-70,82,66,body,12); ell(c,228,-48,52,34,belly,8); ell(c,272,-56,17,14,'2a1f2d',3)
        curve(c,(150,-86),(170,-72),(192,-86),'2a1f2d',7); ell(c,118,-70,36,66,ear,9); return
    for i,x in enumerate((-150,-104,66,112)):
        off=(26 if i%2 else -26) if pose in('run','run2') else 0
        if pose=='run2': off=-off
        line(c,[(x,-90),(x+off,-18)],ear if i in(1,2) else body,34); ell(c,x+off+8,-12,26,15,belly,3)
    curve(c,(-190,-140),(-300,-170),(-268,-268),body,30)
    rrect(c,-206,-178,390,112,56,body,14); ell(c,-10,-92,150,28,belly,0)
    poly(c,[(92,-168),(150,-270),(212,-236),(176,-112)],body,6)
    box(c,112,-196,96,22,'c04a3e',4,2); ell(c,168,-164,15,15,'f2c14e',4)
    ell(c,178,-266,80,70,body,12); ell(c,246,-240,54,36,belly,8); ell(c,292,-250,19,16,'2a1f2d',3)
    ell(c,196,-284,10,13,'2a1f2d',0); ell(c,200,-289,4,4,'ffffff',0)
    if expr=='happy': ell(c,252,-200,15,24,'e5707a',4)
    ell(c,128,-236,36,78,ear,10)
