# The parameter range of the dimensional matroidal Helly theorem

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Under the strengthened local hypothesis in Rao’s dimensional matroidal Helly problem, the requested conclusion fails exactly when the tolerance parameter and the rank threshold are both two and the Leray bound is at least two. The sharp replacement then uses two subsets. For the original hypothesis, the classification covers tolerance at most three; higher values remain only partly settled. The negative examples concern link-Leray dimensions, not affine dimensions of convex intersections. No computational certificate is required.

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

[PDF](../../preprints/dimensional-matroidal-helly-parameters.pdf) · [HTML](../../reading/dimensional-matroidal-helly-parameters/index.html) · [Notes](../../notes/dimensional-matroidal-helly-parameters/index.html)
