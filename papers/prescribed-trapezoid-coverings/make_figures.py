#!/usr/bin/env python3
"""Diagram of the two opposite anchors and the shear strip, from paper.tex."""
from pathlib import Path
from xml.etree import ElementTree as X
d=Path(__file__).resolve().parent
stem='prescribed-trapezoid-coverings-geometry'
ink='#263d40';sea='#2b7469';light='#c2dfd8';orange='#994b2f';sand='#f2d5bf'
def elem(g,name,**attrs):return X.SubElement(g,name,{k.replace('_','-'):str(v) for k,v in attrs.items()})
def label(g,x,y,txt,size=16,c=ink,weight='normal',ital=False):
 t=elem(g,'text',x=x,y=y,fill=c,font_family='Georgia, serif',font_size=size,font_weight=weight,font_style='italic' if ital else 'normal');t.text=txt
def shape(g,name,pts,fill='none',stroke=ink,w=1.6,dash=None,opacity=None):
 kw=dict(points=' '.join(f'{x:.2f},{y:.2f}' for x,y in pts),fill=fill,stroke=stroke,stroke_width=w,stroke_linejoin='round',stroke_linecap='round')
 if dash:kw['stroke_dasharray']=dash
 if opacity:kw['fill_opacity']=opacity
 return elem(g,name,**kw)
def build(mobile):
 W,H=(340,448) if mobile else (700,232)
 svg=X.Element('svg',xmlns='http://www.w3.org/2000/svg',viewBox=f'0 0 {W} {H}',width=str(W),height=str(H),role='img')
 X.SubElement(svg,'title').text='Two residual quadrilaterals and a narrow strip'
 X.SubElement(svg,'desc').text='Two green homothets anchored at opposite vertices leave uncovered points inside the dashed orange copies. Three trapezoids cover all but a slanted strip near the top right corner.'
 a=elem(svg,'g');label(a,12,24,'(a) Opposite anchors',19,ink,'bold')
 vs=[(0,0),(2.70,.16),(2.30,1.66),(.25,1.96)]
 def uv(x,y):return (40+84*x,201-76*y)
 def a_copy(j,r):
  x,y=vs[j];return [uv(x+r*(u-x),y+r*(v-y)) for u,v in vs]
 for j,r,op in [(0,.76,1),(2,.68,.74)]:shape(a,'polygon',a_copy(j,r),light,sea,1.4,opacity=op)
 for j in [1,3]:shape(a,'polygon',a_copy(j,.56),'none',orange,1.8,'6 4')
 shape(a,'polyline',[uv(*vs[0]),uv(*vs[2])],'none',ink,1.0,'2 5');shape(a,'polygon',[uv(*p) for p in vs],'none',ink,2.4)
 for (x,y),j,(dx,dy) in zip(vs,'ABCD',[(-16,14),(6,12),(5,-4),(-16,0)]):
  X0,Y0=uv(x,y);label(a,X0+dx,Y0+dy,j,17,ink,ital=True)
 b=elem(svg,'g',transform='translate(0 220)' if mobile else 'translate(350 0)');label(b,12,24,'(b) Three trapezoids',19,ink,'bold')
 def xy(x,y):return (33+205*x,201-142*y)
 vs=[(0,0),(1,0),(.96,1),(0,1)]
 p=[xy(*v) for v in vs];defs=elem(svg,'defs');clip=elem(defs,'clipPath',id='targetclip');shape(clip,'polygon',p,'black','none',0)
 base=elem(b,'g',clip_path='url(#targetclip)')
 def tc(r,a,c):return [xy(a+r*x,c+r*y) for x,y in vs]
 shape(base,'polygon',tc(.86,0,0),light,sea,1.4);shape(base,'polygon',tc(.83,.17,0),light,sea,1.4,opacity=.76)
 shape(base,'polygon',tc(.88,0,.83),'#93c4b8',sea,1.3)
 shape(base,'polygon',[xy(x,y) for x,y in [(.88,.83),(.9668,.83),(.96,1),(.8732,1)]],sand,orange,1.6)
 shape(b,'polygon',p,'none',ink,2.4);shape(b,'polyline',[xy(0,.83),xy(.9668,.83)],'none',sea,1.2,'5 4')
 for x,y,j in [(.35,.91,'R'),(.33,.40,'p'),(.88,.40,'x')]:
  X0,Y0=xy(x,y);label(b,X0,Y0+4,j,17,sea,ital=True)
 X0,Y0=xy(0,.83);label(b,X0-14,Y0+5,'x',15,ink,ital=True)
 shape(b,'polyline',[xy(.92,.93),xy(1.13,1.09)],'none',orange,1.2);X0,Y0=xy(1.15,1.1);label(b,X0,Y0+2,'strip',16,orange)
 (d/(stem+('-mobile' if mobile else '')+'.svg')).write_bytes(X.tostring(svg,encoding='utf-8',xml_declaration=True))
for mobile in (False,True):build(mobile)
