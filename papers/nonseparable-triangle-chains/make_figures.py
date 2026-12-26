#!/usr/bin/env python3
"""Draw one finite contact chain. Floating point is used solely to draw the illustration."""
from pathlib import Path
from math import expm1,log1p,log,sqrt
from xml.etree import ElementTree as X
import argparse
root=Path(__file__).resolve().parent
slug='nonseparable-triangle-chains'
q=5/166; m=8; e=1/m; eta=e/256

def data(t):
    b=1-q+q*t; H=(1-t+t*t)/b; v=1/(1+t+H); k=H*v; u=t*v; d=v+q*k; c=k*(1-q)-eta; D=-q*k
    E0=d*(k+D)-k*c; Ef=k*(v-u)+D*(v-k); R0=(v-c)/E0; Y0=d/E0; Z=(v-u)/Ef/R0; W=v/Ef/Y0
    F=log(Z)-log1p(q*expm1(e*log(W)))/e; h=-expm1(e*log(W))/k
    return F,(c,d,u,v,k,D,R0,Y0,h)
lo,hi=.65,.68
assert data(lo)[0]>0>data(hi)[0]
for _ in range(60):
    t=(lo+hi)/2
    if data(t)[0]>0:lo=t
    else:hi=t
_,(c,d,u,v,k,D,R,Y,h)=data((lo+hi)/2)
tris=[(c,d,0)]
for j in range(m):
    R*=1+D*h; Y*=1-k*h; E=D*k/(k*R+D*Y-1); x=v-E*R; y=E*Y
    tris.append((x,y,1-x-y-h*E))
assert abs(x-u)+abs(y-v)<1e-12

def vertices(p):
    a,b,c=p; w=1-sum(p); return [(a+w,b,c),(a,b+w,c),(a,b,c+w)]
def plane(p):return (p[1]+p[2]/2,sqrt(3)*p[2]/2)
def pp(p):return [plane(v) for v in vertices(p)]
def cyc(p):return p[2],p[0],p[1]
# Work in normalized equilateral coordinates; crop the zoom to a rectangle.
chain=[pp(a) for a in tris]
path=[b[2] for b in chain]
bridges=sum(chain[1:],[])+[path[0]]
loX=min(x for x,y in bridges)-.008; hiX=max(x for x,y in bridges)+.008
loY=min(y for x,y in bridges)-.005; hiY=max(y for x,y in bridges)+.005
zoom=(loX,loY,hiX,hiY)

def clip(points,box):
    pts=points
    for axis,sgn,bnd in [(0,1,box[0]),(1,1,box[1]),(0,-1,box[2]),(1,-1,box[3])]:
        if not pts:return []
        new=[]; p=pts[-1]
        for z in pts:
            pin=sgn*(p[axis]-bnd)>=0; zin=sgn*(z[axis]-bnd)>=0
            if pin!=zin:
                f=(bnd-p[axis])/(z[axis]-p[axis]);new.append(tuple(p[i]+f*(z[i]-p[i]) for i in [0,1]))
            if zin:new.append(z)
            p=z
        pts=new
    return pts

def draw(mobile=False):
    W,H=(345,470) if mobile else (710,246)
    palette={'ink':'264349','muted':'526c73','gray':'879c9c','light':'e0efea','green':'247765','brown':'954c25','gold':'f4c38d','pale':'f8faf8','white':'ffffff'}
    obj=[]
    def poly(pts,stroke,fill='none',w=1,dash=False,closed=True):obj.append(('poly' if closed else 'line',pts,stroke,fill,w,dash))
    def label(x,y,t,col='ink',size=13,align='start'):obj.append(('text',(x,y),t,col,size,align))
    def dot(pt,col):obj.append(('circle',pt,col,2.1))
    def fit(box,screen):
        x,y,X,Y=box; a,b,A,B=screen; S=min((A-a)/(X-x),(B-b)/(Y-y)); cx=(a+A)/2;cy=(b+B)/2
        return lambda p:(cx+S*(p[0]-(X+x)/2),cy-S*(p[1]-(Y+y)/2))
    def rect(b):x,y,X,Y=b;return [(x,y),(X,y),(X,Y),(x,Y)]
    def painted(pts,trans,stroke='green',fill='light',w=1.1,dash=False):poly([trans(t) for t in pts],stroke,fill,w,dash)
    x2,y2=(0,231) if mobile else (358,0)
    label(7,18,'A. Three cyclic sectors',size=16)
    label(x2+7,y2+18,'B. One chain, enlarged',size=16)
    fp=fit((0,0,1,sqrt(3)/2),(18,36,320,219));painted([(0,0),(1,0),(.5,sqrt(3)/2)],fp,'gray','white',1.65)
    for i in [0,1,2]:
        for j,p in enumerate(tris):
            for k1 in range(i):p=cyc(p)
            painted(pp(p),fp,'green' if j==0 else 'brown','light' if j==0 else 'gold',1.45 if j==0 else .7)
    painted(rect(zoom),fp,'ink','none',1.25,True)
    leftbottom=fp((loX,loY));poly([leftbottom,(leftbottom[0]+37,leftbottom[1]+27),(leftbottom[0]+65,leftbottom[1]+27)],'muted','none',.75,False,False);label(leftbottom[0]+67,leftbottom[1]+31,'detail B','muted',11)
    zp=fit(zoom,(x2+25,y2+39,x2+315,y2+217)); painted(rect(zoom),zp,'gray','pale',.7)
    support=clip(chain[0],zoom)
    if support:painted(support,zp,'green','light',1.1)
    for a in chain[1:]:painted(a,zp,'brown','gold',1.25)
    poly([zp(a) for a in path],'ink','none',.8,True,False)
    for p in (path[0],path[-1]):dot(zp(p),'ink')
    ini=zp(path[0]); end=zp(path[-1]);
    # The tip of the support and the terminal point bound the increasing sequence of contacts.
    for pt,dx,dy,word in [(ini,-25,7,'support tip'),(end,22,-7,'last vertex')]:
        p1=(pt[0]+dx,pt[1]+dy);p2=(p1[0]+(10 if dx>0 else -10),p1[1]);poly([pt,p1,p2],'muted','none',.75,False,False);label(p2[0]+(3 if dx>0 else -3),p2[1]+3,word,'muted',12,'start' if dx>0 else 'end')
    def color(k): return 'none' if k=='none' else '#'+palette[k]
    svg=X.Element('svg',xmlns='http://www.w3.org/2000/svg',viewBox=f'0 0 {W} {H}',width=str(W),height=str(H),role='img')
    X.SubElement(svg,'title').text='Three supports and their chains of positive bridge triangles'
    X.SubElement(svg,'desc').text='Overview of a normalized triangular container and an enlarged view of eight successive bridges from one support tip to a prescribed terminal vertex.'
    tk=[r'\begin{tikzpicture}[x=.0085in,y=-.0085in,line cap=round,line join=round]',rf'\path[use as bounding box] (0,0) rectangle ({W},{H});'];tk+=[r'\definecolor{ocg'+k+'}{HTML}{'+v+'}' for k,v in palette.items()]
    def coord(p):return '('+','.join(f'{v:.3f}' for v in p)+')'
    for kind,*a in obj:
        if kind in ('poly','line'):
            pts,stroke,fill,ww,dash=a
            att={'points':' '.join(f'{x:.3f},{y:.3f}' for x,y in pts),'stroke':color(stroke),'fill':color(fill),'stroke-width':str(ww),'stroke-linejoin':'round','stroke-linecap':'round'}
            if dash:att['stroke-dasharray']='3 3'
            X.SubElement(svg,'polygon' if kind=='poly' else 'polyline',att)
            opt='draw=ocg'+stroke+',line width='+f'{ww*.55:.3f}pt'+(',fill=ocg'+fill if fill!='none' else '')+(',dashed' if dash else '');tk.append(r'\path['+opt+'] '+' -- '.join(map(coord,pts))+(' -- cycle' if kind=='poly' else '')+';')
        elif kind=='circle':
            (x,y),co,rad=a;X.SubElement(svg,'circle',cx=f'{x:.3f}',cy=f'{y:.3f}',r=str(rad),fill=color(co));tk.append(r'\fill[ocg'+co+'] '+coord((x,y))+' circle[radius=1.2pt];')
        else:
            (x,y),t,co,sz,align=a;el=X.SubElement(svg,'text',x=f'{x:.3f}',y=f'{y:.3f}',fill=color(co),**{'font-family':'Georgia, serif','font-size':str(sz),'text-anchor':align});el.text=t
            pos='base west' if align=='start' else 'base east';tk.append(r'\node[anchor='+pos+',inner sep=0pt,text=ocg'+co+r',font=\fontsize{'+f'{sz*.61:.2f}'+r'}{11}\selectfont] at '+coord((x,y))+' {'+t+'};')
    tk.append(r'\end{tikzpicture}'); suffix='-mobile' if mobile else ''; (root/(slug+'-contacts'+suffix+'.svg')).write_bytes(X.tostring(svg,encoding='utf-8')+b'\n');return '\n'.join(tk)

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--install-tex',action='store_true');opt=ap.parse_args()
    tikz=draw();draw(True)
    tex=root/'paper.tex';source=tex.read_text()
    block='\\begin{figure}[tbp]\n\\centering\n'+tikz+'\n\\caption{A finite chain drawn from the product equations, with eight steps in each sector. The three large triangles support the container. In the enlarged sector the dashed line joins the distinguished vertices of the small bridges. The figure illustrates the contact construction; it is not the numerical certificate.}\\label{fig:contacts}\n\\end{figure}'
    if opt.install_tex:
        assert '%FIGURE%' in source;tex.write_text(source.replace('%FIGURE%',block))
    else:assert block in source,'figure source does not match the frozen LaTeX'
