from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

root = Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,
                     'pdf.fonttype':42,'savefig.facecolor':'white'})
fig, ax = plt.subplots(figsize=(5.4, 3.1))
xs = np.linspace(-.10,1.04,300)
ax.plot(xs, xs**2, color='#56646b', lw=1.5, zorder=1)
colors = ['#214e77','#15756e','#ad572c']
for j,(t,col) in enumerate(zip((.24,.55,.86),colors)):
    # z0 = 1: q_z(t)=0 gives y=2tx-t²; q'_z(t)>0 means x<t.
    start = -.045
    # The tangent point is excluded, so depict it by an open circle.
    ax.plot([start,t],[2*t*start-t*t,t*t],color=col,lw=2.2,zorder=3)
    a=t-.065; b=t-.16
    ax.annotate('', xy=(b,2*t*b-t*t),xytext=(a,2*t*a-t*t),
              arrowprops=dict(arrowstyle='-|>',lw=1.7,color=col),zorder=4)
    ax.scatter([t],[t*t], s=27,facecolors='white',edgecolors=col,lw=1.4,zorder=5)
    ax.text(t-.035,t*t+.095,rf'$m(t_{j+1})$',color=col,ha='left',va='bottom',fontsize=10)
ax.set_xlim(-.12,1.19);ax.set_ylim(-.89,1.06)
ax.spines[['right','top']].set_visible(False)
ax.spines[['bottom','left']].set_color('#99a3a6')
ax.set_xlabel(r'$z_1$',labelpad=1);ax.set_ylabel(r'$z_2$',labelpad=1)
ax.set_xticks([0,.5,1]);ax.set_yticks([-.5,0,.5,1]);ax.tick_params(labelsize=8,colors='#56646b',length=3)
fig.subplots_adjust(left=.12,right=.99,top=.98,bottom=.15)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
