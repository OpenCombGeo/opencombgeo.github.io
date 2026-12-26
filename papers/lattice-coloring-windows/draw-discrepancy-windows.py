#!/usr/bin/env python3
"""Regenerate the two vector editions of the discrepancy-window diagram.
Standard library only. Run: python3 draw-discrepancy-windows.py
"""
from pathlib import Path
from html import escape
import argparse, base64, json

W,H=444,184
ink=(39,55,66); muted=(75,88,96); green=(12,95,82)
positive=(213,235,228); negative=(249,228,209); rule=(187,197,196)
shapes=[]

def fill(pts,col): shapes.append(('poly',pts,col))
def line(pts,col=ink,w=1.2,dash=False): shapes.append(('line',pts,col,w,dash))
def txt(x,y,s,size=10,col=ink,bold=False): shapes.append(('text',x,y,s,size,col,bold))
def axis(x,y,dx,dy):
    ex,ey=x+dx,y+dy
    line([(x,y),(ex,ey)],muted,.85)
    if dx:
        fill([(ex,ey),(ex-4,ey-2),(ex-4,ey+2)],muted)
    else:
        fill([(ex,ey),(ex-2,ey+4),(ex+2,ey+4)],muted)
def diag(x,y,k):
    line([(x-8,y+8),(x+k+8,y-k-8)],green,1.35,True)

txt(14,18,'Counting window',13,ink,True)
txt(231,18,'Clique window',13,ink,True)
line([(14,26),(202,26)],rule,.65)
line([(231,26),(429,26)],rule,.65)
k=55
x,y=55,129
# One coordinate square has equal positive and negative signed halves.
fill([(x,y),(x+k,y-k),(x,y-k)],positive)
fill([(x,y),(x+k,y),(x+k,y-k)],negative)
line([(x,y),(x+k,y),(x+k,y-k),(x,y-k),(x,y)])
axis(x-13,y,91,0); axis(x,y+12,0,-94)
diag(x,y,k)
txt(x+4,y-40,'u > 0',9,green,True); txt(x+22,y-9,'u < 0',9,ink)
txt(x+81,y+3,'x',9,muted); txt(x-3,y-85,'y',9,muted)
txt(14,174,'Both signs occur across the diagonal.',10,muted)
x,y=273,151
fill([(x,y),(x+k,y-k),(x+k,y-2*k),(x,y-k)],positive)
line([(x,y),(x+k,y-k),(x+k,y-2*k),(x,y-k),(x,y)])
axis(x-13,y,91,0); axis(x,y+7,0,-112); diag(x,y,k)
txt(x+15,y-58,'u > 0',9,green,True); txt(x+81,y+3,'x',9,muted)
txt(x-4,y-109,'y',9,muted)
txt(231,174,'One side follows u = y - x = 0.',10,muted)

def svg():
    def col(c): return '#%02x%02x%02x'%c
    def coords(ps): return ' '.join(f'{x},{y}' for x,y in ps)
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">',
        '<title id="title">Axis-aligned and sheared counting windows</title>',
        '<desc id="desc">The axis-aligned square crosses the diagonal y=x. The skew parallelogram of equal area has this diagonal as a side and lies entirely above it.</desc>']
    for z in shapes:
        if z[0]=='poly':
            out.append(f'<polygon points="{coords(z[1])}" fill="{col(z[2])}"/>')
        elif z[0]=='line':
            _,pts,c,w,dash=z
            da=' stroke-dasharray="4 3"' if dash else ''
            out.append(f'<polyline points="{coords(pts)}" fill="none" stroke="{col(c)}" stroke-width="{w}" stroke-linejoin="round"{da}/>')
        else:
            _,x,y,s,size,c,b=z
            out.append(f'<text x="{x}" y="{y}" fill="{col(c)}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" font-weight="{700 if b else 400}">{escape(s)}</text>')
    return ('\n'.join(out+['</svg>'])+'\n').encode('utf-8')

def pdf():
    def pc(c): return ' '.join(f'{a/255:.4f}' for a in c)
    def path(ps): return ' '.join(f'{x} {H-y} {"m" if i==0 else "l"}' for i,(x,y) in enumerate(ps))
    ops=[]
    for z in shapes:
        if z[0]=='poly': ops.append(f'{pc(z[2])} rg {path(z[1])} h f')
        elif z[0]=='line':
            _,pts,c,w,dash=z; ds='[4 3]' if dash else '[]'
            ops.append(f'{pc(c)} RG {w} w {ds} 0 d 1 j {path(pts)} S')
        else:
            _,x,y,s,size,c,b=z; s=s.replace('\\','\\\\').replace('(','\\(').replace(')','\\)')
            ops.append(f'{pc(c)} rg BT /{"F2" if b else "F1"} {size} Tf 1 0 0 1 {x} {H-y} Tm ({s}) Tj ET')
    data=('\n'.join(ops)+'\n').encode('ascii')
    objs=[b'<< /Type /Catalog /Pages 2 0 R >>',
        b'<< /Type /Pages /Kids [3 0 R] /Count 1 >>',
        f'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {W} {H}] /Resources << /Font << /F1 4 0 R /F2 5 0 R >> >> /Contents 6 0 R >>'.encode('ascii'),
        b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>',
        b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>',
        f'<< /Length {len(data)} >>\nstream\n'.encode('ascii')+data+b'endstream']
    buf=bytearray(b'%PDF-1.4\n%\xe2\xe3\xcf\xd3\n'); idx=[0]
    for i,o in enumerate(objs,1):
        idx.append(len(buf));buf.extend(f'{i} 0 obj\n'.encode('ascii')+o+b'\nendobj\n')
    pos=len(buf);buf.extend(f'xref\n0 {len(idx)}\n0000000000 65535 f \n'.encode('ascii'))
    for i in idx[1:]: buf.extend(f'{i:010d} 00000 n \n'.encode('ascii'))
    buf.extend(f'trailer\n<< /Size {len(idx)} /Root 1 0 R >>\nstartxref\n{pos}\n%%EOF\n'.encode('ascii'))
    return bytes(buf)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--json',action='store_true',help='emit vector data to standard output instead of files')
    a=parser.parse_args(); items={'discrepancy-windows.svg':svg(),'discrepancy-windows.pdf':pdf()}
    if a.json: print(json.dumps({k:base64.b64encode(v).decode('ascii') for k,v in items.items()}))
    else:
        for name,data in items.items(): Path(name).write_bytes(data)
