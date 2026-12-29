import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import numpy as np
import datetime
x=np.array([0,5,11,14,18,22,26,29,35,40])/40
a=np.array([29,26,22,18,14,11,5,0,0,0])/40
b=np.array([40,40,40,35,29,26,22,18,14,11])/40
colors=['#e6f0fa','#fce9b8','#d5eddf']
fig,axs=plt.subplots(1,2,figsize=(8.8,4.0),gridspec_kw={'wspace':.31})
ax=axs[0]
ax.fill_between(x,0,a,color=colors[0]);ax.fill_between(x,a,b,color=colors[1]);ax.fill_between(x,b,1,color=colors[2])
ax.plot(x,a,color='#426d9e',lw=2);ax.plot(x,b,color='#287354',lw=2)
ax.set(xlim=(0,1),ylim=(0,1),xlabel='row coordinate  $x$',ylabel='column coordinate  $y$',aspect='equal')
ax.set_xticks([0,.25,.5,.75,1]);ax.set_yticks([0,.25,.5,.75,1]);ax.set_title('(a) Sharp limiting profile',fontsize=12,pad=12)
ax.text(.15,.16,'0',fontsize=17,color='#315883',ha='center');ax.text(.49,.49,'1',fontsize=17,color='#79541e',ha='center');ax.text(.84,.84,'2',fontsize=17,color='#287354',ha='center')
ax.annotate('$a_*(x)$',xy=(.35,.45),xytext=(.05,.40),arrowprops={'arrowstyle':'->','color':'#426d9e'},color='#315883',fontsize=11)
ax.annotate('$b_*(x)$',xy=(.65,.55),xytext=(.72,.72),arrowprops={'arrowstyle':'->','color':'#287354'},color='#287354',fontsize=11)
z=np.array([[0,0,0,0,1],[0,0,0,1,1],[0,0,1,1,2],[0,1,1,2,2],[1,1,2,2,2]])
ax=axs[1];ax.imshow(z,cmap=ListedColormap(colors),vmin=0,vmax=2)
for i in range(5):
 for j in range(5):ax.text(j,i,str(z[i,j]),ha='center',va='center',fontsize=15,color=['#315883','#79541e','#287354'][z[i,j]])
ax.set_xticks(range(5),range(1,6));ax.set_yticks(range(5),range(1,6));ax.set_xticks(np.arange(-.5,5,.99999999),minor=True);ax.set_yticks(np.arange(-.5,5,.99999999),minor=True);ax.grid(which='minor',color='white',linewidth=2);ax.tick_params(which='minor',bottom=False,left=False)
ax.set(xlabel='lower-chain index  $j$',ylabel='upper-chain index  $i$',title='(b) Optimal 5 × 5 grid')
fig.subplots_adjust(left=.095,right=.98,bottom=.15,top=.89)
fig.savefig('figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':datetime.datetime(2026,12,29,tzinfo=datetime.timezone.utc),'ModDate':datetime.datetime(2026,12,29,tzinfo=datetime.timezone.utc)})
fig.savefig('figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
