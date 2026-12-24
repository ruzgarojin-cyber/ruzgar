import math, random, skia
W,H,M=1920,1080,240
def C(h,a=1): return skia.Color(int(h[0:2],16),int(h[2:4],16),int(h[4:6],16),int(255*a))
def P(h,a=1,w=0,blur=0):
    p=skia.Paint(AntiAlias=True,Color=C(h,a))
    if w: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    return p
def torn(pts,j=5,step=26,seed=1):
    r=random.Random(seed); path=skia.Path(); out=[]
    for i in range(len(pts)):
        (x1,y1),(x2,y2)=pts[i],pts[(i+1)%len(pts)]; n=max(1,int(math.hypot(x2-x1,y2-y1)/step))
        for k in range(n):
            f=k/n; out.append((x1+(x2-x1)*f+r.uniform(-j,j),y1+(y2-y1)*f+r.uniform(-j,j)))
    path.addPoly([skia.Point(*q) for q in out],True); return path
def paper(c,path,col,d=10,a=1):
    if d:
        c.save(); c.translate(d*.5,d); c.drawPath(path,P('0a0714',.32*a,blur=d*.7)); c.restore()
    c.drawPath(path,P(col,a))
def poly(c,pts,col,d=10,j=3,seed=1,a=1): paper(c,torn(pts,j,26,seed),col,d,a)
def box(c,x,y,w,h,col,d=10,j=3,seed=1,a=1): poly(c,[(x,y),(x+w,y),(x+w,y+h),(x,y+h)],col,d,j,seed,a)
def ell(c,x,y,rx,ry,col,d=8,a=1):
    p=skia.Path(); p.addOval(skia.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry)); paper(c,p,col,d,a)
def rrect(c,x,y,w,h,r,col,d=8,a=1):
    p=skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r)); paper(c,p,col,d,a)
def line(c,pts,col,w,a=1):
    p=skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    c.drawPath(p,P(col,a,w))
def curve(c,a_,m,b,col,w,a=1):
    p=skia.Path(); p.moveTo(*a_); p.quadTo(*m,*b); c.drawPath(p,P(col,a,w))
def glow(c,x,y,r,col='ffc24d',a=.5):
    sh=skia.GradientShader.MakeRadial((x,y),r,[C(col,a),C(col,a*.35),C(col,0)],[0,.45,1])
    p=skia.Paint(Shader=sh,AntiAlias=True); p.setBlendMode(skia.BlendMode.kPlus if a<.6 else skia.BlendMode.kSrcOver); c.drawCircle(x,y,r,p)
def fill(c,top,bot):
    c.drawRect(skia.Rect.MakeLTRB(-M,-M,W+M,H+M),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,H)],[C(top),C(bot)])))
def font(size,name='DejaVu Serif',bold=True,italic=False):
    st=skia.FontStyle(700 if bold else 400,5,skia.FontStyle.kItalic_Slant if italic else skia.FontStyle.kUpright_Slant)
    f=skia.Font(skia.Typeface(name,st),size); f.setEdging(skia.Font.Edging.kAntiAlias); return f
def text(c,s,x,y,size,col,center=True,italic=False,bold=True,a=1):
    f=font(size,bold=bold,italic=italic)
    if center: x-=f.measureText(s)/2
    c.drawString(s,x,y,f,P(col,a))
