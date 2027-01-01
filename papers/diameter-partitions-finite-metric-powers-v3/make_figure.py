"""Sharp equality thresholds in Theorem 4."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
mpl.rcParams.update({'font.size':14,'font.family':'DejaVu Sans','text.color':'#193544',
                     'xtick.color':'#193544','ytick.color':'#193544','mathtext.fontset':'dejavusans'})
fig,ax=plt.subplots(figsize=(7.6,4.2))
fig.subplots_adjust(left=.12,bottom=.18,right=.95,top=.84)
q=list(range(3,11))
ax.set(xlim=(2.65,10.35),ylim=(.563,1.005),xticks=q,yticks=[2/3,.8,.9],yticklabels=['2/3','0.8','0.9'])
ax.tick_params(length=0,pad=7)
for sp in ax.spines.values():sp.set_visible(False)
ax.vlines(q,.574,.925,color='#ebeff1',lw=1,zorder=0)
ax.hlines([2/3,.8,.9],2.65,10.35,color='#dfe6e9',lw=1,zorder=0)
ax.scatter(q,[2/3]*len(q),s=255,marker='o',facecolors='white',edgecolors='#13776f',linewidths=2,zorder=3)
ax.scatter(q,[1-1/k for k in q],s=76,color='#943b18',zorder=4)
ax.text(6.5,.605,'all metrics',ha='center',va='center',color='#13776f')
ax.text(6.5,.956,'identical distance multisets',ha='center',color='#943b18')
ax.set_title(r'Scaled endpoint  $(q-1)\rho$',loc='left',fontsize=17,pad=10)
ax.text(10.27,.512,'$q$',ha='left',va='center')
fig.savefig('figure-1.pdf')
fig.savefig('figure-1.png',dpi=180)
