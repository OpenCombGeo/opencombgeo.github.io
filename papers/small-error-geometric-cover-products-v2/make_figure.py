"""Reproduce the pentagon diagram with Python 3, ReportLab and PyMuPDF."""
import os
os.environ.pop("SOURCE_DATE_EPOCH", None)  # Keep the invariant figure timestamp regardless of the manuscript build date.
from math import cos, sin, pi
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
import fitz

base = Path(__file__).resolve().with_name("figure-1")
pdf = base.with_suffix(".pdf")
c = Canvas(str(pdf), pagesize=(420,186), invariant=1, pageCompression=1)
c.setTitle("Pentagon triples in a disk")
c.setAuthor("Alexander Tolmachev")
ink, grey = "#162e40", "#8a9ca8"
c.setLineJoin(1)
def line(a,b,hue,width=1,dash=()):
    c.setLineWidth(width)
    c.setStrokeColor(HexColor(hue))
    c.setDash(dash)
    c.line(*a,*b)
    c.setDash([])
def dot(pt,hue,rad):
    c.setFillColor(HexColor(hue))
    c.circle(*pt,rad,fill=1,stroke=0)
def label(pt,name):
    c.setFont("Times-Italic",12)
    c.setFillColor(HexColor(ink))
    c.drawCentredString(pt[0], pt[1]-4,name)

R = 67
pts = [(R*cos(pi/2+(1-i)*2*pi/5), R*sin(pi/2+(1-i)*2*pi/5)) for i in range(5)]
line((210,16),(210,170),"#d8e0e5",0.7)
for dx,ids,color in ((105,(0,1,2),"#007b75"),(315,(0,2,3),"#b34621")):
    c.saveState()
    c.translate(dx,87)
    if dx==105:
        M=(0,pts[0][1])
        dot(M,"#e3f3f0",pts[2][0])
        c.setStrokeColor(HexColor(color))
        c.setLineWidth(1)
        c.circle(*M,pts[2][0])
    else:
        path=c.beginPath()
        path.moveTo(*pts[0])
        path.lineTo(*pts[2])
        path.lineTo(*pts[3])
        path.close()
        c.setFillColor(HexColor("#fae8dc"))
        c.drawPath(path,stroke=0,fill=1)
    c.setStrokeColor(HexColor(grey))
    c.setLineWidth(0.9)
    c.circle(0,0,R)
    for i in range(5):
        line(pts[i-1],pts[i],grey,0.65,(3,2))
    for j in range(3):
        line(pts[ids[j-1]],pts[ids[j]],color,1.55)
    if dx==105:
        dot(M,color,2)
        label((0,M[1]+11),"M")
    else:
        for i in ids:
            line((0,0),pts[i],color,0.7,(2.5,2))
    dot((0,0),ink,1.9)
    label((-10,-5) if dx==105 else (11,-4),"O")
    for j,(x,y) in enumerate(pts):
        dot((x,y),color if j in ids else grey,3.2 if j in ids else 2.3)
        label((0,92) if j==1 else (1.20*x,1.20*y),chr(65+j))
    c.restoreState()
c.showPage()
c.save()
with fitz.open(str(pdf)) as doc:
    doc[0].get_pixmap(matrix=fitz.Matrix(4,4)).save(str(base.with_suffix(".png")))
