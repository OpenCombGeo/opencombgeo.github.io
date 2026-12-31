"""Read and verify both arrays in Section 4, then show the box 001."""
from pathlib import Path
import re,itertools
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
tex=Path("paper.tex").read_text()
a,b=re.findall(r'\\begin\{array\}\{[^}]+\}(.*?)\\end\{array\}',tex,re.S)
rows=[re.findall(r'[01]{3}',line) for line in a.strip().splitlines()]
assert len(rows)==3 and all(len(r)==9 for r in rows)
v={(i,j,k):rows[j][3*i+k] for i,j,k in itertools.product(range(3),repeat=3)}
assert all(x==1 or x==2*int(t) for xyz,c in v.items() for x,t in zip(xyz,c))
def box(e):
 return {tuple(int(x)+y for x,y in zip(e,z)) for z in itertools.product(range(2),repeat=3)}
seen={}
for key,labels,n in re.findall(r'([01]{3})&([^&]+)&(\d+)',b):
 palette=sorted(set(v[x] for x in box(key)))
 assert palette==re.findall(r'[01]{3}',labels) and len(palette)==int(n)
 seen[key]=int(n)
assert len(seen)==8 and max(seen.values())==4
fig,axes=plt.subplots(1,3,figsize=(8.4,3.0))
fig.subplots_adjust(left=.035,right=.965,top=.81,bottom=.03,wspace=.18)
ink='#183551';teal='#006c6e'
for i,ax in enumerate(axes):
 ax.set(xlim=(-.55,2.55),ylim=(2.55,-.55),aspect='equal')
 ax.axis('off')
 ax.set_title('$v_1 = '+str(i)+'$',fontsize=16,color=ink,pad=9)
 if i<2:ax.add_patch(Rectangle((.5,-.5),2,2,facecolor='#d6efeb',edgecolor=teal,lw=2.2,zorder=2))
 for j in range(3):
  for k in range(3):
   ax.add_patch(Rectangle((k-.5,j-.5),1,1,fill=False,edgecolor='#a3babf',lw=.8,zorder=3 if (i,j,k) not in box('001') else 1))
   hi=(i,j,k) in box('001')
   ax.text(k,j,v[i,j,k],ha='center',va='center',color=teal if hi else ink,fontfamily='monospace',fontsize=15,fontweight='bold' if hi else 'normal')
 if i<2:
  ax.plot([.5,2.5],[.5,.5],color='#99cbc7',lw=.9)
  ax.plot([1.5,1.5],[-.5,1.5],color='#99cbc7',lw=.9)
fig.savefig('figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=220)
