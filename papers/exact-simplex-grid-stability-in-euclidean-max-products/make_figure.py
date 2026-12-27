from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','pdf.fonttype':42,'font.size':10})
fig,ax=plt.subplots(figsize=(6,2.52))
teal='#21554f'; amber='#9a5d19'; pale='#c6d6d3'
for a in range(3):
 ax.plot([a,a],[0,2],color=pale,lw=.85,zorder=1)
 ax.plot([0,2],[a,a],color=pale,lw=.85,zorder=1)
for a,b in [(a,b) for a in range(3) for b in range(3) if (a,b) not in [(0,1),(1,0),(1,1)]]:
 ax.scatter([a],[b],s=22,color='#b5c7c3',zorder=2)
ax.scatter([0,1],[1,0],s=112,marker='o',color=teal,zorder=3)
ax.scatter([1],[1],s=155,facecolor='#faf7ed',edgecolor=amber,linewidth=1.6,zorder=3)
for xy,xytext in [((.87,1),(.12,1)),((1,.87),(1,.12))]:
 ax.annotate('',xy=xy,xytext=xytext,arrowprops=dict(arrowstyle='-|>',lw=1.6,color=amber,mutation_scale=12),zorder=4)
ax.text(-.1,1.21,'first word',ha='center',color=teal)
ax.text(1,-.28,'second word',ha='center',color=teal)
ax.annotate('vacant word',xy=(1.08,1.07),xytext=(2.65,1.63),va='center',ha='left',color=amber,arrowprops=dict(arrowstyle='-',lw=.8,color=amber))
ax.text(2.65,.96,'Different coordinates',ha='left',color='#283c39')
ax.text(2.65,.68,'cannot charge this',ha='left',color='#283c39')
ax.text(2.65,.40,'word together.',ha='left',color='#283c39')
ax.set_xlim(-.58,4.52);ax.set_ylim(-.45,2.28);ax.set_aspect('equal');ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'Title':'Different coordinates cannot charge one vacant word','Creator':'OpenCombGeo'})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
