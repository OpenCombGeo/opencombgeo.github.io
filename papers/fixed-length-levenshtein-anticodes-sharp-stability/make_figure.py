import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from datetime import datetime, timezone
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(10,3.8),gridspec_kw={'width_ratios':[1.45,1]})
ax=axs[0]; ax.set_xlim(-.15,10.05);ax.set_ylim(-.3,4.6);ax.axis('off');ax.set_title('(a) Two repairs of an alternating cell',loc='left',fontweight='medium')
rows=[('Before repair','01011010',3.65,{3,4}),('Delete one $1$','0101010',2.45,{3}),('Insert a $0$','010101010',1.25,{4})]
for lab,w,y,mark in rows:
    ax.text(0,y+.34,lab,fontsize=9,color='#334155',va='center')
    start=0.1
    for i,c in enumerate(w):
        x=start+.91*i
        fc='#f9e3cb' if i in mark else '#eef3f8'
        ec='#b97837' if i in mark else '#9aabb9'
        ax.add_patch(Rectangle((x,y-.45),.78,.53,facecolor=fc,edgecolor=ec,linewidth=.9))
        ax.text(x+.39,y-.185,c,ha='center',va='center',fontsize=12,color='#1f2937')
    ax.text(start+.91*len(w)+.12,y-.185,f'length {len(w)}',fontsize=9,color='#475569',va='center')
ax.text(.1,.06,'The two repaired words differ in length by 2.',fontsize=9,color='#475569')
ax=axs[1];ax.set_title('(b) Feasible run-length intervals',loc='left',fontweight='medium');ax.set_xlim(5.5,14.5);ax.set_ylim(9.5,18.5);ax.set_xticks([7,9,11,13]);ax.set_yticks([11,13,15,17]);ax.set_xlabel('Alternating run length 1');ax.set_ylabel('Alternating run length 2');ax.set_aspect('equal');ax.grid(color='#e5e7eb',linewidth=.6)
boxes=[(7,11,4,4,'#3979a8'),(9,11,4,4,'#d18042'),(9,13,2,4,'#319477')]
for x,y,w,h,c in boxes:
    ax.add_patch(Rectangle((x,y),w,h,facecolor=c,edgecolor=c,alpha=.16,lw=2));ax.add_patch(Rectangle((x,y),w,h,facecolor='none',edgecolor=c,lw=1.6))
for x in [9,11]:
    for y in [13,15]:ax.scatter(x,y,s=27,facecolor='#232c38',edgecolor='white',linewidth=.5,zorder=5)
ax.text(13.45,17.65,'Common choices',ha='right',va='top',fontsize=8,color='#232c38')
fig.tight_layout(pad=1.2)
fig.savefig('figure-1.pdf',metadata={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)})
fig.savefig('figure-1.png',dpi=180)
