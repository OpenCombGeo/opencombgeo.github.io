from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib import rcParams
rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(7.1,1.96));ax.set_xlim(-2.0,5.1);ax.set_ylim(-.86,2.2);ax.axis('off')
ax.text(-1.77,1.96,'Field argument',ha='left',va='center',color='#374448',fontsize=9)
for j in range(5): ax.text(j+.43,1.96,str(j),ha='center',va='center',fontsize=9,color='#374448')
for row,(y,label,vals) in enumerate([(1.22,'Word P',[0,0,2,1,2]),(.46,'Word Q',[0]*5)]):
 ax.text(-1.77,y,label,ha='left',va='center',weight='medium')
 for j,val in enumerate(vals):
  same=j<2
  ax.add_patch(FancyBboxPatch((j+.03,y-.25),.8,.5,boxstyle='round,pad=0.01,rounding_size=0.07',lw=1,facecolor='#e7e9e9' if same else '#d3e8e4',edgecolor='#aab1b2' if same else '#468277'))
  ax.text(j+.43,y,str(val),ha='center',va='center',weight='semibold',color='#253235')
for a,b,tag,col in [(0,1,'two agreements','#667579'),(2,4,'three differences','#306f64')]:
 ax.plot([a+.06,b+.80],[-.04,-.04],color=col,lw=1.2)
 ax.text((a+b)/2+.43,-.35,tag,ha='center',va='center',color=col,fontsize=9)
ax.text(-1.77,-.35,r'$P(a)=a(a-1),\quad Q(a)=0$',ha='left',va='center',fontsize=8)
fig.subplots_adjust(left=.015,right=.995,top=.985,bottom=.01)
p=Path(__file__).resolve().parent
fig.savefig(p/'figure-1.pdf',metadata={'Title':'Agreements of two evaluation words','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180)
