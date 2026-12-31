# Saturation of convex geometric hypergraphs: disjoint polygons and pairs of triangles

Alexander Tolmachev, 31 December 2026 · v2.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

The article proves O'Neill and Spiro's eventual exact saturation conjecture for geometrically disjoint polygons with uniqueness, determines the leading constant for opposite-side triangles, and gives improved bounds for same-side triangles. Both alternatives in their Question 1 are answered negatively; the same-side constant exists and is computable, lies in (0.1095, 11/72], and remains unknown. The upper bound is sharp in the two-color length-threshold class specified in the paper.

All proofs are analytic. The schematic figure is illustrative, not a numerical certificate. To reproduce using Python, NumPy, Matplotlib, and a populated Tectonic bundle and cache:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Set TECTONIC_BUNDLE to an absolute path of a populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for cross-references. Byte identity depends on matching tools, fonts and cache.

The first edition remains available as [PDF](../../preprints/saturation-convex-geometric-hypergraphs.pdf), [HTML](../../reading/saturation-convex-geometric-hypergraphs/index.html), and [Notes](../../notes/saturation-convex-geometric-hypergraphs-v1-history/index.html).

## Online edition

[PDF (v2)](../../preprints/saturation-convex-geometric-hypergraphs-v2.pdf) · [HTML (v2)](../../reading/saturation-convex-geometric-hypergraphs-v2/index.html) · [Notes (v2)](../../notes/saturation-convex-geometric-hypergraphs/index.html)
