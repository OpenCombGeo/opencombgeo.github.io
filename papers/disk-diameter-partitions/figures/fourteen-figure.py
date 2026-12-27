#!/usr/bin/env python3
"""Regenerate the two-panel SVG from the formulas in the paper.
The picture is illustrative; the proof and replay do not use rounded coordinates.
"""
from pathlib import Path
from math import asin, sin, cos, pi, sqrt
from cmath import phase
out=Path(__file__).with_name("fourteen-disk-figure.svg")
lo,hi=.319,.32
for _ in range(60):
    d=(lo+hi)/2
    if d*(sqrt(3)+sqrt((1+d)/(1-d)))<1: lo=d
    else: hi=d
A=2*asin(d)
C=(pi-A)/4
p=sqrt(1-d*d)
def u(t): return complex(cos(t),sin(t))
def R(t): return (cos(t)-sqrt(4*d*d-sin(t)**2))/2
ink='#183950';muted='#547087';teal='#00766f';rust='#aa3a17';gold='#bd5b10'
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="527" viewBox="0 0 1040 527" role="img" aria-labelledby="title description">',
     '<title id="title">A barrier between adjacent triples and an optimal fourteen-piece cover</title>',
     '<desc id="description">Left: a point Z between two adjacent triples cannot be covered. Right: ten boundary pieces and four inner pieces with alternating triple and pair blocks. A dashed red equilateral triangle records equality.</desc>',
     '<rect width="1040" height="527" fill="#ffffff"/>',
     '<g fill="none" stroke-linejoin="round" stroke-linecap="round" font-family="DejaVu Sans, sans-serif">']
def attr(stroke,width,fill='none',dash=''):
    return f'fill="{fill}" stroke="{stroke}" stroke-width="{width}"'+(f' stroke-dasharray="{dash}"' if dash else '')
def txt(x,y,t,col=ink,size=22,w=500,anchor='middle',math=False):
    style=' font-family="DejaVu Serif, serif" font-style="italic" stroke="#fff" stroke-width="3.1" paint-order="stroke fill"' if math else ''
    svg.append(f'<text x="{x:.2f}" y="{y:.2f}" fill="{col}" font-size="{size}" text-anchor="{anchor}" font-weight="{w}"{style}>{t}</text>')
def pos(z): return ox+scale*z.real,oy-scale*z.imag
def pt(z):
    x,y=pos(z);return f'{x:.2f},{y:.2f}'
def poly(v,color=ink,width=2,fill='none',dash='',close=False):
    path='M '+' L '.join(pt(z) for z in v)+(' Z' if close else '')
    svg.append(f'<path d="{path}" {attr(color,width,fill,dash)}/>')
def circle(z,r,color=ink,width=2,fill='none',dash=''):
    x,y=pos(z);svg.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" {attr(color,width,fill,dash)}/>')
def label(z,s,dx=0,dy=0,col=ink,size=23):
    x,y=pos(z);txt(x+dx,y+dy,s,col,size,500,math=True)
def mark(z,col=ink,r=5.1): circle(z,r,'white',1.8,col)
def sector(a,b,verts,fill):
    path=f'M {pt(.5*u(a))} A {scale/2} {scale/2} 0 0 0 {pt(.5*u(b))} L '+' L '.join(pt(z) for z in verts)+' Z'
    svg.append(f'<path d="{path}" {attr(muted,1.55,fill)}/>')
oy=276;scale=393
ox=256
txt(ox,32,'Adjacent triples',ink,24,600)
# Illustrative angular placement for the two excluded triples. A slight
# concentration of deficit at their common link keeps both individual triples
# short enough; it is the missing point, not just a long tip pair, that matters.
E=10*A-2*pi
widths=[A,A,A-E,A,A,A,A,A,A,A]
ang=[0]
for w in widths:ang.append(ang[-1]+w)
ang=[z-ang[5]/2 for z in ang]
angles=[ang[i]+(widths[i]-widths[i-1])/2 for i in range(10)]
pts=[R((widths[i-1]+widths[i])/2)*u(angles[i]) for i in range(10)]
for i in range(10):
    sector(ang[i],ang[i+1],[pts[(i+1)%10],pts[i]],['#f0f5f8','#fcfdfd'][i%2])
circle(0,scale/2,ink,2.4)
for i in range(10):poly([pts[i],pts[(i+1)%10]],muted,1.7)
for b in (0,3):
    poly(pts[b:b+3],teal,5)
    poly([pts[b+2],pts[b]],teal,1.8,dash='6 5')
for i,z in enumerate(pts):
    mark(z,teal if i<6 else muted,5.6)
    if i<6:label(z+.065*u(angles[i]),'Q'+'₀₁₂₃₄₅'[i],0,6,teal,21)
Z=R((A-E)/2)
poly([pts[0],Z,pts[5]],rust,2.65,dash='7 5')
poly([0,Z],rust,2.4)
mark(0);label(0,'O',-17,7)
mark(Z,rust,6.1);label(Z,'Z',30,8,rust,23)
txt(ox,514,'The two triples miss an inner point.',muted,18)
svg.append('<path d="M 517 53 L 517 476" stroke="#d4dfe2" stroke-width="1.5"/>')
ox=782
txt(ox,32,'Alternating triples and pairs',ink,24,600)
widths=[C,C,C,A,C]*2;ang=[-C]
for w in widths:ang.append(ang[-1]+w)
B=[.5*u(t) for t in ang]
Q=[R((widths[i-1]+widths[i])/2)*u(ang[i]+(widths[i]-widths[i-1])/2) for i in range(10)]
P=complex(d/2,p/2-d)
edge={2:P,4:-P.conjugate(),7:-P,9:P.conjugate()}
for i in range(10):
    v=[Q[(i+1)%10]]+([edge[i]] if i in edge else [])+[Q[i]]
    sector(ang[i],ang[i+1],v,'#fff0d6' if i in (3,8) else ['#edf3f7','#fbfcfd'][i%2])
for i,j,fill in [(0,2,'#bde6dd'),(3,4,'#d7e5fb'),(5,7,'#bde6dd'),(8,9,'#d7e5fb')]:
    poly([0,edge[(i-1)%10],*Q[i:j+1],edge[j]],ink,2.15,fill,close=True)
circle(0,scale/2,ink,2.4)
poly([Q[0],Q[2],B[1]],rust,2.55,dash='7 5',close=True)
for i,z in enumerate(Q):mark(z,teal if i%5<3 else ink,5.7)
for z in edge.values():mark(z,rust,5.2)
mark(B[1],rust,5.4)
for i,k,l in ((0,18,19),(2,19,-6),(3,0,-13),(4,0,-13)):
    label(Q[i],'Q'+'₀₁₂₃₄'[i],k,l,ink,20)
label(B[1],'B₁',23,6,rust,21)
label(P,'P',-21,8,rust,20)
label(-P.conjugate(),'P″',24,8,rust,20)
label(P.conjugate(),'P′',-22,0,rust,20)
mark(0);label(0,'O',-17,7)
label(.5j,'A',0,-12,gold,21)
label(.5*u(1.5*C),'C',11,-11,muted,21)
txt(ox,514,'The dashed triangle has side d.',muted,18)
svg+=['</g>','</svg>']
out.write_text('\n'.join(svg)+'\n')
