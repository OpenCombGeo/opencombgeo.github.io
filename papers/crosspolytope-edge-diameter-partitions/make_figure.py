"""Draw the middle-layer coding example and square-root residual layers.
The figure is explanatory only; the proof does not depend on plotted data.
"""
from pathlib import Path
from datetime import datetime,timezone
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42,'mathtext.fontset':'dejavusans','axes.unicode_minus':False})
blue='#2b536e'; warm='#a94f32'; ink='#233746'; light='#d2e7ec'
fig,(a,b)=plt.subplots(1,2,figsize=(8.9,3.8),gridspec_kw={'width_ratios':[1.05,1],'wspace':.34})
# Middle layer S_i^+, S_i^- are complementary 2-subsets of four rows.
pos=[{1,2},{1,3},{1,4}]; neg=[{3,4},{2,4},{2,3}]
for j,(plus,minus) in enumerate(zip(pos,neg)):
    assert plus.isdisjoint(minus) and plus|minus==set(range(1,5))
    a.text(j,4.14,f'$e_{j+1}$',ha='center',va='center',fontsize=12,color=ink)
    for i in range(1,5):
        sign=i in plus; y=4-i
        rect=FancyBboxPatch((j-.38,y-.36),.76,.72,boxstyle='round,pad=0.035,rounding_size=0.10',facecolor=light if sign else '#f7e4dc',edgecolor='none')
        a.add_patch(rect);a.text(j,y,'+' if sign else '−',ha='center',va='center',fontweight='bold',fontsize=15,color=blue if sign else warm)
for i in range(1,5):a.text(-.58,4-i,f'Row {i}',ha='right',va='center',color=ink,fontsize=10)
a.text(1,-.60,'Three complementary pairs of 2-subsets',ha='center',va='top',color=ink,fontsize=9.6)
a.set(xlim=(-1.12,2.52),ylim=(-.90,4.49));a.axis('off');a.set_title('Four sign rows in dimension three',fontweight='semibold',color=ink,pad=7,fontsize=11)
# In the residual logarithm s=-log2(C*l), the recurrence halves s.
# Illustrate C=8, initial residual l=2^-128, stopping at l=1/16.
C=8;l=2.**-128;z=[-np.log2(C*l)]
while z[-1]>1:
    z.append(max(1.,z[-1]/2))
j=np.arange(len(z));b.plot(j,z,'o-',color=blue,lw=2,ms=5)
b.set_yscale('log',base=2);b.set_yticks([1,2,4,8,16,32,64,128],[str(i) for i in [1,2,4,8,16,32,64,128]])
b.set_xticks(j);b.set_xlim(-.35,j[-1]+.35);b.set_ylim(.85,150)
b.axhline(1,color=warm,ls='--',lw=1);b.annotate('Fixed finishing scale',xy=(j[-1],1),xytext=(j[-1]-.3,1.9),ha='right',color=warm,fontsize=9,arrowprops={'arrowstyle':'->','color':warm,'lw':.8})
b.grid(axis='y',alpha=.21);b.set_xlabel('Number of square-root steps',color=ink);b.set_ylabel(r'$-\log_2(C l_j)$',color=ink)
b.spines[['top','right']].set_visible(False);b.tick_params(colors=ink,labelsize=9);b.spines[['left','bottom']].set_color('#9eafb8')
b.set_title('Logarithmic residual halves per step',fontweight='semibold',color=ink,pad=7,fontsize=11)
fig.subplots_adjust(left=.04,right=.98,bottom=.15,top=.88)
stamp=datetime(2026,12,27,tzinfo=timezone.utc)
fig.savefig(p/'figure-1.pdf',metadata={'Title':'Middle-layer labels and square-root cap layers','Author':'OpenCombGeo','CreationDate':stamp,'ModDate':stamp},facecolor='white')
fig.savefig(p/'figure-1.png',dpi=180,facecolor='white')
