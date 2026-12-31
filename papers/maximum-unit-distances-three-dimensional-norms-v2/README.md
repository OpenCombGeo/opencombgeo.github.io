# The maximum number of unit distances in three-dimensional normed spaces

Alexander Tolmachev, 31 December 2026 · v2.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

The article answers the Brass conjecture in dimension three for sufficiently large sets, uniformly over norms. It proves an exact unit-distance formula and an eventual classification for ordinary antipodal-pair extremizers. The exact numerical antipodal maxima and family thresholds are due to Ziegler and are not claimed as new.

## Reading and checking the argument

- Section 2 uses finite product Ramsey and dual-plane interpolation to select whole-set antipodal segments, then extracts four collinear classes.
- Section 3 converts a dense unit-distance graph into an antipodal core and uses support-function constraints and minimum degree to eliminate points off its lines.
- Section 4 controls internal unit pairs and removes the degree assumption; the paired-height maximum-norm construction attains the upper bound.
- Sections 5 and 6 give the geometric tools and prove the ordinary antipodal classification for every n ≥ 60000. This threshold does not apply to the unit-distance theorem.
- Section 7 proves that in vertex position the ordinary antipodal maximum is n²/3 + Θ(n). The leading term and the eventual classification appeared in the first edition. The new upper bound leaves the coefficient of the linear term open.

The figure illustrates two core arrangements rather than specifying any numerical certificate.

## Reproduction

The proofs are analytic. With Python, NumPy, Matplotlib, and a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Set TECTONIC_BUNDLE to an absolute path of the populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

## Online edition

[PDF](../../preprints/maximum-unit-distances-three-dimensional-norms-v2.pdf) · [HTML](../../reading/maximum-unit-distances-three-dimensional-norms-v2/index.html) · [Notes](../../notes/maximum-unit-distances-three-dimensional-norms/index.html)
