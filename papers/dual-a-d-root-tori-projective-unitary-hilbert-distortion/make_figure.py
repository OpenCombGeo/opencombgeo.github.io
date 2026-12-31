"""Illustration of the exact analytic inequality and distortion formula; not a numerical proof."""
from pathlib import Path
import math
import os
import datetime
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
epoch = int(os.environ.get("SOURCE_DATE_EPOCH", "1798675200"))
when = datetime.datetime.fromtimestamp(epoch, datetime.timezone.utc)
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.labelsize": 9,
    "axes.titlesize": 10,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})
# One arbitrary five-angle illustration, no role in the analytic proof.
angles = np.array([-2.4, -1.1, 0.2, 0.8, 2.4])
n = len(angles)
def wrap(t):
    return (t+math.pi)%(2*math.pi)-math.pi
def F(t):
    return np.mean(wrap(angles[:,None] - np.atleast_1d(t)[None,:])**2, axis=0)
mu0 = float(angles.mean())
step = 2*math.pi/n
# Candidate grid of intrinsic means (old circular mean formula).
grid = mu0 + step*np.arange(n)
m = float(min(F(grid)))
t = np.linspace(-math.pi, math.pi, 1601)
B = ((t-mu0+step/2)%step-step/2)**2
excess = F(t)-m
assert np.min(excess-B)>-1e-10
fig, ax = plt.subplots(1,2,figsize=(7.1,3.25))
ax[0].plot(t,excess,color="#1d7891",lw=1.6,label=r"$F-m$")
ax[0].plot(t,B,color="#a34949",lw=1.5,label=r"$B$")
ax[0].fill_between(t,B,excess,color="#c5e0ed",alpha=.85,label=r"$F-m-B$")
ax[0].set(xlim=(-math.pi,math.pi),xlabel=r"Angle $t$",
          ylabel="Squared angular distance",title="Circular grid subtraction")
ax[0].set_xticks([-math.pi,-math.pi/2,0,math.pi/2,math.pi],
                 [r"$-\pi$",r"$-\pi/2$","0",r"$\pi/2$",r"$\pi$"])
ax[0].set_ylim(bottom=0)
ax[0].legend(loc="upper left",frameon=False,fontsize=8)
ns=np.arange(2,25)
dn=math.pi/math.sqrt(3)*np.sqrt(1-1/ns**2)
dD=math.pi*np.sqrt(np.where(ns%2==0,(ns-1)/(2*ns),(2*ns-1)/(4*(ns+1))))
ax[1].plot(ns,dn,marker="o",ms=3,color="#1d7891",lw=1.6,
           label=r"$A_{n-1}^*,\ \mathrm{PU}(n)$")
ax[1].plot(ns,dD,marker="s",ms=3,color="#a34949",lw=1.6,label=r"$D_n^*$")
ax[1].axhline(math.pi/math.sqrt(3),color="#1d7891",ls="--",lw=.75,alpha=.75)
ax[1].axhline(math.pi/math.sqrt(2),color="#a34949",ls="--",lw=.75,alpha=.75)
ax[1].set(xlim=(1.5,24.5),ylim=(1.52,2.25),xlabel=r"Parameter $n$",
          ylabel="Least Hilbert distortion",title="Exact distortion values")
ax[1].set_xticks([2,4,8,12,16,20,24])
ax[1].legend(frameon=False,loc="lower right",fontsize=8)
for a in ax: a.grid(axis="y", alpha=.20)
fig.subplots_adjust(left=.095,right=.985,bottom=.20,top=.90,wspace=.37)
fig.savefig(root/"figure-1.pdf", metadata={
    "Title": "Sharp circular comparison and intrinsic Hilbert distortion",
    "Author": "OpenCombGeo",
    "Creator": "OpenCombGeo reproducible illustration",
    "CreationDate": when, "ModDate": when})
fig.savefig(root/"figure-1.png", dpi=210,
            metadata={"Software": "OpenCombGeo",
                      "Title": "Sharp circular comparison and intrinsic Hilbert distortion"})
plt.close(fig)
