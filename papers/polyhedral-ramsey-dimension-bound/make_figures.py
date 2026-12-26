#!/usr/bin/env python3
"""Draw two explanatory mathematical figures in responsive SVG layouts; Python stdlib only."""
from pathlib import Path
from html import escape
D=Path(__file__).resolve().parent; S='polyhedral-ramsey-dimension-bound'
ink='#263d42'; muted='#536b70'; green='#187567'; gold='#9d5429'; blue='#345998'
def tx(x,y,st,sz=18,c=ink,anchor='middle',ital=False):
 return f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" font-family="Georgia,serif" font-size="{sz}" font-style="{"italic" if ital else "normal"}" fill="{c}">{escape(st)}</text>'
def line(x,y,u,v,col,width=1.6,dash=''):
 return f'<path d="M{x:g},{y:g}L{u:g},{v:g}" stroke="{col}" stroke-width="{width}" fill="none"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
def header(W,H,title,desc):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>'
def save(stem,arr): (D/(S+'-'+stem+'.svg')).write_text(''.join(arr)+'</svg>\n',encoding='utf-8')
for m in (False,True):
 W,H=((400,244) if m else (710,260));pw=W-88;root=47;axis=H-62;yk=71 if m else 80;pts=[(0,0),(1,.62),(2.4,-.35),(4,.73)]
 a=[header(W,H,'A bent metric baton','Four points with horizontal coordinates 0, 1, 2.4 and 4 and vertical coordinates 0, 0.62, −0.35 and 0.73. For each pair its horizontal separation is its max-norm distance.')]
 a.append(line(root-15,axis,W-20,axis,ink,1.8));a.append(line(root-15,axis,root-15,20,ink,1.8));a.append('<path d="M%d %d l-8 -4 v8 z" fill="%s"/>'%(W-14,axis,ink));a.append('<path d="M%d %d l-4 8 h8 z" fill="%s"/>'%(root-15,14,ink));a.append(tx(W-18,axis+25,'x',19,ink,'middle',True));a.append(tx(root-29,23,'y',19,ink,'middle',True)); tr=lambda x,y:(root+pw*x/4,axis-67-yk*y)
 for i,(x,y) in enumerate(pts):
  X,Y=tr(x,y);a.append(line(X,Y,X,axis,muted,1.1,'4 4'));a.append(tx(X,axis+21,['b₁','b₂','b₃','b₄'][i],19,ink,ital=True))
 if len(pts)>1:a.append('<path d="M'+'L'.join(f'{u:g},{v:g}' for u,v in (tr(x,y) for x,y in pts))+f'" fill="none" stroke="{green}" stroke-width="4" stroke-linejoin="round"/>')
 for x,y in pts:
  X,Y=tr(x,y);a.append(f'<circle cx="{X:g}" cy="{Y:g}" r="5" fill="{green}"/>')
 a.append(tx(W/2,H-7,'Horizontal coordinate records every distance',16,muted));save('baton'+('-mobile' if m else ''),a)
 W,H=((400,274) if m else (710,260));side=152 if m else 204;x=34 if m else 81;y=45 if m else 25
 a=[header(W,H,'Three phase strips with no common point','A unit square represents one phase period. The narrow vertical bands occur near x=0 modulo 1, the horizontal bands near y=0, and the diagonal bands near x+y=one half; they have no triple intersection.'),f'<defs><clipPath id="square"><rect x="{x}" y="{y}" width="{side}" height="{side}"/></clipPath></defs>',f'<g clip-path="url(#square)">']
 tr=lambda u,v:(x+side*u,y+side*(1-v));points=lambda p:' '.join(f'{u:g},{v:g}' for u,v in (tr(*pt) for pt in p)); eps=.075
 for t in (0,1):
  a.append(f'<polygon points="{points([(t-eps,0),(t+eps,0),(t+eps,1),(t-eps,1)])}" fill="#83c6b8"/>');a.append(f'<polygon points="{points([(0,t-eps),(1,t-eps),(1,t+eps),(0,t+eps)])}" fill="#e2ac80" opacity=".77"/>')
 for t in (.5,1.5):a.append(f'<polygon points="{points([(-1,t+1-eps),(-1,t+1+eps),(2,t-2+eps),(2,t-2-eps)])}" fill="#7e9bc6" opacity=".83"/>')
 a.extend(['</g>',f'<rect x="{x}" y="{y}" width="{side}" height="{side}" stroke="{ink}" stroke-width="1.7" fill="none"/>']);a.append(tx(x+side+6,y+side+19,'x',17,ink,ital=True));a.append(tx(x-12,y-8,'y',17,ink,ital=True)); xx=211 if m else 341
 for j,(s,c) in enumerate([('x ≈ 0',green),('y ≈ 0',gold),('x + y ≈ ½',blue)]):
  Y=y+(.24+.27*j)*side;a.append(line(xx,Y-5,xx+22,Y-5,c,4.2));a.append(tx(xx+32,Y+2,s,19 if m else 23,c,'start'))
 a.append(tx(W/2,H-8,'All three conditions are taken modulo one',16,muted));save('phases'+('-mobile' if m else ''),a)
