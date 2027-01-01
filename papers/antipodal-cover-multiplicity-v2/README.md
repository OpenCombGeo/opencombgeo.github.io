# Multiplicity in antipodal-free covers of spheres

Alexander Tolmachev · 1 January 2027 · v2 (first published 25 December 2026)

[PDF](../../preprints/antipodal-cover-multiplicity-v2.pdf) · [Read online](../../reading/antipodal-cover-multiplicity-v2/index.html) · [Overview and history](../../notes/antipodal-cover-multiplicity/index.html) · [First edition](../../preprints/antipodal-cover-multiplicity.pdf)

The minimum number of sets is determined for every prescribed multiplicity on the sphere and higher multiplicity on its open northern hemisphere. In the ordinary problem, one label beyond the minimum always suffices for optimal depth. With only the minimum number of labels, the depth equals the dimension plus the covering multiplicity.

## Changes

Replaces the partial bounds for unequal multiplicities with an exact answer in every dimension. Adds the number of labels needed for optimal depth and extends the onefold construction of Simonyi and Tardos to multiple covers.

## Reproduction

Run in this source directory with Python 3, NumPy, Matplotlib, Pillow, lxml, Pandoc and Tectonic. The figure is supplied. To regenerate it, set SOURCE_DATE_EPOCH as below. Set TECTONIC_BUNDLE to an absolute path to the populated local bundle and XDG_CACHE_HOME to the matching cache.

    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

The second compilation resolves the references used in the reader. Keep paper.aux until the reader is built. The generated index.html uses the shared site assets and is served alongside reader.css and figure-1.png in the reading/antipodal-cover-multiplicity-v2/ directory. The proof does not depend on a computational certificate.
