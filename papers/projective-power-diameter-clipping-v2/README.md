# A clipping transition in diameter partitions of powers of real projective space

Alexander Tolmachev, 31 December 2026 · v2.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[Reader](https://opencombgeo.github.io/reading/projective-power-diameter-clipping-v2/) · [PDF](https://opencombgeo.github.io/preprints/projective-power-diameter-clipping-v2.pdf) · [Overview and history](https://opencombgeo.github.io/notes/projective-power-diameter-clipping/) · [Source](https://opencombgeo.github.io/papers/projective-power-diameter-clipping-v2/)

## Reading and checking the argument

Sections 3–5 establish the sharp integral bound and the clipping transition for the sum of angular distances. Section 6 derives the partition rate and extends it to finite mixtures of dimensions at least two in positive limiting proportions (Corollary 10). Sections 7–8 give the small-diameter asymptotics of the gap between partition and ball-covering rates on powers of one projective space.

Version 1 gave the sum-metric formula for identical factors and the higher-power gap asymptotic. Besides the mixed sum-metric case, version 2 adds Section 9 (Theorem 14). Directed transport excludes splitting and asymmetry of tight intervals and yields the exact partition rate for each fixed finite exponent greater than one and all sufficiently small normalized diameters. No global formula for these exponents is asserted.

## Reproduction

The proofs are analytic. With Python, NumPy, Matplotlib, and a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Set TECTONIC_BUNDLE to an absolute path of the populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

The first edition remains available as [PDF](../../preprints/projective-power-diameter-clipping.pdf), [HTML](../../reading/projective-power-diameter-clipping/index.html), and [Notes](../../notes/projective-power-diameter-clipping-v1-history/index.html).
