from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle

out=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'axes.titlesize':11,'mathtext.fontset':'stix','font.family':'DejaVu Serif','pdf.fonttype':42})
fig, (a,b)=plt.subplots(1,2,figsize=(8.4,3.3),gridspec_kw={'width_ratios':[1.05,1]},layout='constrained')
t=np.linspace(0,2*np.pi,601)
x=np.sign(np.cos(t))*np.sqrt(np.abs(np.cos(t))); y=np.sign(np.sin(t))*np.sqrt(np.abs(np.sin(t)))
colors=['#edf4f2','#d9eae5','#c1ddd5']
for j,r in enumerate([1,.5,.25]):
    a.fill(r*x,r*y,color=colors[j],zorder=1+j)
    a.plot(r*x,r*y,color='#245b50',lw=.9,zorder=4)
for j,r in enumerate([.76,.38]):
    angles=np.linspace(0,2*np.pi,(12 if j==0 else 8),endpoint=False)+.15
    xx=r*np.sign(np.cos(angles))*np.sqrt(np.abs(np.cos(angles)))
    yy=r*np.sign(np.sin(angles))*np.sqrt(np.abs(np.sin(angles)))
    a.scatter(xx,yy,s=17,color='#234e73',zorder=8)
a.scatter([0],[0],s=20,marker='+',color='#173a53',zorder=9)
# The figure is schematic: exterior rings illustrate relative mesh scale, not a counted net.
a.annotate(r'$r=1$',xy=(.94,.76),xytext=(1.08,.94),ha='left',arrowprops={'arrowstyle':'-','color':'#56666a','lw':.7})
a.annotate(r'$r=1/2$',xy=(.48,-.43),xytext=(1.03,-.83),ha='left',arrowprops={'arrowstyle':'-','color':'#56666a','lw':.7})
a.text(0,.115,'inner ball',ha='center',va='center',fontsize=8,color='#173a53')
a.set_xlim(-1.16,1.46); a.set_ylim(-1.08,1.12); a.set_aspect('equal'); a.axis('off'); a.set_title('Relative nets on norm shells',pad=10)
# illustrate correction intervals in log-frequency coordinates.
b.set_title('Cutoff shifts for even powers',pad=10)
b.set_xlim(-.12,3.55); b.set_ylim(-.45,3.55)
for j,(ypos,r) in enumerate([(2.95,1),(2.15,.5),(1.35,.25),(.55,.125)]):
    k=int(round(np.log2(1/r)))
    b.plot([0,3.3],[ypos,ypos],lw=.7,color='#adb6b9',zorder=1)
    if k>0:
        b.add_patch(Rectangle((0,ypos-.115),k,.23,facecolor='#94c2b5',edgecolor='#245b50',linewidth=.75,zorder=3))
    b.scatter([k],[ypos],s=24,color='#245b50',zorder=5)
    b.text(-.06,ypos,r'$r='+('1' if k==0 else '2^{-'+str(k)+'}')+'$',ha='right',va='center')
for j in range(4):
    b.axvline(j,ls=':',lw=.55,color='#a5aead',zorder=0)
b.set_xticks(range(4),['1','2','4','8']); b.set_xlabel(r'frequency $\xi$ (logarithmic scale)',labelpad=5)
b.set_yticks([])
for spine in ('left','right','top'): b.spines[spine].set_visible(False)
b.spines['bottom'].set_color('#506260')
b.legend(handles=[Line2D([0],[0],lw=6,color='#94c2b5',label='exact polynomial correction')],loc='upper right',bbox_to_anchor=(1,.995),frameon=False,fontsize=9)
# reserve left label space by allowing text beyond axes.
fig.savefig(out/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
