"""Draw the sector exchange from the same geometry in print and reader formats."""
from pathlib import Path
import math, sys, html
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
D=Path(sys.argv[1]);D.mkdir(exist_ok=True,parents=True)
ink='#263436'; cap='#b1c8cc'; soft='#536265'; c,b=3/5,4/5
O=(0,0); C=(1,0); B=(c,b); P=(c,0); Q=(c*c,c*b)
K1=(1.04,.28);K2=(.93,.67)
def bez(a,p,q,z,t):
    return tuple((1-t)**3*a[i]+3*(1-t)**2*t*p[i]+3*(1-t)*t*t*q[i]+t**3*z[i] for i in [0,1])
arc=[bez(C,K1,K2,B,t/80) for t in range(81)]
def commands(x,y):
    # Cartesian-to-drawing coordinates; y increases upward.
    sc=121
    return lambda v:(x+sc*v[0],y+sc*v[1])
def panel(idx,x,y):
    pix=commands(x,y); T=P if idx==0 else Q
    area=([P]+arc+[P]) if idx==0 else ([Q]+arc+[Q])
    # Vertices of the right angle are drawn inside the unshaded triangle.
    sq=([(c-.066,0),(c-.066,.066),(c,.066)] if idx==0 else
        [(Q[0]-.066*c,Q[1]-.066*b),(Q[0]+.066*(b-c),Q[1]-.066*(b+c)),(Q[0]+.066*b,Q[1]-.066*c)])
    items=[('poly',list(map(pix,area)),cap),('line',list(map(pix,[O,C])),ink,1.1),
           ('line',list(map(pix,[O,B])),ink,1.1),('line',list(map(pix,arc)),ink,1.5),
           ('line',list(map(pix,[P,B] if idx==0 else [Q,C])),ink,1.15),
           ('line',list(map(pix,sq)),soft,.7)]
    for v,l,dx,dy in [(O,'O',-10,-9),(B,'B',-10,4),(C,'C',4,-4),(T,'P' if idx==0 else "P'",-3 if idx==0 else -18,-12 if idx==0 else 0)]:
        xx,yy=pix(v);items.extend([('circ',xx,yy,1.6,ink),('text',xx+dx,yy+dy,l,11)])
    return items
def build(mobile=False,pdf=False):
    if mobile:W,H=178,259; ops=panel(0,27,147)+panel(1,27,18)
    else:W,H=345,122;ops=panel(0,17,14)+panel(1,201,14)
    def pts(a):return ' '.join(f'{x:.3f},{H-y:.3f}' for x,y in a)
    if pdf:
        cv=Canvas(str(D/'sector-exchange.pdf'),pagesize=(W,H),invariant=True,pageCompression=1)
        cv.setTitle('Equal half-caps in a common sector');cv.setAuthor('Alexander Tolmachev')
    else:
        o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img"><title>Equal half-caps in a common sector</title><desc>In the first diagram the cap is the region outside the right triangle OPB. In the second the same sector is shown outside the right triangle OP′C. The legs of the two removed triangles agree.</desc>']
    for k,*v in ops:
        if k in ('line','poly'):
            a,col,*lw=v;isline=k=='line'
            if pdf:
                path=cv.beginPath();path.moveTo(*a[0])
                for xy in a[1:]: path.lineTo(*xy)
                if isline:
                    cv.setStrokeColor(HexColor(col));cv.setLineWidth(lw[0]);cv.setLineJoin(1);cv.drawPath(path,stroke=1,fill=0)
                else:
                    path.close();cv.setFillColor(HexColor(col));cv.drawPath(path,fill=1,stroke=0)
            elif isline:o.append(f'<polyline points="{pts(a)}" fill="none" stroke="{col}" stroke-width="{lw[0]}" stroke-linejoin="round"/>')
            else:o.append(f'<polygon points="{pts(a)}" fill="{col}"/>')
        if k=='circ':
            x,y,r,col=v
            if pdf:cv.setFillColor(HexColor(col));cv.circle(x,y,r,stroke=0,fill=1)
            else:o.append(f'<circle cx="{x}" cy="{H-y}" r="{r}" fill="{col}"/>')
        if k=='text':
            x,y,t,size=v
            if pdf:cv.setFillColor(HexColor(ink));cv.setFont('Times-Italic',size);cv.drawString(x,y,t)
            else:o.append(f'<text x="{x:.2f}" y="{H-y:.2f}" fill="{ink}" font-family="Georgia,serif" font-size="{size}" font-style="italic">{html.escape(t.replace(chr(39),chr(8242)))}</text>')
    if pdf:cv.showPage();cv.save()
    else:(D/('sector-exchange-mobile.svg' if mobile else 'sector-exchange.svg')).write_text(''.join(o)+'</svg>\n',encoding='utf-8')
assert abs(c*c+b*b-1)<1e-14 and abs(math.dist(Q,C)-b)<1e-14
build(pdf=True);build();build(mobile=True)
