"""Draw the exact one-comparator discrepancy example (illustrative only)."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
P=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':12,'font.family':'DejaVu Sans','pdf.fonttype':42,'ps.fonttype':42})
fig,ax=plt.subplots(figsize=(6.3,2.4))
ax.set_xlim(0,10);ax.set_ylim(0,3.8);ax.axis('off')
ax.text(2.2,3.35,'Input',ha='center',weight='medium')
ax.text(6.7,3.35,'Output',ha='center',weight='medium')
ax.text(9.1,3.35,'Trace',ha='center',weight='medium')
for y,vals,sym in [(2.4,(0,1),'0'),(1.05,(1,0),'1')]:
    ax.text(.35,y,'$x$' if y>2 else '$y$',ha='center',va='center',fontsize=15)
    for i,bit in enumerate(vals):
        x=1.6+i*1.1
        ax.add_patch(FancyBboxPatch((x-.37,y-.32),.74,.64,boxstyle='round,pad=.03',facecolor=['#e5edf5','#dce9d8'][bit],edgecolor='#33526c',lw=1))
        ax.text(x,y,str(bit),ha='center',va='center',fontsize=14)
    ax.annotate('',xy=(5.28,y),xytext=(3.23,y),arrowprops={'arrowstyle':'->','lw':1.5,'color':'#465462'})
    ax.text(4.2,y+.24,'compare',ha='center',fontsize=10,color='#465462')
    for i,bit in enumerate((0,1)):
        x=6.1+i*1.1
        ax.add_patch(FancyBboxPatch((x-.37,y-.32),.74,.64,boxstyle='round,pad=.03',facecolor=['#e5edf5','#dce9d8'][bit],edgecolor='#33526c',lw=1))
        ax.text(x,y,str(bit),ha='center',va='center',fontsize=14)
    ax.text(9.1,y,sym,ha='center',va='center',fontsize=15,color='#9a4832',weight='medium')
ax.text(2.2,.25,'Hamming distance 2',ha='center',color='#33526c')
ax.text(6.7,.25,'Hamming distance 0',ha='center',color='#33526c')
ax.text(9.1,.25,'1 conflict',ha='center',color='#9a4832')
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.02)
fig.savefig(P/'figure-1.pdf',metadata={'Title':'One comparator and its trace','Creator':'Matplotlib'})
fig.savefig(P/'figure-1.png',dpi=180,metadata={'Title':'One comparator and its trace'})
