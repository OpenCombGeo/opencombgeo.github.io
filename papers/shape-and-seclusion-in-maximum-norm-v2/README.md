# Secluded Partitions of Euclidean Space: Boxes, Staircases and Unit Cubes

Alexander Tolmachev, 31 December 2026 · v2  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

A closed ball of radius $p/2$ in the maximum norm is a box of common width $p$. Its list consists of the tiles it meets, including boundary points assigned to those tiles. How large can this radius be if every list has size at most $d+1$?

## Reading and checking the argument

- Sections 1 and 2 give a criterion for translates of a fixed aligned box: in increasing order, the ratios of side lengths to test widths must satisfy $a_j\ge j$. The proof combines triangular rounding with a metric argument at corners, building on the local structure of Cardinal, Felsner and Fusy. Vander Woude’s sharp radius $1/(2d)$ for unit cubes remains sharp for cubes of varying side lengths at most one.
- Section 3 counts the vertices that can lie inside a tile facet. The best common-box radius under a volume cap of one, $1/(2(d!)^{1/d})$, remains optimal for varying boxes in dimensions two through four. The planar brick wall already occurs in Dunkelman and coauthors.
- In dimension four, normalize the test width to one. If every tile had volume less than $24$, counting vertices would force a cluster of boxes each hosting eight vertices in facet interiors. The sorted integer parts of their side lengths would be $(2,2,2,2)$, $(1,2,2,5)$ or $(1,2,3,3)$. The first type requires at least $56$ neighbor changes on just $32$ edges, each allowing at most one. For the other types, the middle neighbor in the transverse order cannot change along an edge: the change would occupy an extra place on a saturated facet. Following this neighbor along the last two axes rules out both types (Sections 3.1–3.4). Thus $24p^4\le1$, and the fixed-box construction attains the sharp radius $1/(2\sqrt[4]{24})$.
- Section 4 proves the same optimal radius under the volume constraint in every dimension for recursive stacks. The entropy of a backward walk through successive cuts gives a weighted bound for several layers. This argument does not assume equal interval lengths.
- Section 5 proves the sharp rising factorial bound for superposed box tilings without any stacking hypothesis in dimensions up to three and in every fixed dimension with sufficiently many layers. The single-layer case for arbitrary boxes in dimension five and higher is still open.
- Section 6 constructs connected staircases of diameter one and a coloring that gives radius $1/(2\lceil(d+1)/2\rceil)$. The tile is described by the superstable configurations of Guzmán and Klivans. For the directed triangle the figure script checks the integer inverse identity, enumerates all eight possible residuals and draws the exposed faces of the seven surviving half-size cubes. Stein proved lattice tileability of the notched cube; the extra property here is the list and coloring guarantee.
- Section 7 allows larger lists. Random shifts yield a sequence of periodic unit-cube tilings with list bound $C h\log(2h)(1+p)^d$ simultaneously for $0<p\le1$, where $h=\min\{d,\lfloor1/p\rfloor\}$. The volume lower bound is due to Vander Woude and coauthors. For unrestricted shapes the exponential rate follows by adapting Ghentiyala and coauthors. Here the factor above the lower bound is independent of dimension at each fixed width, with actual unit cubes.
- Section 8 asks about optimality for general diameter-bounded tiles, varying boxes in dimensions five and higher and exact small-width behavior in a simultaneous construction.

## Reproduction

Use Python 3 with NumPy, Matplotlib and lxml, Pandoc, and Tectonic. For an offline build, set and export TECTONIC_BUNDLE to the absolute path of a populated local bundle and XDG_CACHE_HOME to the matching populated cache root. Run these commands in the source directory:

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Compilation uses --only-cached and --untrusted. Retain paper.aux for the native MathML reader and check its formulas and cross-references against the PDF. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/shape-and-seclusion-in-maximum-norm-v2.pdf) · [HTML](../../reading/shape-and-seclusion-in-maximum-norm-v2/index.html) · [Notes](../../notes/shape-and-seclusion-in-maximum-norm/index.html)

First edition: [PDF](../../preprints/shape-and-seclusion-in-maximum-norm.pdf) · [HTML](../../reading/shape-and-seclusion-in-maximum-norm/index.html) · [Notes](../../notes/shape-and-seclusion-in-maximum-norm-v1-history/index.html)
