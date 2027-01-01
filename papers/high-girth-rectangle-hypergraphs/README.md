# Rectangle Hypergraphs of Large Girth and Chromatic Number

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Theorem 3 and Corollary 4 answer Problems 5.1 and 5.2 of [Gábor Damásdi](https://arxiv.org/abs/2602.18235v1). Choose a fixed number of points per rectangle, at least two. A single family of rectangles forces arbitrarily many colors even after excluding all short Berge cycles. The bound is optimal in order as a function of maximum degree, not claimed optimal in the number of points. It concerns selected rectangles, not all traces on their vertices.

## Guide to the proof

- Section 2 uses a planar subfamily of the grids of Tomon, with equal cell areas but different aspect ratios. Lemma 5 estimates the number of short cycles by the range of their grid levels.
- Section 3 reveals two digits at a time. Lemma 7 estimates the number of boxes of a prescribed order in a fixed subset. The simultaneous density bound survives deletion of a rectangle from each short cycle.
- Section 4 transfers the result to traces of progressions using the digit reversal of Damásdi. Corollary 8 gives an explicit bound on the integer host.

## Illustration

Figure 1 illustrates the grid rule with two levels and base four, not the asymptotic parameter choice. In the cropped square, rescaled to a unit square, the vertical strip runs from 4/16 to 5/16 and the horizontal strip from 6/16 to 7/16, with right endpoints excluded. The code checks both quarter patterns using exact rational coordinates. The proof is probabilistic; the picture is not a simulation or a certificate for the theorem.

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

[PDF](../../preprints/high-girth-rectangle-hypergraphs.pdf) · [HTML](../../reading/high-girth-rectangle-hypergraphs/index.html) · [Notes](../../notes/high-girth-rectangle-hypergraphs/index.html)
