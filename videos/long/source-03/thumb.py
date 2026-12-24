import sys; sys.path.insert(0,'.')
from kit import *; import cast, scenes as S
W_,H_=1280,720
s=skia.Surface(1280,720); c=s.getCanvas()
fill(c,'f4f0fa','cfc8e4')
c.save(); c.translate(0,0)
S.trail('mouse',S.line_pts(30,640,720,530,8),2.1,True,0,.001)(c,9,1)
S.wings(850,515,1.05,True)(c,9,1)
c.restore()
S.lane_people(c,'eli',1080,800,1.3,'surprised','chin')
box(c,40,40,860,250,'2b1f3a',18,4,5)
text(c,'THE TRACKS',470,150,100,'fbf3df'); text(c,'JUST STOP...',470,255,100,'ffd166')
s.makeImageSnapshot().save('thumb.jpg',skia.kJPEG,92)
