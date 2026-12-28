from pathlib import Path
import datetime, os
os.environ.setdefault('MPLCONFIGDIR', str(Path(__file__).parent/'mpl'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
p=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(8,2.1)); ax.set_xlim(0,8);ax.set_ylim(0,2.1);ax.axis('off')
boxes=[(.13,.40,2.25,1.29,'Quotient incidence',r'$|\mathcal{A}|>H$',r'$|\mathcal{D}|\leq 2gN_Q/M$','#e5f1ef','#28796b'),(2.88,1.12,2.23,.77,'Sparse lifts',r'$\beta_Q\leq 2^{-r}$',None,'#e8eef5','#355a7b'),(2.88,.20,2.23,.77,'Dense lifts',r'$\dim(Q_1^\perp\cap Q_2^\perp)\geq2$',None,'#f5eede','#9b6b28'),(5.61,.40,2.25,1.29,'Terminal-layer saving',r'$2^{-j}K+O(2^{3j}U)$',r'combine both bounds','#e5f1ef','#28796b')]
for x,y,w,h,t,u,v,fc,ec in boxes:
 ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.025,rounding_size=0.06',linewidth=1.2,facecolor=fc,edgecolor=ec))
 if v:
  ax.text(x+w/2,y+h*.76,t,ha='center',va='center',fontweight='bold',fontsize=8.5,color=ec)
  ax.text(x+w/2,y+h*.48,u,ha='center',va='center',fontsize=10,color='#222b32')
  ax.text(x+w/2,y+h*.22,v,ha='center',va='center',fontsize=9,color='#222b32')
 else:
  ax.text(x+w/2,y+h*.68,t,ha='center',va='center',fontweight='bold',fontsize=8.5,color=ec)
  ax.text(x+w/2,y+h*.29,u,ha='center',va='center',fontsize=9.5,color='#222b32')
for a,b in [((2.41,1.16),(2.84,1.51)),((2.41,.94),(2.84,.59)),((5.15,1.51),(5.57,1.16)),((5.15,.59),(5.57,.94))]:
 ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=9,color='#677480',linewidth=1.0))
ax.text(.14,.08,r'$N_Q$: number of $k$-spaces in the quotient.',fontsize=7.8,color='#445461',va='center')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
meta={'CreationDate':datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc),'ModDate':datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc)}
fig.savefig(p/'figure-1.pdf',metadata=meta);fig.savefig(p/'figure-1.png',dpi=180,metadata={'Title':'Weighted quotient incidence and lift-density argument'})
