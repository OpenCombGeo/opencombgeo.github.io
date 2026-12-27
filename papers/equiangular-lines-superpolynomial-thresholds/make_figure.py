from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
m=[1,4,9,16,25,36]
x=[2*i+2 for i in m]
y=[1/(2*math.factorial(i)-1) for i in m]
plt.rcParams.update({'font.size':11,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(figsize=(7.1,3.0),layout='constrained')
ax.scatter(x,y,c='#167d76',edgecolor='#1c3440',s=48,zorder=3)
for a,b,i in zip(x,y,m):
 ax.annotate(f'$m={i}$',(a,b),xytext=(5,4),textcoords='offset points',fontsize=9)
ax.set_yscale('log')
ax.set_xlabel(r'Dimension exponent $2m+2$')
ax.set_ylabel(r'Limit of $n/d-1$')
ax.grid(axis='y',which='major',alpha=.22)
ax.set_xlim(0,84)
ax.set_ylim(1e-43,6)
fig.savefig(p/'figure-1.pdf')
fig.savefig(p/'figure-1.png',dpi=180)
