import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
fig,axes=plt.subplots(1,2,figsize=(6.8,2.4))
# Same four side lengths 2,sqrt(5), 2,sqrt(5); alternate realizations achieved by flexing quadrilateral.
# Parallelograms have sides 2 and sqrt(5); their angles give different diagonal radii.
for ax,theta,col,prime in zip(axes,[1.12,2.02],['#213754','#006e71'],['',"'"]):
 a=np.array([0.,0.]); y=np.array([2.,0.]); z=np.sqrt(5)*np.array([np.cos(theta),np.sin(theta)]); w=y+z
 pts=np.array([a,y,w,z,a])
 ax.plot(pts[:,0],pts[:,1],lw=1.6,color=col)
 ax.plot([a[0],w[0]],[a[1],w[1]],linestyle=(0,(4,3)),color='#ac421b',lw=1.3)
 ax.scatter(pts[:-1,0],pts[:-1,1],color=col,s=22,zorder=3)
 for name,pt,off in zip(['x','y','w','z'],[a,y,w,z],[(-8,-14),(5,-13),(6,3),(-9,6)]):
  ax.annotate('$'+name+(prime if name!='x' else '')+'$',pt,xytext=off,textcoords='offset points',fontsize=12,color=col)
 ax.set_aspect('equal'); ax.axis('off');ax.set_xlim(-1.4,3.8);ax.set_ylim(-.35,2.55)
fig.subplots_adjust(left=.01,right=.99,top=.96,bottom=.02,wspace=.04)
for ext in ('pdf','png'):fig.savefig('figure-1.'+ext,dpi=190)
