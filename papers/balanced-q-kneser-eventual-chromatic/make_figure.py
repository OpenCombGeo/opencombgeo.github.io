from pathlib import Path
import datetime, os
os.environ.setdefault('MPLCONFIGDIR', str(Path(__file__).parent/'mpl'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
p=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(8,2.4));ax.set_xlim(0,8);ax.set_ylim(0,2.4);ax.axis('off')
boxes=[(.08,1.34,2.03,.86,r'$q\geq 3$','Quotient peeling',None,'#eef4ef','#28796b'),(.08,.27,2.03,.86,r'$q=2$','Global hypercontractivity',None,'#ebf0f7','#355a7b'),(2.62,.56,2.33,1.35,'Positive-density pencil',r'$|\mathcal{F}\cap\mathcal{P}|\geq bM$','Complement covariance','#f5eede','#936927'),(5.47,.56,2.44,1.35,'Strong concentration',r'$|\mathcal{F}\setminus\mathcal{P}|\leq q^{O(k)}$','Exact HM and coloring','#eef4ef','#28796b')]
for x,y,w,h,t,u,v,fc,ec in boxes:
 ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.025,rounding_size=0.06',linewidth=1.2,facecolor=fc,edgecolor=ec))
 if v:
  ax.text(x+w/2,y+h*.76,t,ha='center',va='center',fontweight='bold',fontsize=8.7,color=ec)
  ax.text(x+w/2,y+h*.48,u,ha='center',va='center',fontsize=11,color='#222b32')
  ax.text(x+w/2,y+h*.20,v,ha='center',va='center',fontsize=9.0,color='#222b32')
 else:
  ax.text(x+w/2,y+h*.69,t,ha='center',va='center',fontweight='bold',fontsize=10,color=ec)
  ax.text(x+w/2,y+h*.29,u,ha='center',va='center',fontsize=8.4,color='#222b32')
for a,b in [((2.16,1.77),(2.57,1.52)),((2.16,.70),(2.57,.96)),((5.00,1.235),(5.42,1.235))]:
 ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=10,color='#677480',linewidth=1.0))
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
meta={'CreationDate':datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc),'ModDate':datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc)}
fig.savefig(p/'figure-1.pdf',metadata=meta);fig.savefig(p/'figure-1.png',dpi=180,metadata={'Title':'Balanced q-Kneser proof structure'})
