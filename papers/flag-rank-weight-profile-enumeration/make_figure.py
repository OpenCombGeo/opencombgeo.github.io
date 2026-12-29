from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'cm','pdf.fonttype':42,'font.size':11})
r=[0,1,2,2,2,1,1,0]
h=[0,1,1,2,1,1,0]
half=[h[0]]
for i in range(1,7): half.extend([r[i],h[i]])
f,(ax,bx)=plt.subplots(2,1,figsize=(7.1,2.4),gridspec_kw={'height_ratios':[1.1,1]})
f.subplots_adjust(left=.16,right=.985,bottom=.15,top=.985,hspace=.30)
for a in [ax,bx]:
 a.spines[['top','right','left']].set_visible(False)
 a.spines['bottom'].set_color('#99a3a8')
 a.set_ylim(-.19,2.4); a.set_yticks([0,1,2]); a.tick_params(axis='y',length=0,pad=3,labelsize=9)
 a.grid(axis='y',color='#d9e3dd',linewidth=.65); a.set_axisbelow(True)
ax.plot(range(13),half,c='#68747a',lw=1.6,zorder=3)
ax.scatter(range(1,13,2),half[1::2],c='#2f6d4d',s=32,zorder=4,edgecolor='white',linewidth=.45)
ax.scatter(range(0,13,2),half[0::2],c='#b88750',s=32,zorder=4,edgecolor='white',linewidth=.45)
ax.set_xticks(range(13),['$h_0$']+['$%s_%d$'%('r' if i%2 else 'h',(i+1)//2) for i in range(1,13)])
ax.tick_params(axis='x',length=0,pad=3)
ax.set_ylabel('Combined',labelpad=9,fontsize=10,color='#374151')
bx.plot(range(8),r,c='#2f6d4d',lw=1.65,zorder=3)
bx.scatter(range(8),r,c='#2f6d4d',s=32,zorder=4,edgecolor='white',linewidth=.45)
bx.set_xticks(range(8),['$r_%d$'%i for i in range(8)])
bx.tick_params(axis='x',length=0,pad=3)
bx.set_ylabel('Profile',labelpad=9,fontsize=10,color='#374151')
f.savefig(p/'figure-1.pdf',metadata={'Title':'Combined and ordinary rank profiles','Creator':'OpenCombGeo'})
f.savefig(p/'figure-1.png',dpi=180,metadata={'Title':'Combined and ordinary rank profiles'})
