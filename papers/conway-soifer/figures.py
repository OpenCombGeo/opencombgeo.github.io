#!/usr/bin/env python3
"""Regenerate the three vector illustrations; reportlab is needed for PDF only."""
from pathlib import Path
from math import cos, sin, pi, sqrt
from html import escape
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor

HERE=Path(__file__).resolve().parent
GREEN="#146b5d"; DEEP="#193e36"; MIST="#d9efe8"; RULE="#80948d"
def make(name,w,h,objs,title,desc):
    c=Canvas(str(HERE/(name+".pdf")),pagesize=(w,h),invariant=True)
    c.setTitle(title); c.setAuthor("Alexander Tolmachev")
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{escape(title)}</title><desc>{escape(desc)}</desc>']
    def sty(stroke,fill,lw,dash):
        s=f'stroke="{stroke or "none"}" fill="{fill or "none"}" stroke-width="{lw}" stroke-linejoin="round" stroke-linecap="round"'
        if dash: s+=' stroke-dasharray="3 3"'
        return s
    def paint(stroke,fill,lw,dash):
        if stroke: c.setStrokeColor(HexColor(stroke))
        if fill: c.setFillColor(HexColor(fill))
        c.setLineWidth(lw); c.setLineJoin(1); c.setLineCap(1); c.setDash([3,3] if dash else [])
    for typ,args,style in objs:
        if typ in ("poly","path"):
            stroke,fill,lw,dash=style; paint(stroke,fill,lw,dash)
            path=c.beginPath(); path.moveTo(*args[0])
            for pt in args[1:]: path.lineTo(*pt)
            if typ=="poly": path.close()
            c.drawPath(path,stroke=int(bool(stroke)),fill=int(bool(fill)))
            key="polygon" if typ=="poly" else "polyline"
            points=" ".join(f"{x:.4f},{h-y:.4f}" for x,y in args)
            out.append(f'<{key} points="{points}" {sty(*style)}/>')
        elif typ=="disc":
            x,y,r=args; stroke,fill,lw,dash=style; paint(*style)
            c.circle(x,y,r,stroke=int(bool(stroke)),fill=int(bool(fill)))
            out.append(f'<circle cx="{x}" cy="{h-y}" r="{r}" {sty(*style)}/>')
        else:
            x,y,msg=args; size,col=style
            c.setFillColor(HexColor(col)); c.setFont("Helvetica",size); c.drawString(x,y,msg)
            out.append(f'<text x="{x}" y="{h-y}" font-family="sans-serif" font-size="{size}" fill="{col}">{escape(msg)}</text>')
    out.append("</svg>"); (HERE/(name+".svg")).write_text("\n".join(out)+"\n")
    c.showPage(); c.save()
def interp(p,q,a):
    return tuple((1-a)*v+a*w for v,w in zip(p,q))
def poly(P,col,fill=None,lw=1.1):
    return ("poly",P,(col,fill,lw,False))
def line(P,col,lw=1,dash=False):
    return ("path",P,(col,None,lw,dash))
def disc(x,y,r,col):
    return ("disc",(x,y,r),(None,col,0.5,False))
A=(18,13); B=(128,13); C=(73,13+55*sqrt(3))
o=[disc(*C,12,MIST),poly([A,B,C],DEEP,None,1.4)]
for p,q,a in [(A,B,.12),(B,A,.12),(A,C,.12),(A,C,.24),(B,C,.12),(B,C,.24)]:
    o.append(disc(*interp(p,q,a),2.3,GREEN))
o.extend([disc(*C,1.85,DEEP),("text",(88,112,"marked vertex"),(8,DEEP)),
          ("text",(49,1.5,"symmetric pair"),(7.5,DEEP))])
make("edge-probes",150,126,o,"Balanced probes","The two probes lie near the good endpoint on each edge incident to the marked vertex. The opposite edge has a symmetric pair.")
p=(73,68); R=48; v=[(cos(j*pi/3)*R,sin(j*pi/3)*R) for j in range(6)]
xy=lambda u:(p[0]+u[0],p[1]+u[1])
o=[]
for j in range(6):
    a,b=v[j],v[(j+1)%6]; u=(.2*(b[0]-a[0]),.2*(b[1]-a[1]))
    o.append(poly([xy(u),xy((a[0]+u[0],a[1]+u[1])),xy((b[0]+u[0],b[1]+u[1]))],GREEN,None,1.15))
o.append(poly([xy(a) for a in v],RULE,None,.55))
for x in v: o.append(line([p,xy(x)],RULE,.50,True))
o.append(disc(*p,.9,DEEP))
make("six-cell-slide",146,135,o,"The six-cell slide","Each outlined unit triangle translates parallel to its outer side. The dashed rays mark the original radial edges, and the central hexagon remains uncovered.")


# A two-panel schematic of the last, convexity-dependent repair.
# Coordinates are pictorial; the argument only uses containment and separation.
cx,cy=69,44
def hexagon(rx,ry):
    return [(cx+rx*cos(j*pi/3),cy+ry*sin(j*pi/3)) for j in range(6)]
old=hexagon(57,39); contracted=hexagon(34,24)
o=[poly(old,DEEP,None,1.30),("poly",contracted,(GREEN,None,1.05,True)),
   disc(cx,cy,1.4,DEEP),("text",(cx-7,cy-10,"p"),(8,DEEP)),
   ("disc",(94,45,9),(RULE,None,.8,False)),disc(94,45,1.25,DEEP),
   ("text",(95.5,47,"x"),(7.5,DEEP)),
   ("text",(15,86,"Before and after contraction"),(8.2,DEEP)),
   ("text",(16,4.2,"Solid: original. Dashed: contracted."),(7,DEEP))]
o.append(line([(143,9),(143,79)],"#c3d0ca",.55))
# The pictured spare is on one side of the separating line through x.
o.extend([poly([(164,18),(195,23),(200,49),(187,66),(160,61)],GREEN,MIST,.8),
   ("text",(164,43,"spare"),(8.3,DEEP))])
m=(221,47); rr=20
half=[m]+[(m[0]+rr*cos(-pi/2+j*pi/48),m[1]+rr*sin(-pi/2+j*pi/48)) for j in range(49)]+[m]
o.extend([poly(half,None,"#f6d4a9",0.2),("disc",(m[0],m[1],rr),(DEEP,None,.95,False)),
  line([(m[0],15),(m[0],78)],RULE,.8,True),disc(*m,1.65,DEEP),
  ("text",(m[0]+2,m[1]+2,"x"),(7.5,DEEP)),
  ("text",(159,86,"If x is outside the convex spare"),(8.2,DEEP)),
  ("text",(162,4.2,"At least half the disc stays uncovered."),(7,DEEP))])
make("spare-repair",298,99,o,"Repair with the same convex spare","A smaller six-sided hole and a disk about one of its points fit inside the old hole. In the second panel a separating line through a hypothetical exterior point puts at least half its disk outside the spare.")
