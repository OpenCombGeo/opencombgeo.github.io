"""Reproduce the two-panel diagram as PDF and desktop/mobile SVG. No external files."""
import sys,math,html
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from fractions import Fraction as Q
D=Path(sys.argv[1]);D.mkdir(parents=True,exist_ok=True)
ink='#243738'; muted='#566a69'; accent='#00685f'; pale='#dceee9'; soft='#e9fffa'; grid='#a8bbb7'; grey='#eff3f2'; bronze='#9c4a27'; white='#ffffff'
class Art:
 def __init__(self,w,h,pdf=None):
  self.w,self.h=w,h;self.c=canvas.Canvas(str(pdf),pagesize=(w,h),invariant=True,pageCompression=1) if pdf else None
  if self.c:self.c.setTitle('A row of directions and its support loss');self.c.setAuthor('Alexander Tolmachev')
  self.svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>Ordered slope rows and their support loss</title>'];self.dx=self.dy=0
 def offset(self,x,y):self.dx=x;self.dy=y
 def pts(self,p):return [(x+self.dx,y+self.dy) for x,y in p]
 def line(self,x,y,X,Y,col=ink,lw=1,dash=False):
  ((x,y),(X,Y))=self.pts([(x,y),(X,Y)]);da=' stroke-dasharray="4 3"' if dash else ''; self.svg.append(f'<path d="M{x:.3f},{y:.3f} L{X:.3f},{Y:.3f}" fill="none" stroke="{col}" stroke-width="{lw}"{da}/>')
  if self.c:
   c=self.c;c.saveState();c.setStrokeColor(HexColor(col));c.setLineWidth(lw)
   if dash:c.setDash(4,3)
   c.line(x,self.h-y,X,self.h-Y);c.restoreState()
 def poly(self,arr,fill=None,col=None,lw=1):
  ps=self.pts(arr); pts=' '.join(f'{x:.3f},{y:.3f}' for x,y in ps);self.svg.append(f'<polygon points="{pts}" fill="{fill or "none"}" stroke="{col or "none"}" stroke-width="{lw}"/>')
  if self.c:
   c=self.c;c.saveState();q=c.beginPath();q.moveTo(ps[0][0],self.h-ps[0][1])
   for x,y in ps[1:]:q.lineTo(x,self.h-y)
   q.close()
   if col:c.setStrokeColor(HexColor(col));c.setLineWidth(lw)
   if fill:c.setFillColor(HexColor(fill))
   c.drawPath(q,stroke=bool(col),fill=bool(fill));c.restoreState()
 def circ(self,x,y,r,col):
  x+=self.dx;y+=self.dy;self.svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>')
  if self.c:self.c.setFillColor(HexColor(col));self.c.circle(x,self.h-y,r,fill=1,stroke=0)
 def text(self,x,y,s,size=11,col=ink,bold=False,center=False):
  x+=self.dx;y+=self.dy;self.svg.append(f'<text x="{x}" y="{y}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" fill="{col}" font-weight="{"bold" if bold else "normal"}" text-anchor="{"middle" if center else "start"}">{html.escape(s)}</text>')
  if self.c:
   c=self.c;c.setFillColor(HexColor(col));c.setFont('Helvetica-Bold' if bold else 'Helvetica',size);(c.drawCentredString if center else c.drawString)(x,self.h-y,s)
 def arrow(self,x,y,X,Y,col,lw=1.5,tip=4):
  self.line(x,y,X,Y,col,lw);theta=math.atan2(Y-y,X-x)
  self.poly([(X,Y),(X-tip*math.cos(theta-.52),Y-tip*math.sin(theta-.52)),(X-tip*math.cos(theta+.52),Y-tip*math.sin(theta+.52))],col)
 def end(self,svg=None):
  if self.c:self.c.showPage();self.c.save()
  if svg:svg.write_text('\n'.join(self.svg+['</svg>'])+'\n')
def pa(a):
 a.text(8,18,'A   Normal directions',15,ink,True)
 x0,x1=35,265
 a.poly([(x0,77),(x1,77),(x1,115),(x0,115)],pale)
 for y in (39,77,115,153):a.line(x0,y,x1,y,grid,.7)
 for y in (58,96,134):a.line(x0,y,x1,y,grid,.8,True)
 a.arrow(x0,154,x0,31,muted,1.2,5);a.arrow(x0,154,274,154,muted,1.2,5)
 a.text(23,39,'b',12);a.text(270,170,'a',12)
 for x,y in [(51,56),(112,65),(174,51),(238,61),(57,139),(96,123),(170,140),(239,129)]:a.circ(x,y,3.8,muted)
 for i,(x,y) in enumerate([(62,101),(135,88),(219,100)],1):
  a.circ(x,y,4.6,accent);a.text(x+7,y-5,str(i),11,accent,True)
 a.text(149,173,'Each row runs left to right',10,muted,False,True)
def pb(a):
 a.text(8,18,'B   Support on one row',15,ink,True)
 m=[Q(-1),Q(-1,2),Q(0),Q(1,2),Q(1)]
 fx=lambda x,sl:max(c*x-c*c for c in sl)
 px=lambda x:150+57*float(x)
 py=lambda y:92-47*float(y)
 allxs=sorted(set([Q(-2),Q(2)]+[p+q for p in m for q in m if -2<=p+q<=2]))
 up=[(px(x),py(fx(x,m))) for x in allxs];down=[(px(x),py(fx(x,[m[0],m[-1]]))) for x in allxs]
 a.poly(up+down[::-1],pale)
 for line,col,dsh in ((up,accent,False),(down,muted,True)):
  for (x,y),(X,Y) in zip(line,line[1:]):a.line(x,y,X,Y,col,1.8,dsh)
 curr=m[:]
 for x,delet in zip([Q(-1),Q(0),Q(1)],[Q(-1,2),Q(0),Q(1,2)]):
  before=fx(x,curr);curr.remove(delet);after=fx(x,curr);assert before-after==Q(1,4)
  a.arrow(px(x),py(before),px(x),py(after),bronze,1.7,4.8)
 a.text(px(Q(2,5)),py(Q(-2,5)),'W',12,accent,True)
 a.line(30,157,48,157,accent,1.9);a.text(53,161,'before',10,muted)
 a.line(105,157,123,157,muted,1.6,True);a.text(128,161,'after',10,muted)
 a.arrow(178,151,178,162,bronze,1.5,4);a.text(184,161,'one cut',10,muted)
for mob in (False,True):
 w,h=(282,367) if mob else (568,183)
 a=Art(w,h,None if mob else D/'slope-sweep.pdf');pa(a);a.offset(0 if mob else 284,185 if mob else 0);pb(a);a.end(D/('slope-sweep-mobile.svg' if mob else 'slope-sweep.svg'))
