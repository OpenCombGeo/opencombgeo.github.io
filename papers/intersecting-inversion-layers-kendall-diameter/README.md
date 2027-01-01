# Intersecting inversion layers and the diameter problem for Kendall distance

Alexander Tolmachev, 1 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/intersecting-inversion-layers-kendall-diameter.pdf) · [Read online](../../reading/intersecting-inversion-layers-kendall-diameter/index.html) · [Overview](../../notes/intersecting-inversion-layers-kendall-diameter/index.html)

Fix 1 ≤ k ≤ n/32. Among permutations of n + 1 letters with exactly k inversions, the largest families in which every pair shares an inversion consist of all members of the layer reversing a fixed pair of consecutive values. For n ≥ 32(r + 1) and r ≥ 1, the largest families of diameter at most 2r are exactly the balls of radius r. For diameter at most 2r + 1 they are unions of two such balls with adjacent centers. Here Kendall distance counts adjacent swaps. The rank conditions are sufficient, not claimed sharp.

## Reproduction

Use Python 3 with NumPy, Matplotlib, Pillow and lxml, Pandoc, and Tectonic. For an offline build, set and export TECTONIC_BUNDLE to the absolute path of a populated local bundle and XDG_CACHE_HOME to the matching populated cache root. Run these commands in the source directory:

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Compilation uses --only-cached and --untrusted. Retain paper.aux for the native MathML reader and check its formulas and cross-references against the PDF. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/intersecting-inversion-layers-kendall-diameter.pdf) · [HTML](../../reading/intersecting-inversion-layers-kendall-diameter/index.html) · [Notes](../../notes/intersecting-inversion-layers-kendall-diameter/index.html)
