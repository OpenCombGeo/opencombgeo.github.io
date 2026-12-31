# Full Packings of Plane Perfect Matchings

Alexander Tolmachev, 31 December 2026.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

For every even $n\ge2$, some set of $n$ points in general position admits $n-1$ edge-disjoint plane perfect matchings. Crossings between different matchings are allowed. The question concerns the best configuration, not a guarantee for every set.

## Reading and checking the argument

- Section 1 states the problem of Biniaz, Bose, Maheshwari and Smid and distinguishes the minimum chromatic number over drawings from the maximum.
- Section 2 realizes the classical cyclic schedule by a convex chain and an exterior point. Figure 1 uses the invertible affine map $(u,v)\mapsto(67u-3(v+49),v-6u)$ followed by independent positive axis scales. The figure script checks all 56 triple orientations, tangent separation, triangular containment, the seven perfect matchings, their planarity and coverage of all 28 edges by exact integer arithmetic before drawing three rounds.
- Section 3 counts polygon sides. For $n\ge4$ with one point removable to leave a convex configuration, a triangular hull is necessary and sufficient. The same count proves uniqueness and bounds the loss when spokes cross prescribed chords.
- Section 4 gives a hull parity condition and excludes mutually avoiding splits with both parts of size at least two. The general hull bound is $n/2+1$; the argument does not show that the hull must always be triangular.

## Reproduction

The proofs are analytic. With Python, NumPy, Matplotlib, and a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Set TECTONIC_BUNDLE to an absolute path of the populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

## Online edition

[PDF](../../preprints/full-packings-plane-perfect-matchings.pdf) · [HTML](../../reading/full-packings-plane-perfect-matchings/index.html) · [Notes](../../notes/full-packings-plane-perfect-matchings/index.html)
