#!/usr/bin/env python3
"""Figure 1 in side-by-side and stacked layouts. Coordinates match paper.tex."""
from math import hypot, sin, cos, radians
from pathlib import Path
from xml.etree import ElementTree as E

HERE = Path(__file__).resolve().parent
STEM = 'incidence-antithickness-geometry'
INK, GREEN, RUST = '#233f42', '#236b61', '#995136'

def make(mobile):
    width, height = (320, 420) if mobile else (640, 236)
    root = E.Element('svg', {'xmlns':'http://www.w3.org/2000/svg', 'viewBox':f'0 0 {width} {height}', 'role':'img','aria-labelledby':'ttl desc'})
    def tag(kind, parent=root, **kw):
        return E.SubElement(parent, kind, {k.replace('_','-'):str(v) for k,v in kw.items()})
    tag('title', id='ttl').text = 'Crossing stars and the nearest-point witness'
    tag('desc', id='desc').text = ('Every segment from u to the green triangle crosses every segment from v to the brown triangle, even though the triangles are disjoint. A circular arc centred at o meets two overlapping rectangles together for the first time at their common corner p.')
    def plot(panel, seq, close=False, **kw):
        points = [project(panel, *z) for z in seq]
        d = 'M ' + ' L '.join(f'{x:.3f} {y:.3f}' for x,y in points) + (' Z' if close else '')
        return tag('path', d=d, **kw)
    def project(panel,x,y):
        if panel==0:
            x0,y0,scale = (27,166,63) if mobile else (36,177,67)
        else:
            x0,y0,scale = (34,371,66) if mobile else (374,177,71)
        return x0+x*scale,y0-y*scale
    def point(panel,z,colour=INK,size=3.0):
        x,y=project(panel,*z); tag('circle',cx=f'{x:.3f}',cy=f'{y:.3f}',r=size,fill=colour)
    def lab(panel,z,s,colour=INK,anchor='middle'):
        x,y=project(panel,*z);tag('text',x=f'{x:.3f}',y=f'{y:.3f}',text_anchor=anchor,fill=colour,font_family='Georgia,serif',font_style='italic',font_size=16).text=s
    def caption(x,y,s):
        tag('text',x=x,y=y,text_anchor='middle',fill=INK,font_family='Georgia,serif',font_size=17).text=s
    # In each star, leaves form a triangle; every green spoke crosses each rust spoke.
    u,v=(.12,0),(3.03,0)
    U=[(2.32,1.71),(2.59,2.12),(2.93,1.82)]
    V=[(.24,1.79),(.64,2.03),(.95,1.68)]
    plot(0,U,True,fill='#dceee8',stroke=GREEN,stroke_width=1.6)
    plot(0,V,True,fill='#f6e5dc',stroke=RUST,stroke_width=1.6,stroke_dasharray='4 3')
    for centre,leaves,colour in [(u,U,GREEN),(v,V,RUST)]:
        for leaf in leaves:
            plot(0,[centre,leaf],fill='none',stroke=colour,stroke_width=1.6)
            point(0,leaf,colour)
    for z,label in [(u,'u'),(v,'v')]:
        point(0,z,size=3.5);lab(0,(z[0],-.25),label)
    lab(0,(2.62,2.28),'conv U',GREEN);lab(0,(.58,2.24),'conv V',RUST)
    # The origin first reaches the overlap at (1.55,.95).
    plot(1,[(1.55,-.05),(2.82,-.05),(2.82,1.86),(1.55,1.86)],True,fill='#dceee8',stroke=GREEN,stroke_width=1.7)
    plot(1,[(.33,.95),(2.63,.95),(2.63,2.12),(.33,2.12)],True,fill='#f9ede7',fill_opacity='.73',stroke=RUST,stroke_width=1.7,stroke_dasharray='5 4')
    p=(1.55,.95);rho=hypot(*p)
    plot(1,[(rho*cos(radians(i)),rho*sin(radians(i))) for i in range(11,54)],fill='none',stroke='#758380',stroke_width=1.3)
    plot(1,[(0,0),p],fill='none',stroke='#758380',stroke_width=1.2,stroke_dasharray='4 4')
    point(1,(0,0));point(1,p);lab(1,(0,-.25),'o');lab(1,(1.70,1.06),'p')
    lab(1,(2.49,.37),'C₁',GREEN);lab(1,(.82,1.63),'C₂',RUST)
    caption(150 if mobile else 146,203 if mobile else 220,'The two leaf hulls')
    caption(154 if mobile else 482,412 if mobile else 220,'A pair fixes the nearest point')
    filename=STEM+('-mobile' if mobile else '')+'.svg'
    (HERE/filename).write_bytes(E.tostring(root, encoding='utf-8', xml_declaration=True)+b'\n')
for mobile in (False,True):make(mobile)
