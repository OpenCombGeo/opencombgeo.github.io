# Four Colors Suffice for Concurrent Line Piercing

Alexander Tolmachev, 1 January 2027.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Let four families of nonempty compact connected plane sets have bounded union. If any three sets from different families admit a common line transversal, then three concurrent lines pierce one entire family. Theorem 2 requires only that the three convex hulls of pairwise unions intersect for each such triple. For unbounded unions, it allows the alternative of three parallel lines.

## Reading the argument

- Lemma 3 excludes a tight triple in alternating sectors. Lemma 4 identifies the possible masses at a zero of the balance map and excludes boundary zeros.
- Lemma 5 computes the degree modulo two by replacing the sector masses with normalized arc lengths on a circle. Only the model map needs an isolated regular zero.
- Lemma 6 forces a split into two complementary pairs of colors. The proof follows the degree of each class of zeros, not a continuous choice of individual zeros.
- Section 5 uses projective compactness for unbounded unions and gives a separate reduction for finite families of connected sets without compactness. The three-color table is not a geometric counterexample.

The card illustration (figure-1.pdf and figure-1.png) shows the same six sectors before and after a half-turn of the initial ray, drawn as a bold arrow. Each colored dot represents half a unit of sector mass, not a member of a family. Each color contributes three halves in total and each sector has mass one. The blue and teal pair moves from even to odd indices without changing position. This is a schematic of Lemma 6, not an assertion that such a zero is realized. The illustration is separate from the manuscript.

## Reproduction

Use Python 3 with NumPy, Matplotlib and lxml, Pandoc, and Tectonic. For an offline build, set and export TECTONIC_BUNDLE to the absolute path of a populated local bundle and XDG_CACHE_HOME to the matching populated cache root. Run these commands in the source directory:

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Compilation uses --only-cached and --untrusted. Retain paper.aux for the native MathML reader and check its formulas and cross-references against the PDF. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/four-colors-concurrent-line-piercing.pdf) · [HTML](../../reading/four-colors-concurrent-line-piercing/index.html) · [Notes](../../notes/four-colors-concurrent-line-piercing/index.html)
