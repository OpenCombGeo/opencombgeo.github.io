#!/usr/bin/env python3
"""Regenerate the rounded-coordinate diagram of the algebraic disk construction."""
from math import asin, atan, cos, pi, sin, sqrt
from html import escape
from pathlib import Path

color=dict(ink='#203443',quiet='#566d80',blue='#2c6e91',green='#368579',
           orange='#aa552b',line='#ccdce7',light='#f7fafc',contact='#a24b25')
out=['<svg xmlns="http://www.w3.org/2000/svg" width="950" height="363" viewBox="0 0 950 363" role="img" aria-labelledby="titre descr">',
     '<title id="titre">The algebraic fifteen-piece disk construction</title>',
     '<desc id="descr">Eleven assigned arcs enclose four pieces of the radial core. The diagram at right marks the five contact distances in the construction.</desc>',
     '<rect width="950" height="363" fill="white"/>',
     '<g font-family="DejaVu Sans, sans-serif">']
def col(c):return color.get(c,c)
def label(x,y,t,k='ink',size=17,bold=False,anchor='middle'):
    out.append(f'<text x="{x:.2f}" y="{y:.2f}" fill="{col(k)}" text-anchor="{anchor}" font-size="{size}"'+(' font-weight="700"' if bold else '')+'>'+escape(t)+'</text>')
def line(a,b,k='line',sw=1.2,dash=False):
    out.append(f'<line x1="{a[0]:.3f}" y1="{a[1]:.3f}" x2="{b[0]:.3f}" y2="{b[1]:.3f}" stroke="{col(k)}" stroke-width="{sw}" stroke-linecap="round"'+(' stroke-dasharray="4.3 4"' if dash else '')+'/>')
def dot(p,k,r=3):
    out.append(f'<circle cx="{p[0]:.3f}" cy="{p[1]:.3f}" r="{r}" fill="{col(k)}"/>')
def path(P,k='blue',sw=1.4,fill='none',close=False):
    q='M '+' L '.join(f'{x:.3f},{y:.3f}' for x,y in P)+(' Z' if close else '')
    out.append(f'<path d="{q}" stroke="{col(k)}" stroke-width="{sw}" fill="{col(fill)}" stroke-linecap="round" stroke-linejoin="round"/>')
def pos(t,r,ctr):return ctr[0]+r*cos(t),ctr[1]-r*sin(t)
def ints(a,b,n):return (a+(b-a)*j/n for j in range(n+1))
def ang(x,y):return abs((x-y+pi)%(2*pi)-pi)

t=.07825322679682318553
alp=atan(t)
d=4*t*(1-t*t)/(1+t*t)**2
A=8*alp
x=(2*pi-7*A)/4
C=(A+x)/2
B=A+x/2
a=[C,A,x,A,A,x,A,C,C,A,C]
types=['green','blue','orange','blue','blue','orange','blue','green','green','blue','green']
theta=[-pi]
for w in a:theta.append(theta[-1]+w)
psi=[theta[i]+(a[i]-a[i-1])/2 for i in range(11)]
mu=[theta[i]+a[i]/2 for i in range(11)]
zaxis=psi[4]
def R(b):return (cos(b)-sqrt(max(0,4*d*d-sin(b)**2)))/2
def radial(t):
    return R(min(max(ang(t,l),ang(t,r)) for l,r in zip(theta,theta[1:])))

label(238,29,'Eleven arcs and four core portions',size=21,bold=True)
label(716,29,'Five exact contacts',size=21,bold=True)
line((475,49),(475,341),'line',1.25)
r=123; ctr=(233,180)
out.append(f'<circle cx="{ctr[0]}" cy="{ctr[1]}" r="{r}" stroke="{col("line")}" stroke-width="1.5" fill="{col("light")}"/>')
rota=pi/2-zaxis
def boundary(t):return pos(t+rota,r,ctr)
def front(t):return pos(t+rota,2*r*radial(t),ctr)
seams=[mu[10]-2*pi,mu[2],mu[5],mu[8],mu[10]]
fills=['#d7e9f3','#deefe9','#edecf7','#f2ecdc']
for i,(l,h) in enumerate(zip(seams,seams[1:])):
    path([ctr]+[front(t) for t in ints(l,h,105)]+[ctr],'none',0,fills[i],True)
    p=pos(rota+(l+h)/2,37,ctr)
    label(p[0],p[1]+5,str(i+1),'quiet',14,True)
for l in seams[:-1]:line(ctr,front(l),'quiet',1.25,True)
path([front(t) for t in ints(-pi,pi,640)],'blue',1.85,close=True)
line(ctr,boundary(zaxis),'line',1,True)
for kind,l,h in zip(types,theta,theta[1:]):
    path([boundary(t) for t in ints(l,h,30)],kind,4.0)
for angle in theta[:-1]:dot(boundary(angle),'ink',2.4)
for angle in psi:dot(front(angle),'blue',3.3)
for angle in seams[:-1]:dot(front(angle),'orange',3.5)
dot(ctr,'quiet',2.6)
for x0,k0,t0 in [(63,'blue','5 arcs of width A'),(208,'green','4 of width C'),(333,'orange','2 of width x')]:
    line((x0,336),(x0+15,336),k0,4)
    label(x0+21,341,t0,'quiet',13,anchor='start')

cx=(732,181);r=475
rho=R(x/2);q=R(C)
P={
  'X₂':pos(-B,r*rho,cx),'X₅':pos(B,r*rho,cx),
  'Q₀':pos(-(2*B+C),r*q,cx),'Q₈':pos(2*B+C,r*q,cx),
  'Q₃':pos(-C,r*q,cx),'Q₅':pos(C,r*q,cx)
}
line((565,181),(897,181),'line',1.3,True)
for a1,b1 in [('X₂','X₅'),('X₂','Q₀'),('X₂','Q₅'),('X₅','Q₃'),('X₅','Q₈')]:
    line(P[a1],P[b1],'contact',2.4)
for s,p in P.items():
    dot(p,'orange' if s.startswith('X') else 'blue',4.6)
    dx,dy={ 'X₂': (0,22), 'X₅': (0,-11), 'Q₀':(-17,5),'Q₈':(-17,5),
           'Q₃':(18,8), 'Q₅':(18,-4)}[s]
    label(p[0]+dx,p[1]+dy,s,'ink',17,True)
line((613,336),(631,336),'contact',2.8)
label(640,341,'Contact pair of length d','quiet',15,anchor='start')
out.append('</g></svg>')
Path(__file__).with_name('disk15-algebraic-figure.svg').write_text('\n'.join(out)+'\n',encoding='utf-8')
