#!/usr/bin/env python3
"""Regenerate the vector illustration for the closed-trace theorem."""
from math import asin, cos, pi, sin, sqrt
from pathlib import Path
from html import escape

d0,d1=.319,.32
for _ in range(60):
    d=(d0+d1)/2
    if d*(sqrt(3)+sqrt((1+d)/(1-d)))<1:
        d0=d
    else:
        d1=d
A=2*asin(d)
C,delta=(pi-A)/4,A-(pi-A)/4
angles=[-C,0,C,2*C,pi-2*C,pi-C,pi,pi+C,pi+2*C,2*pi-2*C]
palette=dict(text="#192b3a",quiet="#506577",line="#cedce8",fixed="#7f93a4",
             left="#265c95",right="#237a68",overlap="#ae5423",bg="#f5f9fd")
s=['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="355" viewBox="0 0 960 355" role="img" aria-labelledby="title description">',
   '<title id="title">Boundary overlaps in a fourteen-piece disk cover</title>',
   '<desc id="description">Four admissible overlap windows on the whole disk. A schematic enlargement shows two sets of boundary endpoints and the shared limiting rays of their fan.</desc>',
   '<rect width="960" height="355" fill="white"/>',
   '<g font-family="DejaVu Sans, sans-serif">']
def col(c):return palette.get(c,c)
def lbl(x,y,text,c='text',sz=17,anchor='middle',bold=False):
    s.append(f'<text x="{x:.2f}" y="{y:.2f}" fill="{col(c)}" font-size="{sz}" text-anchor="{anchor}"'+(' font-weight="700"' if bold else '')+'>'+escape(text)+'</text>')
def line(x,y,z,w,c='line',sw=1.5,dash=''):
    s.append(f'<line x1="{x:.3f}" y1="{y:.3f}" x2="{z:.3f}" y2="{w:.3f}" stroke="{col(c)}" stroke-width="{sw}" stroke-linecap="round"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
def dot(x,y,c='fixed',r=3.5):
    s.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r}" fill="{col(c)}"/>')
def path(content,c='line',sw=1.3,fill='none',op=1):
    s.append(f'<path d="{content}" fill="{col(fill)}" stroke="{col(c)}" stroke-width="{sw}" opacity="{op}" stroke-linecap="round" stroke-linejoin="round"/>')
def pt(t,cx,cy,r):
    return cx+r*cos(t),cy-r*sin(t)
def xy(c):return f'{c[0]:.4f},{c[1]:.4f}'
def circ(t,a,cx,cy,r):
    j,k=xy(pt(t,cx,cy,r)),xy(pt(a,cx,cy,r))
    return f'M {j} A {r},{r} 0 0 0 {k}'

lbl(229,28,'Four free joins',sz=21,bold=True)
lbl(711,28,'A shared fan at one overlap',sz=21,bold=True)
line(470,47,470,337,'line',1.3)
cx,cy,r=229,174,113
s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke="{col("text")}" stroke-width="2.1" fill="{col("bg")}"/>')
line(cx-r,cy,cx+r,cy,'line',1,'4 5')
line(cx,cy-r,cx,cy+r,'line',1,'4 5')
dot(cx,cy,r=2.6);lbl(cx+11,cy+21,'O','quiet',15)
sub={0:'₀',2:'₂',5:'₅',7:'₇'}
for i,a in enumerate(angles):
    if i in sub:
        path(circ(a-delta,a+delta,cx,cy,r),'overlap',5.8)
        line(*pt(a,cx,cy,r+6),*pt(a,cx,cy,r+22),'overlap',1.3)
        x,y=pt(a,cx,cy,r+43)
        lbl(x,y+5,'J'+sub[i],'overlap',18,bold=True)
    else:
        dot(*pt(a,cx,cy,r),'fixed')
line(52,336,70,336,'overlap',4.5)
lbl(80,341,'admissible overlap windows','quiet',15,'start')
dot(325,336);lbl(337,341,'fixed join','quiet',15,'start')

cxx,cyy,rr=712,516,420
def bt(f):return pt(pi/2+.34*(1-2*f),cxx,cyy,rr)
BX0,BX1=bt(0),bt(1)
apex=(712,232)
edge=f'A {rr},{rr} 0 0 1'
path(f'M {xy(apex)} L {xy(BX0)} {edge} {xy(BX1)} Z','line',1.5,'#e7f1f8')
for a,b,c in [(0,.42,'left'),(.68,1,'left'),(.32,.82,'right')]:
    path(f'M {xy(apex)} L {xy(bt(a))} {edge} {xy(bt(b))} Z','none',.0,c,.19)
for f in (0,.16,.32,.42,.55,.68,.82,1):
    line(*apex,*bt(f),'#657f91',.9)
path(f'M {xy(BX0)} {edge} {xy(BX1)}','text',2)
for f in (0,1):
    p=bt(f)
    line(*apex,*p,'left',3.4)
    line(*apex,*p,'right',2.0,'4 4')
    dot(*p,'left',4.3)
    dot(*p,'right',2.4)
lbl(BX0[0]-12,BX0[1]-13,'ℓᵢ','quiet',18)
lbl(BX1[0]+12,BX1[1]-13,'rᵢ','quiet',18)
lbl(712,81,'Jᵢ','overlap',17,bold=True)
dot(*apex,'text',3.5);lbl(712,256,'Qᵢ*','quiet',16)
X0,X1=BX0[0],BX1[0]
def bar(f):return X0+(X1-X0)*f
for y,lab,c,ranges in [(288,'Fᵢ₋₁','left',[(0,.42),(.68,1)]),(317,'Fᵢ','right',[(0,0),(.32,.82),(1,1)])]:
    line(X0,y,X1,y,'line',1.2)
    lbl(X0-17,y+5,lab,c,17,'end',True)
    for a,b in ranges:
        if a<b:line(bar(a),y,bar(b),y,c,6)
        for t in (a,b):dot(bar(t),y,c,3.8)
lbl(712,342,'Trace membership on the enlarged overlap','quiet',15)
s.append('</g></svg>')
Path(__file__).with_name('fourteen-disk-overlaps.svg').write_text('\n'.join(s)+'\n',encoding='utf-8')
