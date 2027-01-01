# Realization and stability of extremal diameter sets in three-space

Alexander Tolmachev, 1 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/extremal-diameter-sets-realization-stability.pdf) · [Read online](../../reading/extremal-diameter-sets-realization-stability/index.html) · [Overview](../../notes/extremal-diameter-sets-realization-stability/index.html)

An extremal set of diameter one in three-space has the most unit distances possible for its cardinality. This article proves Bogosel’s partition realization conjecture and shows how to follow the dual edges of the associated ball polytope through vertex collisions.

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

[PDF](../../preprints/extremal-diameter-sets-realization-stability.pdf) · [HTML](../../reading/extremal-diameter-sets-realization-stability/index.html) · [Notes](../../notes/extremal-diameter-sets-realization-stability/index.html)
