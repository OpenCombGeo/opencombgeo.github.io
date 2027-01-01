# Diameter partitions of powers of binary word alphabets

Alexander Tolmachev · 1 January 2027 · v2 (first published 31 December 2026)

[PDF](../../preprints/hamming-diameter-partitions-graph-capacity-v2.pdf) · [Read online](../../reading/hamming-diameter-partitions-graph-capacity-v2/index.html) · [Overview and history](../../notes/hamming-diameter-partitions-graph-capacity/index.html) · [First edition](../../preprints/hamming-diameter-partitions-graph-capacity.pdf)

Can every pair of factor types admit efficient diameter partitions while the triple needs functions involving all three types? Yes. The construction realizes any upward-closed family of groups of at least two types, even for arbitrarily long overlapping blocks with an exact fractional cover of the coordinates and a shared budget. The paper also relates diameter partitions of powers of a single alphabet to strong graph powers and Shannon capacity.

## Changes

Adds a theorem prescribing which groups of factor types require joint dependence, a weighted bound for mixed products and a sharp fiber exponent in the equidistant construction. The results on graph capacity and fixed lengths are retained.

## Reproduction

Run in this source directory with Python 3, NumPy, Matplotlib, Pillow, lxml, Pandoc and Tectonic. The figure is supplied. To regenerate it, set SOURCE_DATE_EPOCH as below. Set TECTONIC_BUNDLE to an absolute path to the populated local bundle and XDG_CACHE_HOME to the matching cache.

    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

The second compilation resolves the references used in the reader. Keep paper.aux until the reader is built. The generated index.html uses the shared site assets and is served alongside reader.css and figure-1.png in the reading/hamming-diameter-partitions-graph-capacity-v2/ directory. The proof does not depend on a computational certificate.
