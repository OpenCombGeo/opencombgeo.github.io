# The isodiametric inequality in Euclidean shells

Alexander Tolmachev, 2 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/isodiametric-inequality-euclidean-shells.pdf) · [Read online](../../reading/isodiametric-inequality-euclidean-shells/index.html) · [Overview](../../notes/isodiametric-inequality-euclidean-shells/index.html)

For a concentric Euclidean shell in dimension at least two, the theorem gives the maximum volume of a set of diameter at most two and classifies all maximizers. In the case $R-p<2<R+p$ for radii $0\le p<R$, intersect the shell with a unit ball centered at distance $\sqrt{(R^2+p^2)/2-1}$ from the origin. The resulting set is the unique compact maximizer up to rotation.

The result answers [Problem 5.1 of Doležal, Hladký, Kolář, Mitsis, Pelekis and Vlasák](https://arxiv.org/abs/1904.07498v2). A corollary treats radial densities that are nonincreasing functions of the absolute deviation of the squared radius from a fixed level. The proof does not depend on a computation.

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

[PDF](../../preprints/isodiametric-inequality-euclidean-shells.pdf) · [HTML](../../reading/isodiametric-inequality-euclidean-shells/index.html) · [Notes](../../notes/isodiametric-inequality-euclidean-shells/index.html)
