# Fractional colorings of rational three-space and their extremal independent sets

Alexander Tolmachev, 31 December 2026.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

The article concerns the fractional refinement of the single-distance problem on rational three-space, not priority for the ordinary Benda–Perles problem. The latter was resolved in December 2026 by Ibarz, building on Galán's character criterion. The lower bound for even square-free squared distances is obtained over the fixed ring of integers localized at three and five. The equality theorem classifies invariant probability laws on the localization and the odd-denominator ring, not arbitrary deterministic sets of upper asymptotic density, and not periodic subsets modulo four of all rational three-space.

## Reading and checking the argument

- In Section 2, the positive measure from the stationary occupancy correlation gives the reduction to a pointwise character estimate. The infinite fractional chromatic number is the supremum of finite fractional numbers.
- Sections 3 and 4 use the nonarchimedean rotation action on a homogeneous space; Benoist–Quint's hypotheses and the torsion/real factorization are essential.
- Section 5 uses strong approximation for the spin group, not the special orthogonal group. The exceptional rank-one factor at seven is handled jointly with the full dyadic marginal, without assuming unconditional independence.
- Section 6 counts the equality configurations in the quotient. The figure illustrates two selected layers, not a geometric embedding of the quotient.

## Reproduction

The proofs are analytic. No solver or external data is required. With a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

The plot uses Matplotlib. The PDF uses the supplied journal style and cached Tectonic bundle. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

## Online edition

[PDF](../../preprints/fractional-rational-three-space.pdf) · [HTML](../../reading/fractional-rational-three-space/index.html) · [Notes](../../notes/fractional-rational-three-space/index.html)
