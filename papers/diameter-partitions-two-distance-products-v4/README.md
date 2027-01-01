# Diameter partitions of products of two-distance spaces

Alexander Tolmachev · 1 January 2027 · v4 (first published 31 December 2026)

[PDF](../../preprints/diameter-partitions-two-distance-products-v4.pdf) · [Read online](../../reading/diameter-partitions-two-distance-products-v4/index.html) · [Overview and history](../../notes/diameter-partitions-two-distance-products/index.html) · [Third edition](../../preprints/diameter-partitions-two-distance-products-v3.pdf) · [Second edition](../../preprints/diameter-partitions-two-distance-products-v2.pdf) · [First edition](../../preprints/diameter-partitions-two-distance-products.pdf)

How large can a set of bounded diameter be in a weighted product of two-distance spaces, and how many such sets are needed to partition the product? Explicit formulas determine both quantities up to factors polynomial in the number of coordinates and the largest alphabet size. Each factor may have its own graph of far pairs, distance ratio and positive weight.

## Changes

Removes the multipartite graph restriction and allows arbitrary ratios between the two distances. The product formula for exponential sums now separates any two-distance factor from an arbitrary symmetric cost.

## Reproduction

Run in this source directory with Python 3, NumPy, Matplotlib, Pillow, lxml, Pandoc and Tectonic. The figure is supplied. To regenerate it, set SOURCE_DATE_EPOCH as below. Set TECTONIC_BUNDLE to an absolute path to the populated local bundle and XDG_CACHE_HOME to the matching cache.

    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1
    python3 -B make_figure.py
    sh compile.sh
    python3 -B build_reader.py

The second compiler pass in compile.sh resolves the references used in the reader. Keep paper.aux until the reader is built. The generated index.html uses the shared site assets and is served alongside reader.css and figure-1.png in the reading/diameter-partitions-two-distance-products-v4/ directory. The proof does not depend on a computational certificate.
