#!/usr/bin/env python3
"""Regenerate the two-panel diagram (rounded coordinates are illustrative)."""
from math import asin, cos, pi, sin, sqrt
from html import escape
from pathlib import Path
C=dict(ink="#1b2d3e",quiet="#506678",rim="#263d52",arc="#ac5023",
       outer="#fae9d8",front="#2d7497",core="#dcecf4",background="#f8fbfd")
s=['<svg xmlns="http://www.w3.org/2000/svg" width="950" height="363" viewBox="0 0 950 363" role="img" aria-labelledby="titre descr">',
   '<title id="titre">Convex outer hulls and a radial core</title>',
   '<desc id="descr">Left: uneven boundary arcs and one convex outer hull. Right: ten equal boundary arcs around a radial core covered by five wedges.</desc>',
   '<rect width="950" height="363" fill="white"/>',
   '<g font-family="DejaVu Sans, sans-serif">']
def color(t):return C.get(t,t)
def label(x,y,t,k='ink',size=17,bold=False,anchor='middle'):
    s.append(f'<text x="{x:.2f}" y="{y:.2f}" fill="{color(k)}" text-anchor="{anchor}" font-size="{size}"'+(' font-weight="700"' if bold else '')+'>'+escape(t)+'</text>')
def line(a,b,k='rim',sw=1.2,dash=False):
    s.append(f'<line x1="{a[0]:.3f}" y1="{a[1]:.3f}" x2="{b[0]:.3f}" y2="{b[1]:.3f}" stroke="{color(k)}" stroke-width="{sw}" stroke-linecap="round"'+(' stroke-dasharray="4.3 4"' if dash else '')+'/>')
def dot(p,k='rim',r=3):
    s.append(f'<circle cx="{p[0]:.3f}" cy="{p[1]:.3f}" r="{r}" fill="{color(k)}"/>')
def path(P,k='rim',sw=1.4,fill='none',close=False):
    q='M '+' L '.join(f'{x:.3f},{y:.3f}' for x,y in P)+(' Z' if close else '')
    s.append(f'<path d="{q}" stroke="{color(k)}" stroke-width="{sw}" fill="{color(fill)}" stroke-linecap="round" stroke-linejoin="round"/>')
def disk(cx,cy,r):
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke="{color("rim")}" stroke-width="1.75" fill="{color("background")}"/>')
def pos(t,r,ctr):return ctr[0]+r*cos(t),ctr[1]-r*sin(t)
def ints(a,b,n):return (a+(b-a)*j/n for j in range(n+1))
def ang(x,y):return abs((x-y+pi)%(2*pi)-pi)
def core(cuts,d,t):
    b=min(max(ang(t,a),ang(t,c)) for a,c in zip(cuts,cuts[1:]))
    return .5*(cos(b)-sqrt(max(0,4*d*d-sin(b)**2)))
def polygon(P):
    S=sorted(set(P))
    def cross(a,b,c):
        return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    def lower(T):
        L=[]
        for p in T:
            while len(L)>1 and cross(L[-2],L[-1],p)<=0:L.pop()
            L.append(p)
        return L
    return lower(S)[:-1]+lower(S[::-1])[:-1]

label(238,29,'The exact radial remainder',size=21,bold=True)
label(716,29,'A fifteen-piece cover',size=21,bold=True)
line((475,49),(475,341),'#d0dce5',1.25)
r=123; cy=188; ctr=(227,cy)
D=.32; widths=[28,33,36,31,34,35,29,30,37,35,32]
a=[-26*pi/180]
for w in widths:a.append(a[-1]+w*pi/180)
def S(t):return pos(t,2*r*core(a,D,t),ctr)
def B(t):return pos(t,r,ctr)
psi=[(a[i-1]+a[i+1])/2 if i else (a[-2]-2*pi+a[1])/2 for i in range(len(widths))]
disk(*ctr,r)
path([S(t) for t in ints(a[0],a[-1],700)],'front',1.75,'core',True)
i=2
H=[B(t) for t in ints(a[i],a[i+1],65)]+[S(t) for t in ints(psi[i],psi[i+1],96)]
path(polygon(H),'arc',1.5,'outer',True)
path([B(t) for t in ints(a[i],a[i+1],55)],'arc',5.0)
mid=(a[i]+a[i+1])/2
path([S(t) for t in ints(psi[i],mid,38)],'front',3.3)
path([S(t) for t in ints(mid,psi[i+1],38)],'front',3.3)
for t in a[:-1]:dot(B(t),'rim',2.55)
for t in psi:dot(S(t),'front',2.9)
for t,v in [(psi[i],'Qᵢ'),(psi[i+1],'Qᵢ₊₁')]:
    dot(S(t),'ink',3.8)
    x,y=S(t);label(x+7,y-10,v,'ink',14,'')
dot(ctr,'quiet',2.5)
label(215,204,'O','quiet',15)
label(222,224,'K','front',26,True)
x,y=pos(mid,99,ctr)
label(x,y+5,'Hᵢ','arc',19,True)
x,y=B(mid)
line((x+4,y-4),(x+31,y-27),'arc',1.25)
label(x+40,y-24,'Iᵢ','arc',17,True,'start')
label(227,345,'The outer hulls leave exactly the open core.','quiet',15)

D=sin(pi/10);ctr=(710,cy)
t0=pi/2;aa=[t0+j*pi/5 for j in range(11)]
def b(t):return pos(t,r,ctr)
def f(t):return pos(t,2*r*core(aa,D,t),ctr)
disk(*ctr,r)
palette=['#d7e9f3','#deefe9','#edecf7','#e7eff4','#f2ecdc']
for j,k in enumerate(palette):
    l=t0-pi/10+j*2*pi/5;h=l+2*pi/5
    path([ctr]+[f(t) for t in ints(l,h,105)]+[ctr],'none',0,k,True)
    p=pos((l+h)/2,37,ctr)
    label(p[0],p[1]+5,str(j+1),'quiet',14,True)
for j in range(5):line(ctr,f(t0-pi/10+j*2*pi/5),'#768ea0',1.25,True)
path([f(t) for t in ints(t0,t0+2*pi,700)],'front',1.9,close=True)
for t in aa[:-1]:
    dot(b(t),'rim',2.55)
    dot(f(t),'front',3.1)
dot(ctr,'quiet',2.4)
label(710,345,'Ten outer hulls and five covered core sectors.','quiet',15)
s.append('</g></svg>')
Path(__file__).with_name('disk-radial-core-figure.svg').write_text('\n'.join(s)+'\n',encoding='utf-8')
