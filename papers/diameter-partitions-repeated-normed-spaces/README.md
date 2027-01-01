# The volume exponent for diameter partitions of repeated normed spaces

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

For any repeated normed block and finite power, sharpness of the volume exponent is equivalent to a fixed-scale convolution identity. In the sharp case polynomial overhead suffices for a full translative cover. For smooth norms, the volume exponent is sharp exactly for inner-product blocks at powers one and two. For polyhedral blocks in dimension at least two, it is sharp exactly for the first power of a block linearly isometric to ℓ₁. The proof combines conditional couplings with Fourier analysis, comparison of complex saddle expansions to all orders, and continuation of a real level density. The exact rates in the deficit regime and the classification at intermediate regularity remain open. No computational certificate is required.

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

[PDF](../../preprints/diameter-partitions-repeated-normed-spaces.pdf) · [HTML](../../reading/diameter-partitions-repeated-normed-spaces/index.html) · [Notes](../../notes/diameter-partitions-repeated-normed-spaces/index.html)
