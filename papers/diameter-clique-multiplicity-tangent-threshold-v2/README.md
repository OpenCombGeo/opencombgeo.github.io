# The exact dimension threshold for unbounded clique matchings in diameter graphs

Alexander Tolmachev, 31 December 2026 · v2 (first published 28 December 2026).
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

## What improved

Version 2 retains the ordinary matching threshold, explicit finite bounds, rotating-frame continuous construction, and clique-transversal consequences of version 1. It establishes the exact threshold for arbitrarily large induced clique matchings in Euclidean space and on every prescribed sphere, with compact countable and Cantor-indexed witnesses. Induced means that every cross distance between different simplices is strictly below one.

## Method notes

The original displacement and orthoplex argument gives ordinary finite bounds and necessary induced bounds. A near-pair criterion connects arbitrarily large finite induced matchings to compact constructions. The rank obstruction for two strict cliques explains the lower bound on smaller spheres. Shrinking centers and a positive near-identity Gram contraction provide the missing strict constructions. The illustration concerns the ordinary matching law only; its script is not a proof certificate. These arguments do not claim a chromatic deletion theorem or an exact general single-pair dimension.

## Reproduction

The proofs are analytic. In a disposable copy of the source directory, with Python, Matplotlib, NumPy, Pandoc, lxml, and a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh

Set TECTONIC_BUNDLE to an absolute path of the populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. To rebuild the HTML reader, retain paper.aux from compilation. Keep the original project folder beside the disposable version-specific folder. Copy the active catalogue card before running the reader:

    cp ../diameter-clique-multiplicity-tangent-threshold/card.json .
    python3 -B build_reader.py

Byte identity depends on matching tools, fonts and cache.

The first edition remains available as [PDF](../../preprints/diameter-clique-multiplicity-tangent-threshold.pdf), [HTML](../../reading/diameter-clique-multiplicity-tangent-threshold/index.html), and [Notes](../../notes/diameter-clique-multiplicity-tangent-threshold-v1-history/index.html).

## Online edition

[PDF (v2)](../../preprints/diameter-clique-multiplicity-tangent-threshold-v2.pdf) · [HTML (v2)](../../reading/diameter-clique-multiplicity-tangent-threshold-v2/index.html) · [Notes (v2)](../../notes/diameter-clique-multiplicity-tangent-threshold/index.html)
