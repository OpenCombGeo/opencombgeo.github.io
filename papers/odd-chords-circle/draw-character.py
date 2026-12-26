#!/usr/bin/env python3
"""Exact intersections of the doubling graph with the middle-third square; vector output."""
from pathlib import Path
from fractions import Fraction as Q
import runpy
from reportlab.lib.colors import HexColor
D=Path(__file__).resolve().parent
S=runpy.run_path(str(D/'draw-figure.py'))
Drawing,dark,green,gray,oil,orange,paper=(S[k] for k in ('Drawing','dark','green','gray','oil','orange','paper'))
# Compare the two closed intervals (range for u from the horizontal and
# vertical constraints) separately on each lift v=2u−j.
lo,hi=Q(1,3),Q(2,3)
points=[]
for j in (0,1):
 a=max(lo,(j+lo)/2);b=min(hi,(j+hi)/2)
 assert a==b
 points.append((a,2*a-j))
assert points==[(lo,hi),(hi,lo)]
s=Drawing(245,192,"character-boundary.svg",True,figure_name="character-boundary",description=("Approximating without attaining the middle thirds","The two pieces of the graph of doubling modulo one meet the closed middle-third square only at the two opposite marked corners."))
left,bottom,unit=62,160,143
def xy(x,y):return left+float(x)*unit,bottom-float(y)*unit
def square(x,y,xp,yp,fill):
 lx,ly=xy(x,yp);u=(float(xp)-float(x))*unit;v=(float(yp)-float(y))*unit
 s.el.append(f'<rect x="{lx:.5f}" y="{ly:.5f}" width="{u:.5f}" height="{v:.5f}" fill="{fill}"/>')
 p=s.can;p.setFillColor(HexColor(fill));p.rect(lx,s.h-ly-v,u,v,stroke=0,fill=1)
square(lo,lo,hi,hi,"#dbeae1")
for a,b in [((0,0),(1,0)),((0,0),(0,1)),((0,1),(1,1)),((1,1),(1,0))]:s.line(xy(*a),xy(*b),gray,1)
for a,b in [((lo,lo),(lo,hi)),((lo,hi),(hi,hi)),((hi,hi),(hi,lo)),((hi,lo),(lo,lo))]:s.line(xy(*a),xy(*b),green,1.3,True)
for j in (0,1):s.line(xy(Q(j,2),0),xy(Q(j+1,2),1),orange,2)
for a,b in points:s.circ(xy(a,b),3.3,orange,1.5,paper)
for u,t in [(0,'0'),(lo,'1/3'),(hi,'2/3'),(1,'1')]:
 x,y=xy(u,0);s.line((x,y),(x,y+3),oil,.8);s.txt(x,y+15,t,10,oil,'middle')
 x,y=xy(0,u);s.line((x,y),(x-3,y),oil,.8);s.txt(x-7,y+3,t,10,oil,'end')
s.txt(*xy(Q(1,2),Q(-1,5)),'u',12,dark,'middle',True)
s.txt(12,10,'2u (mod 1)',10,dark,'start',True)
s.save()
