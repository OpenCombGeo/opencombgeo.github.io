# Sparse approximation thresholds for diameter partitions and entropy numbers

Alexander Tolmachev · 1 January 2027 · v2 (first published 28 December 2026)

[PDF](../../preprints/sparse-approximation-diameter-entropy-staircases-v2.pdf) · [Read online](../../reading/sparse-approximation-diameter-entropy-staircases-v2/index.html) · [Overview and history](../../notes/sparse-approximation-diameter-entropy-staircases/index.html) · [First edition](../../preprints/sparse-approximation-diameter-entropy-staircases.pdf)

The first edition gives exact sparse-approximation thresholds for positive diameter covers and ordinary entropy. This revision determines the sharp leading constants in the intermediate range, and gives additive asymptotics in every signed and nonnegative regime when the sparse scale grows faster than the logarithm of the dimension.

## Changes

Adds exact intermediate-range entropy and diameter-partition asymptotics, including sharp leading constants and additive corrections for positive and signed coordinate balls. The first-edition plateaus and fixed-radius results are retained.

## Reproduction

Run in this source directory with Python 3, NumPy, Matplotlib, Pillow, lxml, Pandoc and Tectonic. The figure is supplied. To regenerate it, set SOURCE_DATE_EPOCH as below. Set TECTONIC_BUNDLE to an absolute path to the populated local bundle and XDG_CACHE_HOME to the matching cache.

    export SOURCE_DATE_EPOCH=1798796848 FORCE_SOURCE_DATE=1
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

The second compilation resolves the references used in the reader. Keep paper.aux until the reader is built. The generated index.html uses the shared site assets and is served alongside reader.css and figure-1.png in the reading/sparse-approximation-diameter-entropy-staircases-v2/ directory. The proof does not depend on a computational certificate.
