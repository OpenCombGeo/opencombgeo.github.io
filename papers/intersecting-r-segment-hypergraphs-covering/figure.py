#!/usr/bin/env python3
"""Generate the orientation diagram as deterministic vector SVG and PDF.
No third-party packages are used. The geometry is illustrative affine
coordinates p=7,k=2, not a purported lattice realization of the four lines.
Run from the paper source directory: python3 figure.py
"""
from pathlib import Path
from html import escape

W,H=520,340
O=(284,258)
sx,sy=36,20
def P(x,y):
    return O[0]+sx*x,O[1]-sy*y

items=[]
def line(a,b,color="#26364a",width=2.1):
    items.append(("line",a,b,color,width))
def dot(a,color="#182233",rad=3.0):
    items.append(("dot",a,color,rad))
def label(a,s,color="#182233",size=14):
    items.append(("text",a,s,color,size))
def arrow(a,b,color="#26364a"):
    # arrowhead: small left or upward arrows in the figure
    line(a,b,color,1.5)
    x,y=b
    if a[0]>x:
        line((x+8,y-4),b,color,1.5);line((x+8,y+4),b,color,1.5)
    else:
        line((x-4,y+8),b,color,1.5);line((x+4,y+8),b,color,1.5)

blue="#293d56"; teal="#187f82"; orange="#bd6332"; gray="#556477"
# Axes A, B and their outward orientations
line(P(-6.3,0),P(3.0,0),blue,2.1)
line(P(0,-1.05),P(0,10.65),blue,2.1)
arrow(P(-5.3,-1.45),P(-6.3,-1.45),gray)
arrow(P(-.65,8.85),P(-.65,10.1),gray)
label((70,246),"A",blue,16);label((267,33),"B",blue,16)
label((112,310),"outward on A",gray,12);label((168,57),"outward on B",gray,12)
# p=7, k=2: C intercepts (-5,0),(0,2); D intercepts (2,0),(0,9).
# Their intersection Q=(10/7,18/7).
line(P(-5.55,-.22),P(2.05,2.82),teal,2.8)
line(P(-.10,9.45),P(2.13,-.585),orange,2.8)
label((164,222),"C",teal,17);label((330,129),"D",orange,17)
for a in (P(-5,0),P(2,0),P(0,2),P(0,9),O):
    dot(a)
dot(P(10/7,18/7),"#713b60",3.3)
label((87,278),"-p+k");label((350,281),"k")
label((266,210),"k");label((296,73),"p+k")
label((268,278),"O");label((343,194),"Q", "#713b60",14)
label((58,329),"Signed primitive indices on the two axes (affine coordinates)",gray,12)

def svg():
    z=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Two double projection classes with opposite near and far cross-intersections">',
       '<rect width="100%" height="100%" fill="white"/>',
       '<g font-family="Helvetica,Arial,sans-serif" stroke-linecap="round" stroke-linejoin="round">']
    for it in items:
        if it[0]=="line":
            _,(x,y),(X,Y),c,w=it
            z.append(f'<path d="M{x:.3f} {y:.3f} L{X:.3f} {Y:.3f}" fill="none" stroke="{c}" stroke-width="{w}"/>')
        elif it[0]=="dot":
            _,(x,y),c,r=it
            z.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r}" fill="{c}"/>')
        else:
            _,(x,y),s,c,size=it
            z.append(f'<text x="{x:.3f}" y="{y:.3f}" fill="{c}" font-size="{size}">{escape(s)}</text>')
    z.append("</g></svg>")
    return "\n".join(z)+"\n"

def rgb(c):
    return " ".join(f"{int(c[i:i+2],16)/255:.5f}" for i in (1,3,5))
def pdf():
    st=["1 1 1 rg",f"0 0 {W} {H} re f","1 J 1 j"]
    for it in items:
        if it[0]=="line":
            _,(x,y),(X,Y),c,w=it
            st.append(f"{rgb(c)} RG {w:.3f} w {x:.3f} {H-y:.3f} m {X:.3f} {H-Y:.3f} l S")
        elif it[0]=="dot":
            _,(x,y),c,r=it;y=H-y;b=.552284749831*r
            st.append(f"{rgb(c)} rg {x+r:.3f} {y:.3f} m {x+r:.3f} {y+b:.3f} {x+b:.3f} {y+r:.3f} {x:.3f} {y+r:.3f} c {x-b:.3f} {y+r:.3f} {x-r:.3f} {y+b:.3f} {x-r:.3f} {y:.3f} c {x-r:.3f} {y-b:.3f} {x-b:.3f} {y-r:.3f} {x:.3f} {y-r:.3f} c {x+b:.3f} {y-r:.3f} {x+r:.3f} {y-b:.3f} {x+r:.3f} {y:.3f} c f")
        else:
            _,(x,y),s,c,size=it
            s=s.replace("\\","\\\\").replace("(","\\(").replace(")","\\)")
            st.append(f"{rgb(c)} rg BT /F1 {size} Tf 1 0 0 1 {x:.3f} {H-y:.3f} Tm ({s}) Tj ET")
    stream=("\n".join(st)+"\n").encode("ascii")
    objs=[
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {W} {H}] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>".encode(),
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        f"<< /Length {len(stream)} >>\nstream\n".encode()+stream+b"endstream",
    ]
    z=bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n");offsets=[0]
    for i,ob in enumerate(objs,1):
        offsets.append(len(z));z+=f"{i} 0 obj\n".encode()+ob+b"\nendobj\n"
    start=len(z);z+=f"xref\n0 {len(offsets)}\n0000000000 65535 f \n".encode()
    for off in offsets[1:]:
        z+=f"{off:010d} 00000 n \n".encode()
    z+=f"trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{start}\n%%EOF\n".encode()
    return bytes(z)

if __name__=="__main__":
    d=Path("figures");d.mkdir(exist_ok=True)
    (d/"double-class.svg").write_text(svg(),encoding="utf-8")
    (d/"double-class.pdf").write_bytes(pdf())
    # The article card uses the same scientific diagram, not a decorative image.
    Path("preview.svg").write_text(svg(),encoding="utf-8")
