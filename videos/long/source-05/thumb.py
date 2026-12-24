import sys; sys.path.insert(0,'.')
from kit import *; from sets import *; import cast, base as S
def lane_people(c,who,x,y,s,expr,arms):
    c.save(); c.translate(x,y); k=s*cast.LOOK[who]['h']; c.scale(k,k); cast.person(c,who,expr,arms); c.restore()
s=skia.Surface(1280,720); c=s.getCanvas()
sky(NIGHT,True,(1180,90))(c)
glow(c,940,470,330,'ffb347',.25); lamp(c,900,590,1.9)
box(c,750,690,300,40,'8c5a3c',10)
lane_people(c,'eli',1130,720,1.45,'surprised','up')
lane_people(c,'agnes',270,850,1.0,'worry','clasp')
box(c,40,40,880,250,'fbf3df',18,4,5)
text(c,'THE LAMP',480,150,108,'2a1f2d'); text(c,'WENT OUT...',480,262,108,'c04a3e')
s.makeImageSnapshot().save('thumb.jpg',skia.kJPEG,92)
