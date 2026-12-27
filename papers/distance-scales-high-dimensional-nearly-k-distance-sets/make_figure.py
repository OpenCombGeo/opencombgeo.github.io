from pathlib import Path
from datetime import datetime, timezone
from math import exp, log1p
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'text.color':'#193133','axes.labelcolor':'#193133','pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(6.55,2.50))
fig.subplots_adjust(left=.12,bottom=.24,right=.96,top=.96)
for H,color,sign in [(2,'#163e40','o'),(3,'#378278','s'),(4,'#596675','^')]:
    ks=list(range(H,65))
    yy=[exp(sum((k-j-1)*log1p(-1/(k-j)) for j in range(H-1))) for k in ks]
    ax.plot(ks,yy,c=color,lw=1.6,label=f'{H} scales')
    ax.scatter([ks[0]],[yy[0]],s=23,marker=sign,color=color,zorder=4)
    ax.axhline(exp(1-H),color=color,lw=.9,dashes=(3,3),alpha=.7)
ax.set_xscale('log',base=2)
ax.set_xticks([2,4,8,16,32,64],[2,4,8,16,32,64]);ax.set_xlim(1.86,69)
ax.set_ylim(0,.55);ax.set_yticks([0,.1,.2,.3,.4,.5])
ax.set_xlabel('Number of distance bands');ax.set_ylabel('Extremal fraction')
ax.spines[['top','right']].set_visible(False)
ax.tick_params(color='#8b9997',labelcolor='#193133')
ax.legend(loc='upper right',ncol=3,fontsize=8,frameon=False)
meta={'Title':'Cardinality fractions for two, three and four required scales','Author':'Alexander Tolmachev'}
fig.savefig(p/'figure-1.pdf',metadata=dict(meta,CreationDate=datetime(2026,12,27,tzinfo=timezone.utc)))
fig.savefig(p/'figure-1.png',dpi=180,metadata=meta)
