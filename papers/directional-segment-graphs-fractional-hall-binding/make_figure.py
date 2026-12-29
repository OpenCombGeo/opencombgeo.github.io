"""Illustrative local geometry, not a certificate."""
from pathlib import Path
import os
os.environ.setdefault('SOURCE_DATE_EPOCH','1798502400')
os.environ.setdefault('MPLCONFIGDIR',str(Path(__file__).resolve().parent/'mpl'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.lines import Line2D
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(8.6,2.52))
ax.set_xlim(0,12.2); ax.set_ylim(-.12,3.55)
ax.axis('off')
# Suffix pillars 1,2. Central pillar 4.7. Prefix pillars 7,9.
boxes=[(1.0,1.8),(2.5,3.35),(4.65,5.55),(7.02,7.85),(9.02,9.85)]
for l,r in boxes:
 ax.add_patch(Rectangle((l,.34),r-l,2.32,facecolor='#e5edf2',edgecolor='#8295a1',lw=.8,zorder=1))
 for f in (.28,.72):
  x=l+f*(r-l)
  ax.plot([x-.12,x+.12],[.08,2.89],color='#4a6478',lw=1.6,zorder=2)
# D1 and D2 on y=.7+.18*x. choose bands at x ranges inside required gaps.
x0,xc,x2=.28,4.03,6.70
y=lambda x:.68+.26*x
# second band's x around 6.28, first band x around 3.78; strip starts left of whole D portion.
for xleft,ylo,yhi,color in [(3.44,y(3.57),y(3.94),'#b85c00'),(5.75,y(5.95),y(6.48),'#7a3ea0')]:
 ax.add_patch(Rectangle((xleft,ylo),12.04-xleft,yhi-ylo,facecolor=color,alpha=.13,zorder=3))
 ax.plot([xleft,12.04,12.04,xleft,xleft],[ylo,ylo,yhi,yhi,ylo],color=color,lw=1.15,ls=(0,(4,2)),zorder=4)
ax.plot([x0,xc],[y(x0),y(xc)],c='#b85c00',lw=2.7,zorder=5,solid_capstyle='round')
ax.plot([xc,x2],[y(xc),y(x2)],c='#7a3ea0',lw=2.7,zorder=5,solid_capstyle='round')
ax.plot(xc,y(xc),'o',ms=4.5,mec='#202020',mfc='white',zorder=6)
ax.text((x0+xc)/2,-.01,'$D_1^j$',ha='center',va='top',color='#b85c00')
ax.text((xc+x2)/2,-.01,'$D_2^j$',ha='center',va='top',color='#7a3ea0')
ax.text(2.2,3.19,'Suffix ($k>j$)',ha='center')
ax.text(5.1,3.19,'Pillar $j$',ha='center')
ax.text(8.42,3.19,'Prefix ($k<j$)',ha='center')
ax.text(.20,2.98,'root',ha='left',color='#515151')
ax.annotate('',xy=(12.02,2.95),xytext=(10.45,2.95),arrowprops={'arrowstyle':'->','color':'#515151','lw':1.0})
ax.text(11.25,3.19,'towards $Z$',ha='center',color='#515151')
# Label the strips at right without crossing lines.
ax.text(11.95,y(3.57)-.10,'first',ha='right',va='top',color='#b85c00')
ax.text(11.95,y(6.48)+.09,'second',ha='right',va='bottom',color='#7a3ea0')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.07)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo'})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
