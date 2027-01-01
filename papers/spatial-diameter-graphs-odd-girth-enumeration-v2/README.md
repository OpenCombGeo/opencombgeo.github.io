# Counting and symmetry of spatial diameter graphs near the minimum order for odd girth

Alexander Tolmachev · 1 January 2027 · v2 (first published 31 December 2026)  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/spatial-diameter-graphs-odd-girth-enumeration-v2.pdf) · [Reader](../../reading/spatial-diameter-graphs-odd-girth-enumeration-v2/index.html) · [Notes and history](../../notes/spatial-diameter-graphs-odd-girth-enumeration/index.html#history)

## Two questions about the minimum order

- Sections 1–5 compare unlabelled counts at exact odd girth with the minimum-order count. Theorem 3 uses the arrangement description of minimal projective quadrangulations, an encoding of inverse contractions and a bound on zones of pseudolines.
- Sections 6–8 ask how geometric symmetry changes the minimum order for a given lower bound on odd girth. Theorem 14 gives linear bounds on the extra points required, not the sharp asymptotic coefficient. Pullagurla constructed the 28-point example; the lower bounds here establish its minimality even under tetrahedral rotations alone.

## Reproducing the article offline

Use a clean copy of this source directory with Python 3.12.16, NumPy 2.3.5, Matplotlib 3.10.8, lxml 6.1.1, Pandoc 3.1.11.1 and Tectonic 0.17.0. Set TECTONIC_BUNDLE to the absolute path of a local bundle directory and XDG_CACHE_HOME to the absolute path of a writable, populated local cache. The reference bundle’s SHA256SUM identifier is 58ac03e41c0503c923b56301bc93604fbda32391d9b240b1ea2b0e1019ee5995. Byte identity also depends on the system, fonts and cache.

    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

The supplied figure files can also be used directly, skipping the first Python command. Keep paper.aux from compilation: it supplies reader cross-references. The reader uses shared site assets for typography and navigation. The two short Python checks in Section 8.1 and Appendix A require only the standard library. Run each printed code block separately with assertions enabled; success is silent. The first checks the minimum absolute determinant of triples, the second checks determinants and chamber degrees.

## Previous edition

[Counting spatial diameter graphs near the minimum order for odd girth](../../preprints/spatial-diameter-graphs-odd-girth-enumeration.pdf) · [Original reader](../../reading/spatial-diameter-graphs-odd-girth-enumeration/index.html) · 31 December 2026
