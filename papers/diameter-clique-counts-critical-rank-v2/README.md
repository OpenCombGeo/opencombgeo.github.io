# Clique counts in Euclidean diameter graphs

Alexander Tolmachev · 2 January 2027 · v2 (first published 28 December 2026)

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/) · [Overview and history](../../notes/diameter-clique-counts-critical-rank/) · [PDF](../../preprints/diameter-clique-counts-critical-rank-v2.pdf) · [Read online](../../reading/diameter-clique-counts-critical-rank-v2/) · [BibTeX](citation.bib)

The first edition treated the critical clique size. This edition proves the upper bounds in Frankl and Kupavskii’s Conjecture 2 for all clique sizes, extends the spherical estimates and determines the logarithmic growth exponent at every clique rank. Only one family retains a gap up to an arbitrarily small power of n. Specifically, for $t=d-k+1$ and $k=2t-2>t$, matching constant-factor upper and lower bounds remain open: the upper exponent is $t-1+\varepsilon$ for every $\varepsilon>0$, and the lower exponent is $t-1$ (Theorem 9). For four vertices in dimension six this improves the conjectured cubic bound to $O_\varepsilon(n^{2+\varepsilon})$.

## Sources

The proofs are analytical. Compile paper.tex with the included journal style and figure-1.pdf. For a cached Tectonic bundle, set TECTONIC_BUNDLE and XDG_CACHE_HOME and run `sh compile.sh`. With paper.aux from the final run, use `python3 build_reader.py` with Pandoc and lxml to generate the HTML reader. The reader uses figure-1.png and the collection’s shared typography assets. To regenerate the schematic, run `python3 make_figure.py` with Matplotlib and NumPy.

## Previous edition

[Critical clique counts in Euclidean diameter graphs](../../preprints/diameter-clique-counts-critical-rank.pdf) · [Reader](../../reading/diameter-clique-counts-critical-rank/) · [Archived overview](../../notes/diameter-clique-counts-critical-rank-v1-history/)
