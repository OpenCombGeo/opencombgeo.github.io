"""Generate the three local diagrams with ReportLab and PyMuPDF."""
from math import sin,cos,pi
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
import fitz
base=Path(__file__).resolve().with_name('figure-1')
pdf=base.with_suffix('.pdf')
c=Canvas(str(pdf), pagesize=(534,203),invariant=1,pageCompression=1)
c.setTitle('Three local configurations in a pseudoline arrangement')
c.setAuthor('Alexander Tolmachev')
ink,teal,rust,pale='#183648','#007467','#b1411a','#91a3ae'
def line(a,b,col=ink,w=1.1,dash=()):
    c.setStrokeColor(HexColor(col)); c.setLineWidth(w); c.setDash(dash)
    c.line(*a,*b); c.setDash([])
def tri(a,b,d,col):
    path=c.beginPath();path.moveTo(*a);path.lineTo(*b);path.lineTo(*d);path.close()
    c.setFillColor(HexColor(col));c.drawPath(path,stroke=0,fill=1)
def label(x,y,t,col=ink,font='Times-Italic'):
    c.setFont(font,12);c.setFillColor(HexColor(col));c.drawCentredString(x,y-4,t)
def dot(a,name,dx,dy,col=ink):
    c.setFillColor(HexColor(col));c.circle(*a,2.4,stroke=0,fill=1)
    label(a[0]+dx,a[1]+dy,name,col)
for x in [178,356]:line((x,21),(x,192),'#d9e3e5',0.7)
for i,t in enumerate(['Three sectors','Costly tip','Five legs']):
    label(89+i*178,9,t,ink,'Times-Roman')
c.saveState();c.translate(89,109)
P,G,A,C,J,K=(-28,0),(28,0),(0,-24),(0,72),(-56,-72),(56,-72)
tri(P,G,C,'#e1ebf2');tri(P,G,A,'#c7eee9')
tri(P,A,J,'#fcece5');tri(G,A,K,'#fcece5')
line(J,C);line(C,K);line(J,G);line(K,P);line(P,G,ink,1.9)
line(P,A,teal,2.6);line(A,G,teal,2.6)
line(P,(-56,24),pale,1,(3,2));line(P,(-64,0),pale,1,(3,2))
for a,t,x,y in [(P,'P',12,10),(G,'G',-12,10),(A,'A',0,-12),(C,'C',0,10),(J,'J',-9,0),(K,'K',9,0)]:dot(a,t,x,y)
label(-63,30,'X');label(-72,0,'Y')
c.restoreState()
for i,names in enumerate(['AP23456F','APVWZRSF']):
    c.saveState();c.translate(267+178*i,98)
    H=(0,0);B=(0,82)
    pts=[(55*sin(j*pi/4),55*cos(j*pi/4)) for j in range(8)]
    A,P,F=(0,39),pts[1],pts[-1];pts[0]=A
    if not i:
        for a,b in [(F,B),(B,P),(F,H),(H,P)]:tri(a,A,b,'#def1ed')
        line(F,B,rust,2);line(B,P,rust,2);line(F,P,teal,2);line(A,B,teal,2)
    else:line(A,B,ink)
    for j,(a,t) in enumerate(zip(pts,names)):
        leg=t in 'AVWRS'
        line(H,a,teal if leg else ink if t in 'FPZ' else pale,2 if leg else 1,() if t.isalpha() else (2,2))
        if not j:dot(a,t,-10,8)
        elif t.isalpha():dot(a,t,0.22*a[0],0.22*a[1],teal if leg else ink)
        else:label(1.22*a[0],1.22*a[1],t,rust if j in (2,6) else ink,'Times-Roman')
    dot(B,'B',0,10);dot(H,'H',-9,-22)
    c.restoreState()
c.showPage();c.save()
with fitz.open(str(pdf)) as doc:
    doc[0].get_pixmap(matrix=fitz.Matrix(4,4)).save(str(base.with_suffix('.png')))
