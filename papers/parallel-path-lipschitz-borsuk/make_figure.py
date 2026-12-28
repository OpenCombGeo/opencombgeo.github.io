"""Illustrate the parallel paths and exact binomial product for r=(2,3,4)."""
from pathlib import Path
from datetime import datetime, timezone
from math import comb
import os
os.environ['SOURCE_DATE_EPOCH']='1798416000'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42,'axes.unicode_minus':False})
P=Path(__file__).parent
fig,(ax,bx)=plt.subplots(1,2,figsize=(10.8,3.8),gridspec_kw={'width_ratios':[1.05,1]})
ax.set_title('(a) Three paths',fontsize=12,weight='medium')
ax.set_xlim(-.45,4.45);ax.set_ylim(-1.5,1.5);ax.axis('off')
rows=[(2,[1,0],.95),(3,[0,1,0],0),(4,[1,0,1,0],-.95)]
for r,bits,h in rows:
 xy=[(0,0)]+[(4*j/r,h) for j in range(1,r)]+[(4,0)]
 for j,((x,y),(u,v)) in enumerate(zip(xy,xy[1:])):
  ax.plot([x,u],[y,v],lw=2.1,color='#246b5e',zorder=1)
  oy=.11 if h>=0 else -.13
  ax.text((x+u)/2,(y+v)/2+oy,str(bits[j]),ha='center',va='center',color='#233a39',bbox={'fc':'white','ec':'none','pad':.4},zorder=3)
 for x,y in xy[1:-1]:
  ax.scatter(x,y,s=35,c='#246b5e',linewidths=0,zorder=2)
for x,lab in [(0,'$s$'),(4,'$t$')]:
 ax.scatter(x,0,s=55,c='#bf7c42',zorder=4)
 ax.text(x,-.25,lab,ha='center',fontsize=12)
ax.text(2,-1.34,'Binary edge labels for $m=0$',ha='center',color='#475965')
bx.set_title('(b) Common row-count parameter',fontsize=12,weight='medium');bx.axis('off')
r=[2,3,4];rows=[]
for m in range(-1,2):
 k=[m+x//2 for x in r];p=1
 for x,y in zip(r,k):p*=comb(x,y)
 rows.append([str(m),*map(str,k),str(p)])
assert sum(int(x[-1]) for x in rows)==52
tab=bx.table(cellText=rows,colLabels=['$m$','$k_1$','$k_2$','$k_3$','Product'],cellLoc='center',colLoc='center',bbox=[.02,.34,.96,.53])
tab.auto_set_font_size(False);tab.set_fontsize(11)
for (i,j),cell in tab.get_celld().items():
 cell.set_edgecolor('#d4dfdd');cell.set_linewidth(.8)
 cell.set_facecolor('#e9f2ef' if i==0 else ('#f7faf9' if i%2 else 'white'))
 if i==0:cell.set_text_props(weight='medium')
bx.text(.5,.2,'Total: $4+36+12=52$',ha='center',va='center',fontsize=12,color='#246b5e',transform=bx.transAxes)
fig.subplots_adjust(left=.03,right=.97,top=.88,bottom=.07,wspace=.16)
stamp=datetime(2026,12,28,tzinfo=timezone.utc)
fig.savefig(P/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp})
fig.savefig(P/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo figure generator'})
