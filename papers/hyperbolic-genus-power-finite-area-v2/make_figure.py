"""Schematic for the two localization arguments."""
import os
os.environ.pop('SOURCE_DATE_EPOCH',None)
from math import sin, cos, radians, acos, degrees
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
import fitz

os.chdir(Path(__file__).parent)
c=Canvas('figure-1.pdf',pagesize=(490,160),invariant=1)
c.setTitle('Portal detours and active arcs')
c.setAuthor('Alexander Tolmachev')
ink='#173451'; teal='#087A75'; pale='#D5F2ED'; rust='#B7471A'; gray='#7592A5'
def stroke(color=ink,width=1,dash=()):
    c.setLineWidth(width); c.setStrokeColor(HexColor(color)); c.setDash(list(dash))
def label(x,y,t,col=ink,font='Times-Italic',size=12):
    c.setFillColor(HexColor(col)); c.setFont(font,size); c.drawCentredString(x,y,t)
def dot(x,y,col=ink,r=2.7):
    c.setFillColor(HexColor(col)); c.circle(x,y,r,stroke=0,fill=1)
def strip(a,b,y,h):
    c.setFillColor(HexColor(pale)); c.rect(a,y,b-a,h,stroke=0,fill=1)
    stroke(teal,.9)
    for x in (a,b): c.line(x,y,x,y+h)
for x,t in [(119,'A    Portal detours'),(367,'B    Active arcs')]:
    label(x,145,t,ink,'Helvetica-Bold',11)
stroke('#C5D2D9',.7)
c.line(245,7,245,156)
strip(78,160,11,120)
label(119,17,'collar',teal,'Helvetica',10)
stroke(ink,1.5)
c.line(17,45.5,221,96.5)
for x,y,t,dx,dy in [(17,45.5,'p',-1,-14),(221,96.5,'q',1,8),(119,71,'z',0,8),
                    (78,60.75,'entry',-18,8),(160,81.25,'entry',18,-12)]:
    dot(x,y); label(x+dx,y+dy,t,ink,'Times-Italic' if len(t)==1 else 'Helvetica',12 if len(t)==1 else 9)
for x,y,y1,dx in [(78,104,60.75,-23),(160,39,81.25,23)]:
    stroke(rust,2,(4,2)); c.line(x,y,x,y1)
    dot(x,y,rust,3.3); label(x+dx,y-3,'portal',rust,'Helvetica',10)
dot(78,60.75); dot(160,81.25)
c.setFillColor(HexColor('#F4F7FA')); c.rect(326,8,78,125,fill=1,stroke=0)
strip(380,398,5,131)
stroke(ink,.9)
c.rect(326,8,78,125)
stroke(gray,.9,(3,2)); c.circle(365,70,52)
alpha=degrees(acos(39/52))
stroke(teal,3)
for t in (alpha,180+alpha): c.arc(313,18,417,122,t,180-2*alpha)
stroke(rust,4)
c.arc(313,18,417,122,67,13)
stroke(ink,.9)
c.line(365,70,365+52*cos(radians(75)),70+52*sin(radians(75)))
dot(365,70); label(355,61,'P'); label(360,58,'0',ink,'Times-Roman',8)
label(361,93,'R')
label(340,37,'D')
dot(373,112,rust)
stroke(rust,.7); c.line(373,112,310,112)
label(287,109,'net lift',rust,'Helvetica',10)
stroke(teal,.7); c.line(390,49,430,49)
label(454,46,'thin lift',teal,'Helvetica',10)
stroke(rust,.7); c.line(383,119,427,119)
label(455,116,'mixed arc',rust,'Helvetica',10)
c.showPage(); c.save()
with fitz.open('figure-1.pdf') as doc:
    doc[0].get_pixmap(matrix=fitz.Matrix(3,3)).save('figure-1.png')
