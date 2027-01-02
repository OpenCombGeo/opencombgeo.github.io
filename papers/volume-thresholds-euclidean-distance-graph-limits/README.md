# Volume thresholds for Euclidean distance graph limits in high dimension

Alexander Tolmachev, 2 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/volume-thresholds-euclidean-distance-graph-limits.pdf) · [Read online](../../reading/volume-thresholds-euclidean-distance-graph-limits/index.html) · [Overview](../../notes/volume-thresholds-euclidean-distance-graph-limits/index.html)

Join independent uniform points of a measurable set in Euclidean space when their distance is at most two. Let $t_d$ be the natural logarithm of the ratio of the prescribed volume to that of a ball of radius $\sqrt{2}$ in dimension $d$, divided by $\sqrt{d}$. As the dimension tends to infinity, every graphon occurs if $t_d$ tends to negative infinity, and only the zero graphon occurs if it tends to positive infinity.

For a finite limit $t$, the attainable graphons are precisely those bounded almost everywhere by $\Phi(-2t)$ for which the pointwise kernels $\exp(4\Phi^{-1}(W)/k)$ are positive semidefinite for every positive integer $k$. Here $\Phi$ is the standard normal distribution function, and a zero graphon value gives a zero kernel value. The graph limit also determines the joint limiting distribution of the rescaled squared distances for every fixed sample size.

This concerns normalized probabilities as dimension grows, not the fixed-dimensional measures in [Problem 5.2 of Doležal, Hladký, Kolář, Mitsis, Pelekis and Vlasák](https://arxiv.org/abs/1904.07498v2). The proof does not depend on a computation.

## Reproduction

Use Python 3 with NumPy, Matplotlib, Pillow and lxml, Pandoc, and Tectonic. For an offline build, set and export TECTONIC_BUNDLE to the absolute path of a populated local bundle and XDG_CACHE_HOME to the matching populated cache root. Run these commands in the source directory:

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Compilation uses --only-cached and --untrusted. Retain paper.aux for the native MathML reader and check its formulas and cross-references against the PDF. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/volume-thresholds-euclidean-distance-graph-limits.pdf) · [HTML](../../reading/volume-thresholds-euclidean-distance-graph-limits/index.html) · [Notes](../../notes/volume-thresholds-euclidean-distance-graph-limits/index.html)
