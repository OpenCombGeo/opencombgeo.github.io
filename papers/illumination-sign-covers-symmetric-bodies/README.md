# The largest illumination number of noncubical 1-symmetric bodies

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

For every real 1-symmetric noncubical body in dimension n ≥ 160, every vertex cover of the sign cube occurs as the sign set of an illuminating family, with antipodal pairs when the cover is antipodally invariant. The truncated cube attains the largest illumination number 2^(n−1) and the largest X-ray number, 2^(n−2) for even n and 2^(n−2) plus half the middle binomial coefficient of order n−1 for odd n. The argument uses a probabilistic sign assignment, supporting-normal comparisons, and Kleitman’s diametric theorem. No computational certificate is required.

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

[PDF](../../preprints/illumination-sign-covers-symmetric-bodies.pdf) · [HTML](../../reading/illumination-sign-covers-symmetric-bodies/index.html) · [Notes](../../notes/illumination-sign-covers-symmetric-bodies/index.html)
