#!/usr/bin/env python3
"""Draw a pedagogical three-line packing. Coordinates are exact before projection."""
from fractions import Fraction
from itertools import combinations
from math import sqrt
from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
P=Path(__file__).resolve().parent
V=[(2,0),(1,1),(-1,1),(-2,0),(-1,-1),(1,-1)]
dot=lambda u,v:Fraction(u[0]*v[0]+3*u[1]*v[1],4)
assert all(dot(z,z)==1 for z in V)
edges=[(i,j) for i,j in combinations(range(6),2) if dot(V[i],V[j])==Fraction(1,2)]
assert set(edges)=={(0,1),(1,2),(2,3),(3,4),(4,5),(0,5)}
assert all(dot(V[i],V[j])==Fraction(-1,2) for i,j in combinations([0,2,4],2))
assert tuple(map(sum,zip(*(V[i] for i in [0,2,4]))))==(0,0)
assert max(len(S) for k in range(7) for S in combinations(range(6),k) if not any(i in S and j in S for i,j in edges))==3
U=[(a/2,sqrt(3)*b/2) for a,b in V];base='#21483f';jade='#1c6656';pale='#e9f2ed';muted='#a3b6ad';ink='#19332d';warm='#a05a33';light='#f9ede2';gray='#62746b';tan='#d9b8a2'; PW,PH=246,186
# Commands in top-down points; exactly one drawing feeds desktop/mobile/PDF.
def build(vertical=False):
 c=[]
 for n in range(2):
  left=(0 if vertical else n*PW);top=(n*PH if vertical else 0);cx,cy=left+PW/2,top+95; R=45
  def pt(i):return (cx+R*U[i][0],cy-R*U[i][1]);
  def ln(a,b,color,w,d=''):c.append(('line',*a,*b,color,w,d))
  def circ(x,y,r,stroke,w,fill='none',dash=''):c.append(('circle',x,y,r,stroke,w,fill,dash))
  def label(x,y,t,z,color=ink):c.append(('text',x,y,t,z,color))
  label(cx,top+13,['Closest pairs','An independent set'][n],13)
  if n==0:
   for i in range(6):circ(*pt(i),R/2,muted,1,pale)
   for i in range(3):ln(pt(i),pt(i+3),muted,.65,'3 3')
   for i,j in edges:ln(pt(i),pt(j),jade,1.9)
   for i in range(6):circ(*pt(i),2.6,jade,.6,jade)
   label(cx,top+177,'Six disks, six contacts',9,gray)
  else:
   circ(cx,cy,R,muted,.8,'none','3 3')
   for i,j in edges:ln(pt(i),pt(j),muted,.7)
   for i,j in combinations([0,2,4],2):ln(pt(i),pt(j),tan,1,'4 3')
   for i in [0,2,4]:
    p=pt(i);ln((cx,cy),p,warm,1.8);dx,dy=U[i][0],-U[i][1]
    for w in [-1,1]:ln(p,(p[0]-6*dx+w*2.7*dy,p[1]-6*dy-w*2.7*dx),warm,1.4)
   for i in range(6):circ(*pt(i),3, warm if i%2==0 else muted,1, light if i%2==0 else 'white')
   circ(cx,cy,1.8,ink,.5,ink);label(cx,top+177,'Three vectors sum to zero',9,gray)
 return c

def svg(vertical):
 W,H=((PW,PH*2) if vertical else (PW*2,PH));s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc"><title id="title">Contacts and an independent set in a regular hexagon</title><desc id="desc">Six tangent disks are centered on an equiangular hexagon. Three alternate vertices are independent and their unit vectors sum to zero.</desc>'];
 for a in build(vertical):
  op,*v=a
  if op=='line': x,y,xx,yy,col,w,ds=v;s.append(f'<line x1="{x:.3f}" y1="{y:.3f}" x2="{xx:.3f}" y2="{yy:.3f}" stroke="{col}" stroke-width="{w}"'+(f' stroke-dasharray="{ds}"' if ds else '')+'/>')
  if op=='circle':x,y,r,col,w,fc,ds=v;s.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r}" fill="{fc}" stroke="{col}" stroke-width="{w}"'+(f' stroke-dasharray="{ds}"' if ds else '')+'/>')
  if op=='text':x,y,t,z,col=v;s.append(f'<text x="{x:.3f}" y="{y:.3f}" text-anchor="middle" style="font:{z}px Georgia,serif;fill:{col}">{escape(t)}</text>')
 s.append('</svg>');(P/('signed-contacts-mobile.svg' if vertical else 'signed-contacts.svg')).write_text('\n'.join(s)+'\n')
svg(False);svg(True)
c=Canvas(str(P/'signed-contacts.pdf'),pagesize=(PW*2,PH),invariant=True, pageCompression=1);c.setTitle('Contacts and an independent set in a regular hexagon');c.setAuthor('Alexander Tolmachev')
for a in build():
 op,*v=a
 if op=='text': x,y,t,z,col=v;c.setFillColor(HexColor(col));c.setFont('Times-Roman',z);c.drawCentredString(x,PH-y,t);continue
 if op=='line': x,y,xx,yy,col,w,ds=v;c.setStrokeColor(HexColor(col));c.setLineWidth(w);c.setDash([float(j) for j in ds.split()] if ds else []);c.line(x,PH-y,xx,PH-yy);continue
 x,y,r,col,w,fc,ds=v;c.setStrokeColor(HexColor(col));c.setLineWidth(w);c.setDash([float(j) for j in ds.split()] if ds else []);
 if fc!='none':c.setFillColor(HexColor(fc) if fc!='white' else HexColor('#ffffff'))
 c.circle(x,PH-y,r,stroke=1,fill=int(fc!='none'))
c.showPage();c.save()
