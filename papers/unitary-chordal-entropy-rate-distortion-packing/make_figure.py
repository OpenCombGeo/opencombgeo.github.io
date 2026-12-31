"""Illustrate the exact rate formulas; floating-point plot is not a proof."""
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
def J(D):
    D = np.asarray(D, dtype=float)
    return np.where(D < 1, .25-.5*np.log(D),
                    np.where(D <= 2, (1-D/2)**2, 0.0))

D = np.linspace(.035, 2, 1200)
s = 1-D/2
lower = J(D)
cap = J(2-2*np.sqrt(s))
hamming = J(D/4)
kissing = J(2-2*np.sqrt(1-D/4))
gauss = (1-D/2)**2

fig, ax = plt.subplots(1,2,figsize=(7.1,3.55))
ax[0].plot(D,lower,color="#146b89",lw=2.1,label=r"Exact $J(D)$")
ax[0].plot(D,gauss,color="#b75146",lw=1.6,ls="--",label="Gaussian exponent")
ax[0].fill_between(D,gauss,lower,where=(D<1),color="#f5d6cd",alpha=.72)
ax[0].axvline(1,color="#7b8791",ls=":",lw=.9)
ax[0].scatter([1],[.25],color="#146b89",zorder=4,s=14)
ax[0].set_title("Haar ball and covering exponent")
ax[0].set(xlim=(0,2.025),ylim=(0,2.05),xlabel=r"Squared distortion $D$",
          ylabel="Natural-logarithm rate")
ax[0].legend(frameon=False,fontsize=8,loc="upper right")

ax[1].plot(D,hamming,color="#888b8c",ls=":",lw=1.5,label="Ordinary Hamming")
ax[1].plot(D,kissing,color="#7e6a9c",ls="--",lw=1.5,label="Kissing Hamming")
ax[1].plot(D,cap,color="#b75146",lw=1.9,label="Cap restriction upper")
ax[1].plot(D,lower,color="#146b89",lw=2,label="Volume lower")
ax[1].fill_between(D,lower,cap,color="#c8e1e9",alpha=.7)
ax[1].set_title("Packing exponent bounds")
ax[1].set(xlim=(0,2.025),ylim=(0,3.25),xlabel=r"Squared separation $D$",
          ylabel="Natural-logarithm rate")
ax[1].legend(frameon=False,fontsize=7.6,loc="upper right")
for a in ax:
    a.set_xticks([0,.5,1,1.5,2])
    a.grid(axis="y", alpha=.19)
fig.subplots_adjust(left=.095,right=.985,bottom=.18,top=.89,wspace=.31)
fig.savefig(root/"figure-1.pdf", metadata={
    "Title": "Unitary chordal rate-distortion and packing exponents",
    "Author": "OpenCombGeo",
    "Creator": "OpenCombGeo reproducible illustration",
    "CreationDate": when, "ModDate": when})
fig.savefig(root/"figure-1.png", dpi=210, metadata={
    "Software": "OpenCombGeo",
    "Title": "Unitary chordal rate-distortion and packing exponents"})
plt.close(fig)
