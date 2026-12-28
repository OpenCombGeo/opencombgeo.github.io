"""Reproducible schematic of the local signed-axis witnesses."""
import os
os.environ.setdefault("SOURCE_DATE_EPOCH","1798416000")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle
import numpy as np
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,"pdf.fonttype":42})
fig,axs=plt.subplots(1,2,figsize=(7.1,2.4),gridspec_kw={"width_ratios":[1,1.35]})
blue="#3e768e"; teal="#197c7d"; red="#b4483a"; gray="#4b5560"
ax=axs[0]
ax.add_patch(Rectangle((-1,-1),2,2,facecolor="#edf5f5",edgecolor=gray,lw=1.2))
c=np.array([0.,0.]); ax.scatter(*c,c="#20252a",s=13,zorder=4)
for v in [np.array([.56,0]),np.array([-.56,0]),np.array([0,.56]),np.array([0,-.56])]:
 ax.plot([0,v[0]],[0,v[1]],color=red,lw=1.6,zorder=3); ax.scatter(*v,c=red,s=22,zorder=5)
ax.text(.09,.12,"c");ax.set_xlim(-1.18,1.18);ax.set_ylim(-1.18,1.18);ax.set_aspect('equal');ax.axis('off');ax.set_title("Four directions")
ax=axs[1]
# A book of three unit rectangles incident to a common edge.
a=np.array([-1.,0.]);b=np.array([1.,0.]);c=(a+b)/2
vecs=[np.array([-.55,.66]),np.array([.36,.98]),np.array([.05,-.82])]
for i,v in enumerate(vecs):
 ax.add_patch(Polygon([a,b,b+v,a+v],closed=True,facecolor=["#e6f4f4","#eaf0f6","#f9f0e2"][i],edgecolor=gray,lw=1.0,alpha=.88))
ax.plot([a[0],b[0]],[a[1],b[1]],color=gray,lw=1.6,zorder=3)
for v in [np.array([-.52,0]),np.array([.52,0])]+[.57*v for v in vecs]:
 ax.plot([0,v[0]],[0,v[1]],color=red,lw=1.7,zorder=4); ax.scatter(*v,c=red,s=22,zorder=5)
ax.scatter(*c,c="#20252a",s=13,zorder=6)
ax.text(-.16,-.15,"c");ax.text(-1.05,-.12,"u",ha="right");ax.text(1.05,-.12,"v",ha="left")
ax.set_xlim(-1.8,1.8);ax.set_ylim(-1.10,1.22);ax.set_aspect('equal');ax.axis('off');ax.set_title("Five directions")
fig.tight_layout(pad=.5)
fig.savefig("figure-1.pdf",metadata={"Creator":"OpenCombGeo schematic"})
fig.savefig("figure-1.png",dpi=180,metadata={"Software":"Matplotlib"})
