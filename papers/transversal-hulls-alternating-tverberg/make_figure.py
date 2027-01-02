"""Reproduce the normalized sweep diagram with ReportLab and PyMuPDF."""
import os
os.environ.pop("SOURCE_DATE_EPOCH", None)
from pathlib import Path
from fractions import Fraction
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
import fitz

base = Path(__file__).resolve().with_name("figure-1")
pdf = base.with_suffix(".pdf")
c = Canvas(str(pdf), pagesize=(446,164), invariant=1, pageCompression=1)
c.setTitle("Negative mass in coordinates not yet marked")
c.setAuthor("Alexander Tolmachev")
ink, grey, teal, red = "#173249", "#c5d0d5", "#00776e", "#ac411c"
def label(x,y,name,color=ink,size=11,font="Helvetica"):
    c.setFont(font,size)
    c.setFillColor(HexColor(color))
    c.drawCentredString(x,y-size*.34,str(name))

def line(x,y,u,v,col,w=1):
    c.setLineWidth(w)
    c.setStrokeColor(HexColor(col))
    c.line(x,y,u,v)

rows = [(4,-2,-2),(4,0,-4),(2,2,-4),(0,4,-4),(-3,4,-1),(-1,4,-3),(-4,4,0),(-4,2,2)]
marked = set()
curve=[]
for j,row in enumerate(rows):
    assert sum(row)==0 and sum(max(0,t) for t in row)==4
    if j:
        assert all(u*v>=0 for u,v in zip(row,rows[j-1]))
    x=71+50*j
    line(x,14,x,149,grey,.45)
    for i,t in enumerate(row):
        y=146-21*i
        if t>0:
            marked.add(i)
        col = ink if i in marked else red
        c.setFillColor(HexColor("#edf3f7" if i in marked else "#fceee4"))
        c.roundRect(x-21,y-9,42,18,3,fill=1,stroke=0)
        label(x,y,Fraction(t,4),col)
    a = sum(-t for i,t in enumerate(row) if i not in marked)
    curve.append((x,14+a*16))
for i in range(3):
    label(22,146-21*i,"coord. "+str(i+1),ink,10)
for k in range(5):
    y=14+16*k
    line(46,y,442,y,grey,.6)
    label(32,y,Fraction(k,4),ink,9)
label(10,46,"a",teal,14,"Times-Italic")
for p,q in zip(curve,curve[1:]):
    line(*p,*q,teal,2)
for x,y in curve:
    c.setFillColor(HexColor(teal))
    c.circle(x,y,3.2,fill=1,stroke=0)
c.showPage()
c.save()
with fitz.open(str(pdf)) as doc:
    doc[0].get_pixmap(matrix=fitz.Matrix(4,4)).save(str(base.with_suffix(".png")))
