# Quantitative Bounds for the Motzkin–Schmidt Strip Problem

Alexander Tolmachev, 31 December 2026.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

For any $N$ points in the unit square, some strip of width $O(1/(N\log^* N))$ contains three points. For a set with bounded normalized Riesz s-energy for fixed 1 < s < 2, we obtain a strip containing three points of width O(N^{-1}(log log N/log N)^{1/3}). A positive fraction satisfying the energy condition suffices. Central projection gives the corresponding triple-overlap result for narrow spherical zones.

## Reading and checking the argument

- The qualitative Motzkin–Schmidt conjecture has a prior proof by Speciel. Ercan's Proposition 7.9 and Section 8 are essential antecedents for the finite saturation estimate and the change-of-windows argument; we adapt this method quantitatively.
- For arbitrary sets check the two charging estimates, the choice of a velocity scale, and the rank argument controlling the multiplicity of the selected windows.
- Under the energy assumption check the projection variance using the inverse Jacobian and the cutoff bias. The energy assumption justifies deletion of close points and bounding the microscopic contribution of velocity gaps.
- Transport each qualifying pair separately and weight by the squared long-window density. The argument counts pairs, not the measure of the union of parameter sets.
- The figure illustrates the linear relation between points and trajectories, not an extremal example or a numerical certificate.
- Only the faster rate requires energy regularity. Triple overlap does not establish divergent multiplicity.

## Reproduction

The proofs are analytic. With Python, NumPy, Matplotlib, and a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Set TECTONIC_BUNDLE to an absolute path of the populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

## Online edition

[PDF](../../preprints/motzkin-schmidt-quantitative-strips.pdf) · [HTML](../../reading/motzkin-schmidt-quantitative-strips/index.html) · [Notes](../../notes/motzkin-schmidt-quantitative-strips/index.html)
