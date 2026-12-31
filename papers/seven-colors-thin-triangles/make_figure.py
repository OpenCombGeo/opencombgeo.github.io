"""Exact stripe labels at t=1/10. Heights are plotted horizontally."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42,'font.size':12})
fig,ax=plt.subplots(figsize=(8.8,2.2))
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
ax.set(xlim=(-.55,20.55),ylim=(-.95,3.55)); ax.axis('off')
navy='#183348'
palette=['#224761','#487360','#bc4923','#724483','#14687d','#75572c']
for j in range(4):
    ax.add_patch(Rectangle((j*5+.02,2.45),4.96,.97,fc='#e9eff3'))
    ax.text(j*5+2.5,2.93,'{'+', '.join(map(str,range(j,j+3)))+'}',ha='center',va='center',color=navy)
for q in range(20):
    j=q//5
    k=j+(q-j)%3
    assert j<=k<=j+2 and (k-q)%3==0
    ax.add_patch(Rectangle((q+.01,1.22),.98,1.16,fc=palette[k]))
    ax.text(q+.5,1.8,str(k),ha='center',va='center',color='white',weight='bold')
for q in range(0,21,5):
    ax.plot([q,q],[.97,1.19],c=navy,lw=1)
    ax.text(q,.55,['0','1/4','1/2','3/4','1'][q//5],ha='center',va='center',color=navy)
ax.plot([0,0,15,15],[-.05,-.3,-.3,-.05],color=palette[2],lw=1.5)
ax.text(7.5,-.65,'possible heights for label 2',ha='center',va='center',color=palette[2],fontsize=10)
fig.savefig('figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=180)
