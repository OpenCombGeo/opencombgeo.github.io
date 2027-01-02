"""Finite comparison region and open boundary arcs in the Poincare disk."""
import os
os.environ.pop('SOURCE_DATE_EPOCH',None)
from math import *
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
import fitz

c=canvas.Canvas('figure-1.pdf',pagesize=(490,194),invariant=True)
c.setTitle('Twelve comparisons in the disk')
ink,gray,red,teal,light=map(HexColor,['#18334A','#94A4AE','#B04B28','#00796E','#E0F3EF'])
alpha=atan2(2,3)
beta=acos(sqrt(12/13))
seeds=[(0,pi/6,red),(alpha,beta,teal),(-alpha,beta,teal)]
arcs=[(a+k*pi/2,b,col) for k in range(4) for a,b,col in seeds]
X,Y,R=102,96,88
def at(r,a):
    return X+R*r*cos(a),Y+R*r*sin(a)
def label(x,y,t,col=ink,font='Helvetica',size=11):
    c.setFillColor(col);c.setFont(font,size);c.drawCentredString(x,y,t)
p=c.beginPath()
for j in range(1441):
    t=j*pi/720
    u=max(cos(t-a)/cos(b) for a,b,col in arcs)
    r=1/(u+sqrt(u*u-1))
    (p.moveTo if j==0 else p.lineTo)(*at(r,t))
p.close()
c.setLineWidth(1.25);c.setStrokeColor(ink);c.setFillColor(light)
c.drawPath(p,fill=1)
c.setStrokeColor(gray);c.setLineWidth(.7);c.circle(X,Y,R)
for a,b,col in arcs:
    c.setStrokeColor(col);c.setFillColor(col);c.setLineWidth(2.2)
    s=R*(1.045 if col==teal else 1)
    c.arc(X-s,Y-s,X+s,Y+s,degrees(a-b),degrees(2*b))
    c.circle(*at(cos(b),a),2.3,fill=1,stroke=0)
c.setFillColor(ink);c.circle(X,Y,1.8,stroke=0,fill=1)
label(X,Y-14,'0',font='Times-Roman',size=12)
label(350,164,'Arcs meeting the first quadrant',font='Helvetica-Bold')
def x(t): return 229+t*242/(pi/2)
for d in [0,30,45,60,90]:
    u=x(radians(d));c.setStrokeColor(gray);c.setLineWidth(.5)
    c.line(u,50,u,145);label(u,34,str(d)+'°')
for t,b,y,col in [(0,pi/6,134,red),(alpha,beta,110,teal),(pi/2-alpha,beta,86,teal),(pi/2,pi/6,62,red)]:
    lo=x(max(0,t-b));hi=x(min(pi/2,t+b))
    c.setLineWidth(2.5);c.setStrokeColor(col);c.line(lo,y,hi,y)
    c.setFillColor(col);c.circle(x(t),y,2.7,stroke=0,fill=1)
    c.setFillColor(HexColor('#FFFFFF'));c.setLineWidth(1.5)
    if t-b>0:c.circle(lo,y,3,fill=1)
    if t+b<pi/2:c.circle(hi,y,3,fill=1)
label(350,10,'Direction from the origin',size=10)
c.showPage();c.save()
with fitz.open('figure-1.pdf') as doc:
    doc[0].get_pixmap(matrix=fitz.Matrix(3,3)).save('figure-1.png')
