import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
fig,axs=plt.subplots(1,2,figsize=(6.3,3.0))
g=[(0,0),(1,0),(0,1),(1,1)]
for ax,title in zip(axs,['At exponent one','Split-atom competitor below one']):
 ax.add_patch(Rectangle((-.5,-.5),2,2,fill=False,lw=1.2,ls='--',edgecolor='#999999'))
 ax.set_xlim(-.58,1.58);ax.set_ylim(-.58,1.58);ax.set_aspect('equal')
 ax.set_xticks([]);ax.set_yticks([]);ax.spines[:].set_visible(False)
 ax.set_title(title,fontsize=11)
 for x,y in g:
  if ax is axs[0]:
   ax.scatter([x],[y],s=85,c='#355c75',zorder=3)
  else:
   ax.scatter([x-.135,x+.135],[y,y],s=44,c='#355c75',zorder=3)
   ax.plot([x-.135,x+.135],[y,y],c='#ad713e',lw=1.3,zorder=2)
axs[1].annotate('',xy=(.135,-.19),xytext=(-.135,-.19),arrowprops=dict(arrowstyle='<->',color='#ad713e'))
axs[1].text(0,-.34,'$z$',ha='center',color='#ad713e',fontsize=12)
axs[0].plot([0,1],[0,0],c='#aaaaaa',ls=':',lw=1,zorder=1)
axs[0].plot([0,0],[0,1],c='#aaaaaa',ls=':',lw=1,zorder=1)
axs[0].text(.5,.07,'$L_1$',fontsize=10,color='#777777',ha='center')
axs[0].text(.07,.5,'$L_2$',fontsize=10,color='#777777',va='center')
fig.tight_layout()
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)