# Maximal Hamming Subballs and a Diametric Theorem for Coxeter Groups

Alexander Tolmachev · 1 January 2027 · v2 (first published 28 December 2026)  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/bounded-degree-coxeter-diametric-theorem-v2.pdf) · [Reader](../../reading/bounded-degree-coxeter-diametric-theorem-v2/index.html) · [Notes and history](../../notes/bounded-degree-coxeter-diametric-theorem/index.html#history)

## Guide to the proof

- Section 1 states the diameter theorem for the simple-generator metric. The sufficient rank is quadratic in the radius, with no bound on diagram degree. The threshold is not claimed to be sharp.
- Section 2 counts maximal subballs of fixed radius deficit. Figure 1 shows a center and the two witnesses of the lower construction. The drawing script checks their distances.
- Sections 3 and 4 bound intersections of ambient balls with an isometric subgraph and then apply this bound to inversion sets of Coxeter groups.

## Reproducing the article offline

Use a clean copy of this source directory with Python 3.12.16, NumPy 2.3.5, Matplotlib 3.10.8, lxml 6.1.1, Pandoc 3.1.11.1 and Tectonic 0.17.0. Set TECTONIC_BUNDLE to the absolute path of a local bundle directory and XDG_CACHE_HOME to the absolute path of a writable, populated local cache. The reference bundle’s SHA256SUM identifier is 58ac03e41c0503c923b56301bc93604fbda32391d9b240b1ea2b0e1019ee5995. Byte identity also depends on the system, fonts and cache.

    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

The supplied figure files can also be used directly, skipping the first Python command. Keep paper.aux from compilation: it supplies reader cross-references. The reader uses shared site assets for typography and navigation.

## Previous edition

[A large-rank diametric theorem for Coxeter groups of bounded diagram degree](../../preprints/bounded-degree-coxeter-diametric-theorem.pdf) · [Original reader](../../reading/bounded-degree-coxeter-diametric-theorem/index.html) · 28 December 2026
