# Illumination and diameter partitions of graphical zonotopes

Alexander Tolmachev · 2 January 2027 · v2 (first published 28 December 2026)

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/) · [Overview and history](../../notes/graphical-series-parallel-zonotope-diameter-partitions/) · [PDF](../../preprints/graphical-series-parallel-zonotope-diameter-partitions-v2.pdf) · [Read online](../../reading/graphical-series-parallel-zonotope-diameter-partitions-v2/) · [BibTeX](citation.bib)

This edition extends the bipartite series-parallel diameter formula to all connected bipartite graphs and proves the corresponding illumination identities. It adds formulas for comparability substitutions and restricted source sets, as well as a direction construction for mixed-parity parallel networks. Diameter counts are for the graphical zonotope itself in its own norm. No formula for arbitrary graphs or the ambient Borsuk number is asserted.

## Sources

The proofs are analytical. Compile paper.tex with the included journal style and figure-1.pdf. For a cached Tectonic bundle, set TECTONIC_BUNDLE and XDG_CACHE_HOME and run `sh compile.sh`. With paper.aux from the final run, use `python3 build_reader.py` with Pandoc and lxml to generate the HTML reader. The reader uses figure-1.png and the collection’s shared typography assets. To regenerate the schematic, run `python3 make_figure.py` with Matplotlib.

## Previous edition

[Exact diameter partitions of series-parallel graphical zonotopes](../../preprints/graphical-series-parallel-zonotope-diameter-partitions.pdf) · [Reader](../../reading/graphical-series-parallel-zonotope-diameter-partitions/) · [Archived overview](../../notes/graphical-series-parallel-zonotope-diameter-partitions-v1-history/)
