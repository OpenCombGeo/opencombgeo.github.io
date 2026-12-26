#!/usr/bin/env python3
"""Draw the exact secant/tangent and twisted-cubic parameter diagrams."""
from pathlib import Path
from xml.etree import ElementTree as E
from math import *
OUT=Path(__file__).resolve().parent
INK='#23454b';GRAY='#859599';JADE='#17736b';COPPER='#9a532e'
def make(mobile=False):
 X=340 if mobile else 760;Y=436 if mobile else 225
 root=E.Element('svg',xmlns='http://www.w3.org/2000/svg',viewBox=f'0 0 {X} {Y}',width=str(X),height=str(Y),role='img')
 E.SubElement(root,'title').text='Two ways to locate a chord'
 desc=E.SubElement(root,'desc');desc.text='The left diagram shows the cord of a parabola between endpoint tangents; the right diagram shades the separated-endpoint secant directions of a twisted cubic.'.replace('cord of','chord of')
 def line(g,xy,color=INK,width=2,dash=False):
  o=E.SubElement(g,'polyline',points=' '.join(f'{a:.2f},{b:.2f}' for a,b in xy),fill='none',stroke=color,**{'stroke-width':str(width),'stroke-linecap':'round','stroke-linejoin':'round'})
  if dash:o.set('stroke-dasharray','6 4')
 def label(g,x,y,t,small=False,anchor='middle',ital=True):
  el=E.SubElement(g,'text',x=str(x),y=str(y),fill=INK,**{'text-anchor':anchor,'font-family':'Georgia, serif','font-size':'15' if small else '17','font-style':'italic' if ital else 'normal'});el.text=t
 def panel(x,y,name):
  g=E.SubElement(root,'g',transform=f'translate({x} {y})')
  label(g,4,19,name,False,'start',False)
  return g
 g=panel(8,3,'A. Parabola');h=panel(8 if mobile else 390,218 if mobile else 3,'B. Twisted cubic')
 def trans(x,y):return (30+174*x,180-108*y)
 def l(g,co,color=INK,width=1.8,dash=False):line(g,[trans(*q) for q in co],color,width,dash)
 for gg,xword,yword in [(g,'x','y'),(h,'H','J')]:
  l(gg,[(-.06,0),(1.43,0)],GRAY,1);l(gg,[(0,-.04),(0,1.35)],GRAY,1)
  label(gg,*trans(1.47,-.025),xword,True);label(gg,*trans(-.05,1.35),yword,True)
 curve=lambda xlo,xhi,k=1:[(xlo+(xhi-xlo)*j/64,k*(xlo+(xhi-xlo)*j/64)**2) for j in range(65)]
 l(g,curve(0,1.10),INK,2.1)
 t=.33;s=.96
 for a,lo,hi in [(t,.13,.78),(s,.63,1.14)]:
  l(g,[(x,2*a*x-a*a) for x in [lo,hi]],JADE,2.1)
 l(g,[(t,t*t),(s,s*s)],COPPER,2.3,True)
 for a,v in [(t,'t'),(s,'s')]:
  px,py=trans(a,a*a);E.SubElement(g,'circle',cx=str(px),cy=str(py),r='3.2',fill=INK);label(g,*trans(a,-.16),v,True)
 pts=curve(0,1.09)+curve(1.09,0,73/81)
 E.SubElement(h,'polygon',points=' '.join('%.2f,%.2f'%trans(*q) for q in pts),fill='#b9dbd3')
 for k,col,sw,dash in [(1,JADE,2,False),(73/81,JADE,1.6,False),(.75,COPPER,1.7,True)]:l(h,curve(0,1.09,k),col,sw,dash)
 label(h,*trans(1.11,1.16),'t = 0',True,'start');label(h,*trans(1.11,.86),'s = t',True,'start')
 path=OUT/('strictly-convex-polychromatic-obstructions-chords'+('-mobile' if mobile else '')+'.svg')
 path.write_bytes(E.tostring(root,encoding='utf-8',xml_declaration=True))
make();make(True)
