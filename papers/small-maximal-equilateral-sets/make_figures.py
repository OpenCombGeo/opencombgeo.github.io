#!/usr/bin/env python3
"""The same parallelogram and Euclidean chord as Figure 1 of paper.tex."""
from pathlib import Path
from html import escape
D=Path(__file__).resolve().parent
stem='small-maximal-equilateral-sets-geometry'
green='#246554'; rust='#a45e32'; ink='#23343b'; gray='#73857f'
def make(mobile):
 W,H=(320,330) if mobile else (640,175)
 out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc"><title id="title">Why two edges cannot be parallel</title><desc id="desc">The diagonals of two equal parallel displacements are v minus u and v plus u. Their midpoint v lies inside a strictly convex ball.</desc><defs><marker id="arrow" markerWidth="7" markerHeight="7" refX="8" refY="4" viewBox="0 0 9 8" orient="auto" markerUnits="strokeWidth"><path d="M0,1 L8,4 L0,7" fill="none" stroke="#246554" stroke-width="1.25"/></marker></defs>']
 def line(x,y,xx,yy,col,width=1.5,extra=''):
  out.append(f'<path d="M{x} {y} L{xx} {yy}" fill="none" stroke="{col}" stroke-width="{width}" {extra}/>')
 def dot(x,y,c=ink):
  out.append(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{c}"/>')
 def label(x,y,t,col=ink,anchor='middle'):
  out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Georgia,serif" font-size="16" fill="{col}">{escape(t)}</text>')
 line(55,115,225,115,green,2.1,'marker-end="url(#arrow)"');line(55,48,225,48,green,2.1,'marker-end="url(#arrow)"')
 line(55,48,55,115,gray,1.3,'stroke-dasharray="2 4"');line(225,48,225,115,gray,1.3,'stroke-dasharray="2 4"')
 line(55,115,225,48,rust,1.5,'stroke-dasharray="6 4"');line(55,48,225,115,rust,1.5,'stroke-dasharray="6 4"')
 for x,y,n in ((55,115,'p'),(55,48,'q'),(225,115,'p+v'),(225,48,'q+v')):
  dot(x,y);label(x+(-10 if x==55 else 10),y+5,n,anchor='end' if x==55 else 'start')
 cx,cy,r=(135,238,66) if mobile else (424,86,66)
 out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{gray}" stroke-width="1.7"/>')
 x=cx+.8*r;dy=.6*r
 line(x,cy-dy,x,cy+dy,rust,2)
 line(cx,cy,x,cy,green,2,'marker-end="url(#arrow)"')
 for y,c in ((cy-dy,rust),(cy,green),(cy+dy,rust)):dot(x,y,c)
 label(x+11,cy-dy+1,'v+u',rust,'start');label(x+11,cy+dy+9,'v−u',rust,'start');label(x-8,cy-7,'v',green,'end')
 out.append('</svg>');(D/(stem+('-mobile' if mobile else '')+'.svg')).write_text('\n'.join(out)+'\n',encoding='utf-8')
make(False);make(True)
