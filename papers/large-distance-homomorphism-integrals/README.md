# Homomorphism integrals of large-distance graphs in Euclidean space

Alexander Tolmachev, 2 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/large-distance-homomorphism-integrals.pdf) · [Read online](../../reading/large-distance-homomorphism-integrals/index.html) · [Overview](../../notes/large-distance-homomorphism-integrals/index.html)

For each fixed Euclidean dimension, the paper characterizes vectors of unnormalized graph homomorphism integrals of measurable sets of finite volume. Edges require distances strictly greater than two; nonedges impose no conditions. The edgeless pair records the square of the volume. This answers [Problem 5.2 of Doležal et al.](https://arxiv.org/abs/1904.07498v2).

Each stage tests finitely many coordinates. Exact realization requires a single increasing sequence of scales for localized pair counts across all stages. The characterization is not a finite decision algorithm. The order recovery argument on the line proves [Janson’s Conjecture 6.5](https://arxiv.org/abs/1104.1264). The proofs do not depend on computation.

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

[PDF](../../preprints/large-distance-homomorphism-integrals.pdf) · [HTML](../../reading/large-distance-homomorphism-integrals/index.html) · [Notes](../../notes/large-distance-homomorphism-integrals/index.html)
