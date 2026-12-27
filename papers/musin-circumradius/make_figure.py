from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':12,'mathtext.fontset':'stix','pdf.fonttype':42})
here=Path(__file__).resolve().parent
f,a=plt.subplots(figsize=(6.8,3.05))
a.plot(0,0,'o',color='#b55e3c',ms=10,zorder=5);a.text(0,-.17,r'$c$',ha='center',va='top',color='#a64c32')
for x,y,s in [(-2,1,4),(2,1,2),(-2,-.85,2),(2,-.85,1)]:
    xx=x-(.65 if x>0 else -.65)
    a.plot([0,xx],[0,y],color='#999',lw=1.2,zorder=1)
    box=FancyBboxPatch((x-.65,y-.32),1.3,.64,boxstyle='round,pad=.03,rounding_size=.05',edgecolor='#287b86',facecolor='#e8f3f4',lw=1.4)
    a.add_patch(box)
    a.text(x,y+.10,r'$K_{5,5}$',color='#236b73',ha='center')
    a.text(x,y-.15,f'{s} in each part',fontsize=10,ha='center',color='#303030')
for j,(x,y) in enumerate([(-.55,1.35),(0,1.52),(.55,1.35)]):
    a.plot([0,x],[0,y],lw=1,color='#888')
    a.plot(x,y,'o',ms=4,color='#777')
a.text(0,1.75,r'$M$ leaves',ha='center',color='#555')
a.set(xlim=(-2.82,2.82),ylim=(-1.3,1.97),aspect='equal');a.axis('off')
f.savefig(here/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
f.savefig(here/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.06)
