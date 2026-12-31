from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':12,'font.family':'DejaVu Sans','pdf.fonttype':42})
p=Path(__file__).parent
fig,ax=plt.subplots(figsize=(7,3.35))
fig.patch.set_facecolor('white')
ax.set_xlim(-.35,4.35); ax.set_ylim(-.35,2.4);ax.axis('off')
colors=['#225781','#bf5926','#27806a']
for i,(y,label,c) in enumerate(zip([2,1,0],['i','k','j'],colors)):
    ax.plot([.15,1,2,3,3.85],[y,y,1,2-y,2-y],color=c,lw=2.7,solid_capstyle='round')
    ax.text(0,y,label,ha='right',va='center',color=c,fontsize=15,fontweight='bold')
    ax.text(4,y if i==1 else 2-y,label,ha='left',va='center',color=c,fontsize=15,fontweight='bold')
ax.scatter([2],[1],color='#273444',s=24,zorder=5)
ax.text(.58,2.24,'Before reversal',ha='center',fontsize=11,color='#334155')
ax.text(3.42,2.24,'After reversal',ha='center',fontsize=11,color='#334155')
ax.text(2,-.25,'One triple crossing',ha='center',fontsize=11,color='#334155')
fig.tight_layout(pad=.5)
fig.savefig(p/'figure-1.pdf')
fig.savefig(p/'figure-1.png',dpi=180)
