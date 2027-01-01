"""Generate the two exact four-dimensional slices. Run with Python 3 and ReportLab."""
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor

c = Canvas(str(Path(__file__).with_name("figure-1.pdf")), pagesize=(460,204),
           invariant=1, pageCompression=1)
c.setTitle("Two grid slices in dimension four")
ink, grey, teal, amber = "#172E44", "#9AAEB9", "#007669", "#AD4715"

def line(p,q,color=grey,width=.7):
    c.setLineWidth(width)
    c.setStrokeColor(HexColor(color))
    c.line(*p,*q)

def label(p,s,color=ink,size=10,bold=False):
    c.setFillColor(HexColor(color))
    c.setFont("Helvetica-Bold" if bold else "Helvetica", size)
    c.drawCentredString(*p,s)

def dot(p,color=ink,r=2.65):
    c.setFillColor(HexColor(color))
    c.circle(*p,r,stroke=0,fill=1)

def ring(p):
    c.setStrokeColor(HexColor(amber))
    c.setFillColor(HexColor("#ffffff"))
    c.setLineWidth(1.7)
    c.circle(*p,4.4,stroke=1,fill=1)

# In this window all selected indices equal the residue representatives.
label((112,189), "a    Retained sites in a native layer", bold=True)
label((350,189), "b    A bridge between four layers", bold=True)
line((230,8),(230,197),"#D5E0E2")
def left(u,v):
    return 125+23*u,46+18*v
holes={(-1,5):"B",(0,0):"A"}
c.setFillColor(HexColor("#FBEDE3"))
c.rect(91,19,45,145,stroke=0,fill=1)
for u in range(-3,3):
    label((left(u,0)[0],8),str(u),size=9)
    for v in range(-1,7):
        if (u,v) in holes:
            continue
        for a,b in ((u+1,v),(u,v+1)):
            if a<=2 and b<=6 and (a,b) not in holes:
                line(left(u,v),left(a,b))
for v in range(-1,7):
    label((43,left(0,v)[1]-3),str(v),size=9)
line(left(-3,2),left(2,2),teal,2.4)
for u in range(-3,3):
    for v in range(-1,7):
        p=left(u,v)
        if (u,v) in holes:
            ring(p)
            label((p[0]+10,p[1]-3),holes[u,v],amber,9,True)
        else:
            dot(p,teal if v==2 else ink)
label((194,8),"y1",bold=True)
label((43,170),"y2",bold=True)
def right(i,j):
    return 351+52*i,93+52*j
for i in [-1,0,1]:
    line(right(-1,i),right(1,i))
    line(right(i,-1),right(i,1))
    label((right(i,0)[0],23),str(i),size=9)
    label((278,right(0,i)[1]-3),str(i),size=9)
line(right(-1,0),right(1,0),teal,2.6)
line(right(0,-1),right(0,1),teal,2.6)
for i in [-1,0,1]:
    for j in [-1,0,1]:
        p=right(i,j)
        if i*j:
            dot(p,grey)
        elif i or j:
            dot(p,ink,4)
        else:
            ring(p)
            dot(p,amber,2.4)
label((365,102),"A",amber,10,True)
label((424,23),"x1",bold=True)
label((278,162),"x2",bold=True)
c.save()

# Poppler is only needed for the screen version.
import subprocess
stem = Path(__file__).with_name("figure-1")
subprocess.run(["pdftoppm", "-singlefile", "-png", "-scale-to", "1840",
                str(stem.with_suffix(".pdf")), str(stem)], check=True)
