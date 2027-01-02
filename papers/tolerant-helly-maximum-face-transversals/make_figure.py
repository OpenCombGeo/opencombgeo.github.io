"""Incidences before the coordinate lift: the 28 triples of sum six."""
import os
os.environ.pop('SOURCE_DATE_EPOCH',None)
from math import sqrt
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
import fitz
c=canvas.Canvas('figure-1.pdf',pagesize=(450,185),invariant=True)
c.setTitle('Three coordinate levels and one deletion')
navy,light,red,blue,green,white=map(HexColor,['#18334A','#C8D6DF','#B04522','#345BB0','#007C72','#FFFFFF'])
m=6
sites=[(i,j,m-i-j) for i in range(m+1) for j in range(m-i+1)]
z=(2,1,3)
def xy(base,t):
    i,j,k=t
    return base+26*(j-i)/2,14+26*sqrt(3)*k/2
def label(x,y,t,col=navy,size=11):
    c.setFont('Helvetica',size);c.setFillColor(col);c.drawCentredString(x,y,t)
c.setLineCap(1)
for x0 in [111,339]:
    label(x0,167,'Three levels through (2, 1, 3)' if x0==111 else 'All sites except (2, 1, 3)')
    for a in range(3):
        for j in range(m):
            ends=[xy(x0,t) for t in sites if t[a]==j]
            c.setStrokeColor(light);c.setLineWidth(.55);c.line(*min(ends),*max(ends))
    if x0==111:
        for a,col in enumerate((green,blue,red)):
            ends=[xy(x0,t) for t in sites if t[a]==z[a]]
            c.setStrokeColor(col);c.setLineWidth(2.35);c.line(*min(ends),*max(ends))
        xx,yy=xy(x0,z)
        label(min(s[0] for s in ends)-17,yy-3,'k = 3',red,9)
        label(x0-41,yy+26*sqrt(3)/2+3,'i = 2',green,9)
        label(x0+28,yy+26*sqrt(3)+3,'j = 1',blue,9)
    for t in sites:
        x,y=xy(x0,t)
        if t==z:
            c.setStrokeColor(red if x0>225 else navy);c.setLineWidth(1.7)
            c.setFillColor(white);c.circle(x,y,5.7,fill=1)
            if x0>225:
                c.line(x-2.2,y-2.2,x+2.2,y+2.2);c.line(x-2.2,y+2.2,x+2.2,y-2.2)
            else:
                c.setFillColor(navy);c.circle(x,y,2.7,fill=1,stroke=0)
        else:
            c.setFillColor(navy);c.circle(x,y,2.55,fill=1,stroke=0)
c.showPage();c.save()
with fitz.open('figure-1.pdf') as doc:
    doc[0].get_pixmap(matrix=fitz.Matrix(3,3)).save('figure-1.png')
