"""Illustrate the exact row-boundary test for b=2, eta=1.1, x0=32."""
from datetime import datetime, timezone
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.ticker import MultipleLocator
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False})
b,eta,x0=2,1.1,32
fig,ax=plt.subplots(figsize=(7.1,2.4))
fig.subplots_adjust(left=.16,right=.98,bottom=.22,top=.96)
lo,hi=-34,108
for j,y in [(5,0),(6,1),(7,2)]:
 w=b**j;R=.5+eta*b**(1+j/2)
 for m in range(-4,6):
  a=(m-.5)*w;z=(m+.5)*w
  if z<lo or a>hi:continue
  left=max(a,lo);right=min(z,hi)
  candidate=(a<=x0+R and z>=x0-R)
  ax.add_patch(Rectangle((left,y-.27),right-left,.54,facecolor='#e0eee9' if candidate else '#f7f8f6',edgecolor='#5e716b',linewidth=.75))
 ax.plot([x0-R,x0+R],[y,y],color='#a24430',lw=2.7,solid_capstyle='round',zorder=4)
 ax.plot([x0-R,x0+R],[y,y],linestyle='none',marker='|',markersize=9,markeredgewidth=1.3,color='#a24430',zorder=5)
 ax.text(hi-1,y+.33,'two candidates' if j==6 else 'one candidate',ha='right',va='bottom',fontsize=8.5,color='#224d43')
ax.axvline(x0,color='#304548',ls='--',lw=1,zorder=3)
ax.set_xlim(lo,hi);ax.set_ylim(-.48,2.55)
ax.set_yticks([0,1,2],labels=['row 5','row 6','row 7']);ax.set_xticks([-32,0,32,64,96]);ax.set_xticklabels(['−32','0','$x_0=32$','64','96'])
ax.tick_params(axis='y',length=0);ax.tick_params(axis='x',length=3,color='#5e716b');ax.spines['left'].set_visible(False);ax.spines['bottom'].set_color('#5e716b')
ax.set_xlabel('Horizontal units $W$',labelpad=1)
T=datetime(2026,12,28,tzinfo=timezone.utc)
fig.savefig('figure-1.pdf',metadata={'Title':'Centered row-boundary test','Creator':'OpenCombGeo','CreationDate':T,'ModDate':T})
fig.savefig('figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
