"""The induction from two to three letters, with two two-letter segments."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ink,teal,light,ochre='#203a54','#007672','#aec2ca','#b84e22'
fig,a=plt.subplots(figsize=(6.55,2.13))
a.set(xlim=(-2.22,8.65),ylim=(-.46,2.82))
a.axis('off')
W=['11','21','22']
U=['31','23']
levels=[[x+' '+y for x in A for y in B] for A,B in [(W,W),(U,W),(U,U)]]
def box(j,i,color):
    a.add_patch(plt.Rectangle((i-.438,2-j-.205),.876,.41,facecolor='white',ec=color,lw=1.35 if color!=light else .7,zorder=3))
    a.text(i,2-j,levels[j][i],ha='center',va='center',color=color if color!=light else ink,fontfamily='monospace',fontsize=8.5,zorder=4)
lines=[(0,1,4,1,teal),(1,4,5,3,ochre)]
for j,i,k,u,c in lines:
    for t in (i,k):
        a.plot([t,u],[2-j,1-j],color=c,lw=1.3,zorder=1)
for j,label in enumerate(['W × W','U × W','U × U']):
    a.text(-.74,2-j,label,ha='right',va='center',color=ink,fontsize=10)
    for i in range(len(levels[j])):box(j,i,light)
for j,i,k,u,c in lines:
    box(j,i,c);box(j,k,c);box(j+1,u,c)
a.text(-2.04,2.61,'W = (11, 21, 22)',color=ink,va='center',fontsize=10)
a.text(2.42,2.61,'U = (31, 23)',color=ink,va='center',fontsize=10)
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
for ext in ('pdf','png'):fig.savefig('figure-1.'+ext,dpi=220)
