# Counting spatial diameter graphs near the minimum order for odd girth

Alexander Tolmachev, 31 December 2026.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

The article gives a uniform two-sided count for abstract unlabelled four-chromatic spatial diameter graphs, relative to the minimum-order count. Its pre-existing ingredients include the sharp odd-girth inequality of Esperet and Stehlík, the arrangement description of minimal projective quadrangulations by Hamanaka, Nakamoto and Suzuki, and Damásdi's characterization of spatial diameter graphs. The new estimate concerns the excess in order, not the exponential growth constant for the minimum-order graphs.

## Reading and checking the argument

- Section 2 identifies the inherited quadrangulation core and recovers the chamber map from an abstract graph.
- Section 3 encodes inverse contractions by forests and gaps in edge bundles, without recording the order of the contractions. The pseudoline zone theorem controls the quadratic degree sum.
- Sections 4 and 5 establish the upper and lower counts. The sphere in the symmetry argument is a topological double cover, not a geometric realization.
- The appendix contains a standalone Python verification of the six-line example. Copy its code verbatim into a Python interpreter; no third-party package is needed.

## Reproduction

The proofs are analytic. No solver or external data is required. With a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

The plot uses Matplotlib. The PDF uses the supplied journal style and cached Tectonic bundle. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

## Online edition

[PDF](../../preprints/spatial-diameter-graphs-odd-girth-enumeration.pdf) · [HTML](../../reading/spatial-diameter-graphs-odd-girth-enumeration/index.html) · [Notes](../../notes/spatial-diameter-graphs-odd-girth-enumeration/index.html)
