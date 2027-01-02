"""Directed block overlaps for m=2. Run with Python 3, ReportLab and PyMuPDF."""
from math import cos, sin, pi
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
import fitz

base = Path(__file__).resolve().with_name("figure-1")
pdf = base.with_suffix(".pdf")
c = Canvas(str(pdf), pagesize=(432,174), invariant=1, pageCompression=1)
c.setTitle("Five coordinate blocks and their overlaps")
c.setAuthor("Alexander Tolmachev")
ink, grey, teal, red = "#142f41", "#c5d0d5", "#007b75", "#ba4c21"
def label(x,y,name,color=ink,size=11,font="Helvetica"):
    c.setFont(font,size)
    c.setFillColor(HexColor(color))
    c.drawCentredString(x,y-size*.34,str(name))

def line(x,y,u,v,col,w=1):
    c.setLineWidth(w)
    c.setStrokeColor(HexColor(col))
    c.line(x,y,u,v)

def pt(i,r=70):
    angle=pi/2-2*pi*i/5
    return (87+r*cos(angle),80+r*sin(angle))

def arrow(g,t,col):
    x,y=pt(g)
    a,b=pt((g+t)%5)
    d=((x-a)**2+(y-b)**2)**.5
    u,v=(a-x)/d,(b-y)/d
    x+=12*u
    y+=12*v
    a-=12*u
    b-=12*v
    line(x,y,a-5*u,b-5*v,col,1.3)
    p=c.beginPath()
    p.moveTo(a,b)
    p.lineTo(a-8*u-3*v,b-8*v+3*u)
    p.lineTo(a-8*u+3*v,b-8*v-3*u)
    p.close()
    c.setFillColor(HexColor(col))
    c.drawPath(p,stroke=0,fill=1)

for g in range(5):
    arrow(g,1,teal)
    arrow(g,2,red)
    label(*pt(g),g,size=13)
line(179,14,179,161,grey,.65)
label(314,160,"Target block",size=10)
label(201,131,"Source",size=10)
for h in range(5):
    label(238+38*h,139,h,size=12)
    line(219+38*h,27,219+38*h,124,grey,.7)
line(409,27,409,124,grey,.7)
for g in range(5):
    y=114-19*g
    label(201,y,g,size=12)
    for h in range(5):
        for t in (1,2):
            x=238+38*h+(t-1.5)*15
            col=ink if h==g else (teal if t==1 else red) if h==(g+t)%5 else None
            if col:
                c.setFillColor(HexColor(col))
                c.rect(x-6,y-6,12,12,stroke=0,fill=1)
                label(x,y,t,"#ffffff",8)
            else:
                c.setFillColor(HexColor(grey))
                c.circle(x,y,1.1,fill=1,stroke=0)
for x,col,name in [(235,ink,"local"),(308,teal,"step 1"),(386,red,"step 2")]:
    c.setFillColor(HexColor(col))
    c.rect(x-24,8,8,8,stroke=0,fill=1)
    label(x+4,12,name,size=10)
c.showPage()
c.save()
with fitz.open(str(pdf)) as doc:
    doc[0].get_pixmap(matrix=fitz.Matrix(4,4)).save(str(base.with_suffix(".png")))
