# Diameter partitions of products of two-distance spaces

Alexander Tolmachev · 1 January 2027 · v3 (first published 31 December 2026)

[PDF](../../preprints/diameter-partitions-two-distance-products-v3.pdf) · [Read online](../../reading/diameter-partitions-two-distance-products-v3/index.html) · [Overview and history](../../notes/diameter-partitions-two-distance-products/index.html) · [Second edition](../../preprints/diameter-partitions-two-distance-products-v2.pdf) · [First edition](../../preprints/diameter-partitions-two-distance-products.pdf)

If the distance-two pairs in each factor form a disjoint union of complete multipartite graphs, explicit formulas determine both quantities up to factors polynomial in the number of coordinates and the largest alphabet size. The classes may have unequal sizes and the coordinate weights may be any positive real numbers.

## Changes

Extends the balanced case to multipartite blocks with unequal classes. An exact product inequality for arbitrary letter masses yields both diameter and covering estimates. For powers, this edition also gives rates for prescribed compositions and for the entropy of part labels under independent, identically distributed inputs.

## Reproduction

Run in this source directory with Python 3, NumPy, Matplotlib, Pillow, lxml, Pandoc and Tectonic. The figure is supplied. To regenerate it, set SOURCE_DATE_EPOCH as below. Set TECTONIC_BUNDLE to an absolute path to the populated local bundle and XDG_CACHE_HOME to the matching cache.

    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

The second compilation resolves the references used in the reader. Keep paper.aux until the reader is built. The generated index.html uses the shared site assets and is served alongside reader.css and figure-1.png in the reading/diameter-partitions-two-distance-products-v3/ directory. The proof does not depend on a computational certificate.
