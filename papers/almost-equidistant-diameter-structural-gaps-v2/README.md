# Structural gaps for almost-equidistant diameter sets

Alexander Tolmachev · 1 January 2027 · v2 (first published 27 December 2026)  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/almost-equidistant-diameter-structural-gaps-v2.pdf) · [Reader](../../reading/almost-equidistant-diameter-structural-gaps-v2/index.html) · [Notes and history](../../notes/almost-equidistant-diameter-structural-gaps/index.html#history)

## A growing deficit

Theorem 2 gives $n\le 2d-cd^{1/3}$ for all sufficiently large dimensions, without restrictions on the graph of distances below one. When the matrix with entries $1-\lvert x_i-x_j\rvert^2$ is positive semidefinite, the deficit is at least $c'd^{2/3}$. Both constants are absolute and positive. A universal linear deficit is still open.

## Reproducing the article offline

Use a clean copy of this source directory with Python 3.12.16, ReportLab 4.4.10, pdftoppm 26.05.0, lxml 6.1.1, Pandoc 3.1.11.1 and Tectonic 0.17.0. Set TECTONIC_BUNDLE to the absolute path of a local bundle directory and XDG_CACHE_HOME to the absolute path of a writable, populated local cache. The reference bundle’s SHA256SUM identifier is 58ac03e41c0503c923b56301bc93604fbda32391d9b240b1ea2b0e1019ee5995. Byte identity also depends on the system, fonts and cache.

    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

The supplied figure files can also be used directly, skipping the first Python command. Keep paper.aux from compilation: it supplies reader cross-references. The reader uses shared site assets for typography and navigation.

## Previous edition

[Structural gaps for almost-equidistant diameter sets](../../preprints/almost-equidistant-diameter-structural-gaps.pdf) · [Original reader](../../reading/almost-equidistant-diameter-structural-gaps/index.html) · 27 December 2026
