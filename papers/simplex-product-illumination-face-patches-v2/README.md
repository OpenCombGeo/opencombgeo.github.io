# Illumination of products of simplices with targets near face barycentres

Alexander Tolmachev, 1 January 2027, v2 ([first published 31 December 2026](../../preprints/simplex-product-illumination-face-patches.pdf)).

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/simplex-product-illumination-face-patches-v2.pdf) · [Read online](../../reading/simplex-product-illumination-face-patches-v2/index.html) · [Overview](../../notes/simplex-product-illumination-face-patches/index.html)

The first edition compares the number of illuminating directions with the normalized volume of a union of translates for projections near face barycentres. This revision adds a random assignment for finite projections that preserves barycentric probabilities and bounds the expected number of labels on every subfamily. Different simplex factors can meet different hypotheses, and one factor may be unrestricted. The integer comparison for arbitrary products remains open.

Goel’s [Theorem 1.6](https://hexagonmath.org/pdf/2612.12002v1) already gives the volume bound and equality criterion for finite boundary targets with at most one positive level per coordinate in every factor. Sections 5 and 6 give the new comparison for random labels. Section 8 distinguishes the hypotheses from Goel’s tests.

## Reproduction

Run from the article directory with Python 3.12, lxml, Pandoc 3.1.11.1 and Tectonic 0.17.0. Set TECTONIC_BUNDLE and XDG_CACHE_HOME to absolute paths for a populated local bundle and its cache.

    sh compile.sh
    python3 -B build_reader.py

The two figure files are included. To recreate them before compiling, use NumPy and Matplotlib 3.10.8 with DejaVu Sans and the original figure date:

    export MPLCONFIGDIR="$PWD/mpl-cache" SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
    python3 -B make_figure.py

Exact bytes depend on matching tools, fonts, bundle and cache. The proofs require no computational certificate.
