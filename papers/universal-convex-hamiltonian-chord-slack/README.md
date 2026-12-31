# Sharp edge bounds for universal convex geometric graphs with Hamiltonian guests

Alexander Tolmachev, 31 December 2026.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

The article establishes the quadratic order for convex spanning hosts universal for outerplanar graphs, even for a restricted subcubic family, and a sharp chord-count and vertex-slack law in the stated ranges.

## Reading and checking the argument
- Section 2 states the ranges and the extreme matching exception.
- Section 3 constructs upper bounds from cyclic universal sets and auxiliary jump edges.
- Section 4 derives a modulus estimate for logarithmic edge density, constructs nested random tests and counts possible embedding records.
- Section 5 establishes the full stated ranges and corollaries. The schematic figure is illustrative, not a certificate.

## Reproduction
The proofs are analytic; no solver or external data is required. With Python, NumPy, Matplotlib, and a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Set TECTONIC_BUNDLE to the absolute path of the populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

## Online edition

[PDF](../../preprints/universal-convex-hamiltonian-chord-slack.pdf) · [HTML](../../reading/universal-convex-hamiltonian-chord-slack/index.html) · [Notes](../../notes/universal-convex-hamiltonian-chord-slack/index.html)
