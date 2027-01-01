# Diameter partitions of products of two-distance spaces

Alexander Tolmachev · 1 January 2027 · v2 (first published 31 December 2026)

[PDF](../../preprints/diameter-partitions-two-distance-products-v2.pdf) · [Read online](../../reading/diameter-partitions-two-distance-products-v2/index.html) · [Overview and history](../../notes/diameter-partitions-two-distance-products/index.html) · [First edition](../../preprints/diameter-partitions-two-distance-products.pdf)

Three explicit choices of coordinate costs determine the diameter partition rate for balanced complete multipartite graph metrics, with no restriction relating side size and number of sides. This holds in mixed products with arbitrary positive weights, even when the estimate for two different families fails.

## Changes

Removes the relation between the number and size of the sides in balanced complete multipartite graph metrics. A stationary coupling for tilted measures supplies the missing branch. The other classes and the logarithmic error estimates are retained.

## Reproduction

Run in this source directory with Python 3, NumPy, Matplotlib, Pillow, lxml, Pandoc and Tectonic. The figure is supplied. To regenerate it, set SOURCE_DATE_EPOCH as below. Set TECTONIC_BUNDLE to an absolute path to the populated local bundle and XDG_CACHE_HOME to the matching cache.

    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

The second compilation resolves the references used in the reader. Keep paper.aux until the reader is built. The generated index.html uses the shared site assets and is served alongside reader.css and figure-1.png in the reading/diameter-partitions-two-distance-products-v2/ directory. The proof does not depend on a computational certificate.
