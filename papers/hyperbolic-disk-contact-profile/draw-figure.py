#!/usr/bin/env python3
from pathlib import Path
import math
from cmath import exp
from xml.sax.saxutils import escape
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

D=Path(__file__).resolve().parent
dark="#173d37"; green="#23715c"; gray="#809d92"; oil="#31433e"; orange="#a34c29"; paper="#ffffff"
class Drawing:
 def __init__(self,width,height,name,pdf=False):
  self.w,self.h=width,height;self.dx=self.dy=0;self.base=D/name
  self.el=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="ttl info"><title id="ttl">Closing two fans in the hyperbolic triangular tiling</title><desc id="info">Left: the seven triangles around the first center. Right: five new triangles and two shared triangles complete the second fan. The orange-ringed vertices have three earlier neighbours.</desc>']
  self.can=canvas.Canvas(str(D/'closing-fans.pdf'),pagesize=(width,height),invariant=1) if pdf else None
  if self.can:self.can.setTitle("Closing two fans in the hyperbolic triangular tiling");self.can.setAuthor("Alexander Tolmachev")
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

# Poincare coordinates before converting to the Klein model. The first
# two adjacent stars are translated within the disk only to center each drawing.
a=2*math.pi/7; R=math.sqrt(1-4*math.sin(math.pi/7)**2)
z=[0j]+[R*exp(1j*i*a) for i in range(7)]
def undo(w):return (w+R)/(1+R*w)
for j in range(2,6):z.append(undo(R*exp(1j*(math.pi+j*a))))
assert abs(undo(R*exp(1j*(math.pi+a)))-z[7])<1e-12
assert abs(undo(R*exp(1j*(math.pi+6*a)))-z[2])<1e-12
e0=[(0,j) for j in range(1,8)]+[(j,j%7+1) for j in range(1,8)]
e1=[(1,j) for j in range(8,12)]+list(zip([7,8,9,10,11],[8,9,10,11,2]))
edges={frozenset(e) for e in e0+e1}
for j,p in enumerate(z):
 for i,q in enumerate(z[:j]):
  rho=abs((p-q)/(1-p.conjugate()*q))
  assert rho>=R-1e-12
  assert (abs(rho-R)<1e-12)==(frozenset((i,j)) in edges)
def panel(d,side):
 ids=list(range(8 if side==0 else 12)); t=0 if side==0 else R/(1+math.sqrt(1-R*R))
 def klein(p):
  w=(p-t)/(1-t*p); return 2*w/(1+abs(w)**2)
 K=[klein(z[i]) for i in ids];xx=[x.real for x in K];yy=[x.imag for x in K]
 scale=min(197/(max(xx)-min(xx)),127/(max(yy)-min(yy)))
 def at(i):
  w=K[i];return (135+(w.real-(max(xx)+min(xx))/2)*scale,101-(w.imag-(max(yy)+min(yy))/2)*scale)
 d.txt(12,17,['A. Fill around vertex 0','B. Fill around vertex 1'][side],12,bold=True)
 for i,j in e0:d.line(at(i),at(j),gray if side else green,1.05 if side else 1.65)
 if side:
  for i,j in e1:d.line(at(i),at(j),green,1.85)
 for i in ids:
  p=at(i)
  if i==(7 if not side else 11):d.circ(p,4.35,orange,1.65,paper);d.dot(p,orange,1.65)
  else:d.dot(p,green if i==0 or i>=8 or not side else gray,2.4)
 for i in ([0,1,2,3,4,5,6,7] if not side else [0,1,2,7,8,9,10,11]):
  x,y=at(i)
  if i==0:dx,dy=(-8,-5)
  elif i==1 and side:dx,dy=(-3,-8)
  elif i==2 and side:dx,dy=(0,-6)
  elif i==7 and side:dx,dy=(-1,13)
  else:
   dx=x-135;dy=y-101;l=math.hypot(dx,dy);dx,dy=10*dx/l,11*dy/l+3
  d.txt(x+dx,y+dy,str(i),9.2,orange if i==(7 if not side else 11) else oil,'middle',i in (0,1,7,11))
 d.txt(135,193,['The fifth new vertex closes this fan.','The fourth new vertex closes the next.'][side],9.5,oil,'middle')
for mobile in (False,True):
 d=Drawing(271 if mobile else 542,408 if mobile else 202,'closing-fans-mobile.svg' if mobile else 'closing-fans.svg',not mobile)
 panel(d,0);d.dx=0 if mobile else 271; d.dy=206 if mobile else 0;panel(d,1);d.save()
