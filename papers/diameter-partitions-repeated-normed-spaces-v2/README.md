# The volume exponent for diameter partitions of repeated normed spaces

Alexander Tolmachev · 1 January 2027 · v2

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/diameter-partitions-repeated-normed-spaces-v2.pdf) · [Read online](../../reading/diameter-partitions-repeated-normed-spaces-v2/index.html) · [Overview and history](../../notes/diameter-partitions-repeated-normed-spaces/index.html) · [First edition](../../preprints/diameter-partitions-repeated-normed-spaces.pdf)

At any fixed contraction strictly between zero and one, the volume exponent is sharp exactly for ℓ₁ sums of Euclidean spaces at power one and inner-product norms at power two. We give regularized formulas for full and partial coverage. For mixed ℓₛ blocks with both exponents finite and greater than one, except at outer power two with a Euclidean block, diameter cells are exponentially cheaper than translates. Diameter cells can cover all but an exponentially small fraction of the volume while exponentially more translates cover only an exponentially small fraction.

## Reproduction

Use Python 3, lxml, Pandoc, and Tectonic. For an offline build, set TECTONIC_BUNDLE to an absolute path of a populated local bundle and XDG_CACHE_HOME to the matching populated cache root. The figure is supplied; NumPy and Matplotlib are needed only to regenerate it. Run in the source directory:

    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    python3 -B build_reader.py

Retain paper.aux for the native MathML reader. Byte identity depends on matching tools, fonts, bundle and cache.
