# A Dimension-Uniform Packing Bound for Error-Resilient Space Partitions

Alexander Tolmachev, 31 December 2026.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

For a norm with unit ball $K$ of volume one, the separation attainable with $k$ colors differs from the packing upper bound $2(\Delta(K)k)^{1/d}$ by at most an absolute additive constant. Here $\Delta(K)$ is the translative packing density. In ordinary Euclidean distance the error for periodic colorings of the unit cubes is $O(\sqrt d)$, uniformly in the number of colors.

## Reading and checking the argument

- The fixed-dimensional leading term and the idea of periodic coloring have precedents. The uniform additive error, without a lattice optimality hypothesis, is the main point.
- Check the marginal law and Lipschitz bound of the random displacement field separately. In the multiscale argument each step freezes the earlier choices and bounds the flow discrepancy on every edge of a finite graph. Hall's theorem converts these estimates into a periodic coloring.
- Transfer between lattices uses a second matching, with a common period. The examples distinguish the need for an absolute additive term from the cost of prescribing the lattice.
- Figure 1 illustrates the assignment, not a proof in dimension two. Four translates of twice the square lattice are shown in four periods. The script checks separation two within each copy, a bijection to the sixteen cell centers and displacements below 0.62. Periodic repetition preserves these properties.

## Reproduction

The proofs are analytic. With Python, Matplotlib, and a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Set TECTONIC_BUNDLE to an absolute path of the populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

## Online edition

[PDF](../../preprints/many-color-partitions-packing-transfer.pdf) · [HTML](../../reading/many-color-partitions-packing-transfer/index.html) · [Notes](../../notes/many-color-partitions-packing-transfer/index.html)
