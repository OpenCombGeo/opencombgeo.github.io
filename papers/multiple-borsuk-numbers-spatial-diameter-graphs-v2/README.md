# Multiple Borsuk Numbers and Dihedral Symmetry in Three Dimensions

Alexander Tolmachev · 1 January 2027 · v2 (first published 31 December 2026)

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/multiple-borsuk-numbers-spatial-diameter-graphs-v2.pdf) · [Read online](../../reading/multiple-borsuk-numbers-spatial-diameter-graphs-v2/index.html) · [Overview and history](../../notes/multiple-borsuk-numbers-spatial-diameter-graphs/index.html) · [First edition](../../preprints/multiple-borsuk-numbers-spatial-diameter-graphs.pdf)

The first edition answers Hujter and Lángi’s questions on the finite tetrahedron criterion and dihedral symmetry. This revision identifies the fractional Borsuk number of a bounded set of positive diameter in Euclidean three-space using finite induced subgraphs of the exact diameter graph of its closure. It gives sharp fractional bounds of 29/10 for triangle-free graphs and 49/19 for odd girth at least seven. The integral multiple-cover bounds concern finite sets.

## Verification

Download the [verification package](../../verification/multiple-borsuk-numbers-spatial-diameter-graphs-v2.zip) for the calculation with seven pseudolines. Extract it to an empty directory and use Python 3.10 or later to run `python3 -IB check.py` there. The 11 integer certificates cover 908 candidate sign sets. The final line should read `Verified: sharp maximum 49/19`. The finite check does not verify the geometric reduction.

## Reproduction

The figure is supplied. To regenerate it, run the optional figure command below with NumPy and Matplotlib. Use Python 3, lxml, Pandoc and Tectonic. For an offline build, set TECTONIC_BUNDLE to an absolute path to the populated local bundle and XDG_CACHE_HOME to the matching populated cache root. Run in the source directory:

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py  # optional
    sh compile.sh
    python3 -B build_reader.py

Retain paper.aux for the native MathML reader. Byte identity depends on matching tools, fonts, bundle and cache.
