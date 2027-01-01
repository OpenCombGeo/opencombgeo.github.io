# Homomorphism targets for spatial diameter graphs of large odd girth

Alexander Tolmachev, 1 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/homomorphism-targets-spatial-diameter-graphs.pdf) · [Read online](../../reading/homomorphism-targets-spatial-diameter-graphs/index.html) · [Overview](../../notes/homomorphism-targets-spatial-diameter-graphs/index.html)

A finite graph is a homomorphism target for all spatial diameter graphs of sufficiently large odd girth if and only if it receives a homomorphism from some layered cone over an odd cycle. The same classification holds when the only structural assumption on the source graph is that every two odd cycles meet. Recognizing such targets is undecidable even for connected four-chromatic graphs of bounded degree and large odd girth.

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

[PDF](../../preprints/homomorphism-targets-spatial-diameter-graphs.pdf) · [HTML](../../reading/homomorphism-targets-spatial-diameter-graphs/index.html) · [Notes](../../notes/homomorphism-targets-spatial-diameter-graphs/index.html)
