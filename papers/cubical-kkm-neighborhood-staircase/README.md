# The Staircase and Exponential Rate of the Neighborhood KKM Problem on the Cube

Alexander Tolmachev, 31 December 2026.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

How many colors must one ball meet in a coloring of the unit cube in which opposite faces have disjoint palettes? For maximum-norm balls of radius $\varepsilon$, the answer is the grid optimum $F_d(m)$, where $m=\lfloor 1/(2\varepsilon)\rfloor+1$ for open balls and $m=\lceil 1/(2\varepsilon)\rceil$ for closed balls.

## Reading and checking the argument

- Sections 1 and 2 give the precise statements and the two meshes that prove the grid formula.
- Section 3 uses tournaments to attain $d+1$ colors per box in the worst case for $m\ge\lceil(d+1)/2\rceil$. The converse requires monotonicity and separation of Hamming weights.
- Section 4 counts levels and illustrates a repeated value. The figure script reads both displayed arrays, checks the boundary constraints at all 27 vertices and verifies the eight palettes and their sizes.
- Sections 5 and 6 give the incidence bound, the rectangle cover and a random threshold construction. For $m\ge2$ they give $(1+1/m)^d\le F_d(m)\le C m\log(m)(1+1/m)^d$. The lower bound on the cost of reading in order applies to triangular rules, not all labelings.
- Section 7 proves that the best uniform coefficient in $(1+c\varepsilon)^d$ is one for $0<\varepsilon\le1/2$. Over all positive radii the ranges coincide, and their size lies between $(2.63047-o(1))\sqrt{d/\log d}$ and $\lceil(d+1)/2\rceil$.
- Section 8 explains the exponential base by fractional covering. Section 9 asks, among other things, for the order of the number of levels and the unrestricted threshold for the minimum.

## Reproduction

The proofs are analytic. With Python, NumPy, Matplotlib, and a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Set TECTONIC_BUNDLE to an absolute path of the populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

## Online edition

[PDF](../../preprints/cubical-kkm-neighborhood-staircase.pdf) · [HTML](../../reading/cubical-kkm-neighborhood-staircase/index.html) · [Notes](../../notes/cubical-kkm-neighborhood-staircase/index.html)
