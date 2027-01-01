# The Borsuk number and equality cases for the D-series Voronoi norms

Alexander Tolmachev · 1 January 2027 · v2 (first published 28 December 2026)  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/dn-voronoi-ambient-borsuk-v2.pdf) · [Reader](../../reading/dn-voronoi-ambient-borsuk-v2/index.html) · [Notes and history](../../notes/dn-voronoi-ambient-borsuk/index.html#history)

## The equality criterion

For the norm given by the sum of the two largest absolute coordinates, Theorem 3 determines the Borsuk number in every dimension from ten onwards. It is half the number of vertices of a coordinate cube. Equality for a bounded set of positive diameter is equivalent to its closure containing one parity class of the vertices of such a cube of the same diameter. The theorem also treats a wider family of norms, with parity chosen separately in each layer.

## Reproducing the article offline

Use a clean copy of this source directory with Python 3.12.16, NumPy 2.3.5, Matplotlib 3.10.8, lxml 6.1.1, Pandoc 3.1.11.1 and Tectonic 0.17.0. Set TECTONIC_BUNDLE to the absolute path of a local bundle directory and XDG_CACHE_HOME to the absolute path of a writable, populated local cache. The reference bundle’s SHA256SUM identifier is 58ac03e41c0503c923b56301bc93604fbda32391d9b240b1ea2b0e1019ee5995. Byte identity also depends on the system, fonts and cache.

    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

The supplied figure files can also be used directly, skipping the first Python command. Keep paper.aux from compilation: it supplies reader cross-references. The reader uses shared site assets for typography and navigation.

## Previous edition

[Borsuk bounds in the Voronoi norms of the D-series root lattices](../../preprints/dn-voronoi-ambient-borsuk.pdf) · [Original reader](../../reading/dn-voronoi-ambient-borsuk/index.html) · 28 December 2026
