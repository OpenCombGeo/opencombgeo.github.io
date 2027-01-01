# Hyper-Ramsey sets from perpendicular homothetic layers

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Every isosceles trapezoid is hyper-Ramsey. More generally, taking arbitrary signed homothetic copies of a configuration with Gaussian witnesses in parallel subspaces preserves that witness property if their circumcenters are affinely independent in the perpendicular subspace. This gives simplex frusta and their iterated extensions, including right pyramids. The proof is analytical; no computational certificate is required.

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

[PDF](../../preprints/hyper-ramsey-homothetic-layers.pdf) · [HTML](../../reading/hyper-ramsey-homothetic-layers/index.html) · [Notes](../../notes/hyper-ramsey-homothetic-layers/index.html)
