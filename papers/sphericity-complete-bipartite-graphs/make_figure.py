"""Oblique views of two verified placements of the same complete bipartite graph."""
import os
os.environ.pop('SOURCE_DATE_EPOCH',None)
from math import sin,cos,pi,dist
from itertools import combinations
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
import fitz
c=canvas.Canvas('figure-1.pdf',pagesize=(458,183),invariant=True)
c.setTitle('Two realizations of the complete bipartite graph K(3,2)')
navy,pale,red,blue,white=map(HexColor,['#18334A','#B1C4CB','#BE4E24','#007C72','#FFFFFF'])
c.setLineCap(1)
for idx,(cx,r,h,t) in enumerate([(114,.8,.6,0),(344,.69,.54,.11)]):
    A=[(r*cos(2*pi*j/3+.60),r*sin(2*pi*j/3+.60),0) for j in range(3)]
    B=[(t,0,h),(-t,0,-h)]
    assert min(dist(a,b) for group in (A,B) for a,b in combinations(group,2))>1
    assert all((abs(dist(a,b)-1)<1e-10 if idx==0 else dist(a,b)<1) for a in A for b in B)
    def xy(v):
        x,y,z=v
        return cx+107*(x-.3*y),79+107*(z+.43*y)
    c.setFillColor(navy);c.setFont('Helvetica',12)
    c.drawCentredString(cx,163,['Contact representation','Strict overlap representation'][idx])
    c.setLineWidth(.9);c.setDash(3,3);c.setStrokeColor(pale)
    for group in (A,B):
        for a,b in combinations(group,2):c.line(*xy(a),*xy(b))
    c.setDash();c.setStrokeColor(navy);c.setLineWidth(1.45)
    for a in A:
        for b in B:c.line(*xy(a),*xy(b))
    for group,col in [(A,blue),(B,red)]:
        c.setStrokeColor(white);c.setFillColor(col);c.setLineWidth(1.3)
        for v in group:c.circle(*xy(v),5.5,stroke=1,fill=1)
c.showPage();c.save()
with fitz.open('figure-1.pdf') as doc:
    doc[0].get_pixmap(matrix=fitz.Matrix(3,3)).save('figure-1.png')
