# Power-envelope bounds for convex position in spread-constrained point sets

Alexander Tolmachev, 1 January 2027 · v2 (first published 29 December 2026).
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

The second edition adds a sweep with slope updates and density replenishment proving the optimal planar exponent for every fixed intermediate spread exponent, resolving Valtr's 1992 conjecture and the planar case of Problem 13 of Antić et al. It gives an expected O(n log n) extraction algorithm and improves the lower bound for their γ-regular planar sets. We supply a uniform count for Valtr's original perturbed strip construction, distinguishing arbitrary sets and general position. The first edition's dimension-general estimates and extraction algorithm are retained. The optimal intermediate exponent in dimensions at least three, and the optimal bound for threshold-regular planar sets, remain open.

## Reading and checking

- The slope update is a shear followed by a band-dependent translation and refill. Verify that density stays at most one, and equals one on the encounter bands, counting each refill as a fresh trajectory.
- Count only consecutive short transitions before discarding their endpoints. The strict secant inequalities follow from the middle encounter's kick and the remaining horizontal gap.
- The upper construction is a refinement of Valtr's counting argument, not a new perturbation. Check against the cited full-grid Horton construction. The general-position estimate must retain its logarithmic term.
- The local threshold regularity bound need not be sharp. The main unconditional planar theorem requires no general position.
- The cap estimates and envelope bootstrap in later sections are those of v1, not part of the planar slope process.

## Reproduction

Use Python 3 with NumPy, Matplotlib and lxml, Pandoc, and Tectonic. For an offline build, set and export TECTONIC_BUNDLE to the absolute path of a populated local bundle and XDG_CACHE_HOME to the matching populated cache root. Run these commands in the source directory:

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Compilation uses --only-cached and --untrusted. Retain paper.aux for the native MathML reader and check its formulas and cross-references against the PDF. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/spread-convex-position-power-envelope-v2.pdf) · [HTML](../../reading/spread-convex-position-power-envelope-v2/index.html) · [Notes](../../notes/spread-convex-position-power-envelope/index.html)

First edition: [PDF](../../preprints/spread-convex-position-power-envelope.pdf) · [HTML](../../reading/spread-convex-position-power-envelope/index.html) · [Notes](../../notes/spread-convex-position-power-envelope-v1-history/index.html)
