#!/usr/bin/env python3
from pathlib import Path
import math
from fractions import Fraction as F
from xml.sax.saxutils import escape
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

D=Path(__file__).resolve().parent
dark="#173d37"; green="#23715c"; gray="#809d92"; oil="#31433e"; orange="#a34c29"; paper="#ffffff"
class Drawing:
 def __init__(self,width,height,name,pdf=False,figure_name="odd-chords",description=None):
  self.w,self.h=width,height;self.dx=self.dy=0;self.base=D/name
  oldtitle="Odd chords and a forced rotation"; olddesc="An eleven-vertex unit-chord cycle and a chord of length three; a pair of concyclic triangles of sides seven and three, five, seven. The two vertices opposite their shared side are forced to share a color."
  title,desc=description if description is not None else (oldtitle,olddesc)
  self.el=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="ttl info"><title id="ttl">{escape(title)}</title><desc id="info">{escape(desc)}</desc>']
  self.can=canvas.Canvas(str(D/(figure_name+'.pdf')),pagesize=(width,height),invariant=1) if pdf else None
  if self.can:self.can.setTitle(title);self.can.setAuthor("Alexander Tolmachev")
 def line(self,a,b,color,width=1,dash=False):
  x,y=a[0]+self.dx,a[1]+self.dy;xx,yy=b[0]+self.dx,b[1]+self.dy;ds=' stroke-dasharray="2.8 3"' if dash else ''
  self.el.append(f'<line x1="{x:.5f}" y1="{y:.5f}" x2="{xx:.5f}" y2="{yy:.5f}" stroke="{color}" stroke-width="{width}" stroke-linecap="round"{ds}/>')
  if self.can:
   p=self.can;p.setStrokeColor(HexColor(color));p.setLineWidth(width);p.setLineCap(1);p.setDash([2.8,3] if dash else []);p.line(x,self.h-y,xx,self.h-yy)
 def circ(self,p,r,color,width=1,fill=None):
  x,y=p[0]+self.dx,p[1]+self.dy;fc=fill or "none"
  self.el.append(f'<circle cx="{x:.5f}" cy="{y:.5f}" r="{r:.5f}" stroke="{color}" fill="{fc}" stroke-width="{width}"/>')
  if self.can:
   c=self.can;c.setDash([]);c.setStrokeColor(HexColor(color));c.setLineWidth(width)
   if fill:c.setFillColor(HexColor(fill))
   c.circle(x,self.h-y,r,stroke=1,fill=int(bool(fill)))
 def dot(self,p,color,r=2.8):self.circ(p,r,color,1,color)
 def txt(self,x,y,txt,sz=10,c=dark,where="start",bold=False):
  x+=self.dx;y+=self.dy; weight="bold" if bold else "normal"
  self.el.append(f'<text x="{x:.5f}" y="{y:.5f}" text-anchor="{where}" fill="{c}" font-family="Helvetica,Arial,sans-serif" font-size="{sz}" font-weight="{weight}">{escape(txt)}</text>')
  if self.can:
   p=self.can;p.setFont("Helvetica-Bold" if bold else "Helvetica",sz);p.setFillColor(HexColor(c))
   {"start":p.drawString,"middle":p.drawCentredString,"end":p.drawRightString}[where](x,self.h-y,txt)
 def save(self):
  self.base.write_text("\n".join(self.el+["</svg>"])+"\n",encoding="utf-8")
  if self.can:self.can.showPage();self.can.save()

def left(d):
 d.txt(12,17,"A. A cycle that survives all odd chords",12,bold=True)
 center=(125,108); rad=65; d.circ(center,rad,gray,.72)
 def point(theta):return center[0]+rad*math.cos(theta),center[1]+rad*math.sin(theta)
 ang=-math.pi/2
 verts=[point(ang+i*2*math.pi/11) for i in range(11)]
 for a,b in zip(verts,verts[1:]+verts[:1]):d.line(a,b,green,1.8)
 r=1/(2*math.sin(math.pi/11)); end=point(ang+2*math.asin(3/(2*r)))
 d.line(verts[0],end,orange,1.8)
 for v in verts:d.dot(v,green,2.4)
 d.circ(end,2.85,orange,1.4,paper)
 d.txt(157,111,"3",12,orange,bold=True)
 # Show a unit edge at the left of the polygon.
 p,q=verts[8],verts[9];d.txt(min(p[0],q[0])-8,(p[1]+q[1])/2+4,"1",12,green,"end",True)
 d.txt(125,194,"The polygon is fixed pointwise.",9.6,oil,"middle")

def right(d):
 d.txt(10,17,"B. A rotation forced by two triangles",12,bold=True)
 # Store exact coordinates as (x,y/sqrt(3)); all squared lengths are rational.
 A=(F(0),F(7,3)); B=(F(-7,2),F(-7,6)); C=(F(7,2),F(-7,6)); X=(F(-8,7),F(-47,21))
 def dd(a,b):return (a[0]-b[0])**2+3*(a[1]-b[1])**2
 for p,q,v in [(A,B,49),(B,C,49),(C,A,49),(B,X,9),(C,X,25),(A,X,64)]:assert dd(p,q)==v
 assert all(dd(p,(0,0))==F(49,3) for p in (A,B,C,X))
 mid=(128,107);rad=63; scale=rad*math.sqrt(3)/7
 def xy(p):return mid[0]+scale*float(p[0]),mid[1]-scale*math.sqrt(3)*float(p[1])
 a,b,c,x=map(xy,(A,B,C,X));d.circ(mid,rad,gray,.72)
 d.line(a,x,orange,1.05,True)
 for p,q in [(a,b),(b,c),(c,a),(b,x),(c,x)]:d.line(p,q,green,1.7)
 for p in [b,c]:d.dot(p,dark)
 for p in [a,x]:d.circ(p,3.55,orange,1.7,paper)
 d.txt(a[0]+8,a[1]-1,"A",11,dark,bold=True);d.txt(b[0]-8,b[1]+1,"B",11,dark,"end",True)
 d.txt(c[0]+8,c[1]+3,"C",11,dark,bold=True);d.txt(x[0]-7,x[1]+8,"X",11,dark,"end",True)
 d.txt(mid[0]-1,b[1]-4,"7",11,green,"middle",True)
 d.txt((b[0]+x[0])/2-5,(b[1]+x[1])/2+9,"3",10,green,"end",True)
 d.txt((c[0]+x[0])/2+5,(c[1]+x[1])/2+12,"5",10,green,"start",True)
 d.txt(128,194,"A and X must have the same color.",9.6,oil,"middle")


def first_radius(d):
 # Unit-circle positions are stored as x + i*y*sqrt(35).
 # The actual squared radius is 81/35. Verify both triangles exactly.
 u,Fv=F(-17,18),F(1,18)
 pts=[(F(1),F(0))]
 for j in range(3):
  x,y=pts[-1];pts.append((u*x-35*Fv*y,Fv*x+u*y))
 def length2(p,q):return F(81,35)*((p[0]-q[0])**2+35*(p[1]-q[1])**2)
 assert all(x**2+35*y**2==1 for x,y in pts)
 assert all(length2(pts[i],pts[i+1])==9 for i in range(3))
 assert all(length2(pts[i],pts[i+2])==1 for i in range(2))
 assert length2(pts[0],pts[3]) not in (1,9)
 X,Y=107,79; rad=64;phi=math.radians(29)
 def xy(p):
  x,y=float(p[0]),math.sqrt(35)*float(p[1]);return (X+rad*(x*math.cos(phi)-y*math.sin(phi)),Y-rad*(x*math.sin(phi)+y*math.cos(phi)))
 ps=list(map(xy,pts));d.circ((X,Y),rad,gray,.72)
 for i in range(3):d.line(ps[i],ps[i+1],green,1.8)
 for i in range(2):d.line(ps[i],ps[i+2],orange,2.1,True)
 for j,(x,y) in enumerate(ps):
  if j in (0,3):d.circ((x,y),3.7,dark,1.7,paper)
  else:d.dot((x,y),dark,2.7)
  off=[(8,-6),(-16,12),(7,12),(-16,-5)][j];lx,ly=x+off[0],y+off[1]
  d.txt(lx,ly,"x",12,dark,bold=True);d.txt(lx+6.8,ly+2.6,str(j),8,dark)
 d.line((193,59),(212,59),green,1.8);d.txt(221,63,"Length 3",11,oil)
 d.line((193,87),(212,87),orange,2.1,True);d.txt(221,91,"Length 1",11,oil)

if __name__=="__main__":
 s=Drawing(542,202,"odd-chords.svg",True);left(s);s.dx=272;right(s);s.save()
 s=Drawing(271,408,"odd-chords-mobile.svg");left(s);s.dy=206;right(s);s.save()


 s=Drawing(291,158,"first-radius.svg",True,figure_name="first-radius",description=("The first four-color radius","On one circle four successive rotation points form overlapping triangles with sides one, three and three. The two vertices opposite the common side must receive the same color."));first_radius(s);s.save()
