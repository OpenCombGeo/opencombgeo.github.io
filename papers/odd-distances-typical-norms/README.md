# Odd distances in typical normed spaces

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

For a typical norm in every dimension d ≥ 2, the ordinary and fractional chromatic numbers of the positive odd-distance graph both equal 2^d. This attains the upper bound of Alon, Bucić and Sauermann. The proof uses a countable sparse lattice construction, translation-invariant independent sets, arithmetic separation of vertical Fourier modes, and successive projection onto Host–Kra factors of decreasing order. The exact clique number is 2d; the paper also characterizes the finite induced subgraphs. The finite 56-vertex example has fractional chromatic number 19/3 by an explicit orbit-averaged coloring and matching clique-weight lower bound. No computational certificate is required.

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

[PDF](../../preprints/odd-distances-typical-norms.pdf) · [HTML](../../reading/odd-distances-typical-norms/index.html) · [Notes](../../notes/odd-distances-typical-norms/index.html)
