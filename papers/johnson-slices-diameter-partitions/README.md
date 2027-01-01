# Sharp Laplace Bounds on Johnson Graphs and Diameter Partitions of Their Products

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Choose half of each block in a partitioned ground set. A lower bound on the number of common elements in any pair of choices is an upper bound on their exchange distance. Theorem 12 determines the logarithm of the largest such family and the logarithm of the minimum number of bounded-diameter parts up to logarithmic errors. The exchange costs may differ between blocks.

## Guide to the proof

- Theorem 2 compares a function evaluated at two independent points, not a single centered exponential moment. Section 2 uses the sorting and unsorting arguments of [Meng](https://hexagonmath.org/pdf/2612.02719v1). The induction compares inclusion odds under opposite tilts.
- Theorems 6 and 8 give the exact product inequality and transport profile. Theorem 9 compares separated families on arbitrary Johnson layers. Its error bound uses the earlier OpenCombGeo weighted counting estimate and a balance between opposite tilts.
- Theorem 12 uses blockwise complementation, which is why the diameter conclusion requires middle layers. The radius is half the diameter budget in the sum of exchange distances, not in the ambient Euclidean distance.
- Theorem 13 gives an explicit square-root loss for the cardinality estimate with integer budgets and unit costs. The order of that loss relative to the analytic upper bound is necessary. This does not give the exact finite optimum or settle the general complete intersection question of [Yao, Cao and Wang](https://arxiv.org/pdf/2608.02272v2).

Figure 1 shows all twenty triples of a six-element ground set, grouped by distance to one triple. The proof does not depend on computational search.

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

[PDF](../../preprints/johnson-slices-diameter-partitions.pdf) · [HTML](../../reading/johnson-slices-diameter-partitions/index.html) · [Notes](../../notes/johnson-slices-diameter-partitions/index.html)
