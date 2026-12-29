from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'font.family':'DejaVu Sans'})
q=np.linspace(2,12,600)
a=1-1/q
fig,ax=plt.subplots(figsize=(6.1,2.4),layout='constrained')
ax.fill_between(q,a,1,color='#dceee0',alpha=.9)
ax.fill_between(q,0.12,a,color='#f4e5cf',alpha=.9)
ax.plot(q,a,lw=2.2,color='#a35d1e')
ax.plot([2],[.5],'o',color='#a35d1e',ms=4)
ax.text(2.2,.92,'Collinearity',fontsize=10,color='#28583e')
ax.text(6.7,.45,'Counterexamples',fontsize=10,color='#894b17',ha='center')
ax.annotate(r'$\alpha=1-1/q$',xy=(4,.75),xytext=(4.5,.57),arrowprops={'arrowstyle':'-','color':'#555555'},color='#333333')
ax.set(xlim=(2,12),ylim=(.12,1.02),xlabel=r'Support exponent $q$',ylabel=r'Hölder exponent $\alpha$',xticks=[2,4,6,8,10,12],yticks=[.25,.5,.75,1])
ax.grid(alpha=.14)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
