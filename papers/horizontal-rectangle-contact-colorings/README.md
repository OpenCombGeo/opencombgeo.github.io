# Monochromatic Neighborhoods and Fractional Coloring of Horizontal Rectangle Contacts of Maximum Degree Four

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Consider interior-disjoint closed rectangles of positive dimensions in the plane, with contacts only along horizontal segments of positive length. For maximum degree at most four, a list of bounded length of proper three-colorings suffices to make every vertex see just one color in its neighborhood in at least one coloring. This gives a uniform fractional chromatic bound strictly below three.

## Guide to the proof

- The two walls of a four-cycle have the same vertical interval. The induction opens a smallest nonempty gap while retaining both walls. Combining them in the exterior could create a vertex of degree six.
- To combine two colorings it matters whether the colors of the bottom and top rectangles agree. The proof reserves enough rows for both alternatives. It treats nearby cycles separately from those to which a distant precoloring theorem applies.
- The list bound has consequences for weighted independent sets and odd-cycle transversals. It answers a bounded-degree case of [Problem 41 of Gonçalves, Limouzy and Ochem](https://arxiv.org/abs/2301.03865), not the unrestricted problem.

## Figure and obstruction

The left panel has two attachments below and one above. In the right panel the five narrow pillars join the central rectangle to the five rectangles on the rim. The drawing script checks all pairwise intersections of both configurations and verifies that the second contact graph has exactly the fifteen edges of a five-wheel with each spoke subdivided once. If all five pillars had the same color in a proper three-coloring, the odd rim would have only two colors available. This is an obstruction to the neighborhood condition, not to the fractional bound at higher degrees.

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

[PDF](../../preprints/horizontal-rectangle-contact-colorings.pdf) · [HTML](../../reading/horizontal-rectangle-contact-colorings/index.html) · [Notes](../../notes/horizontal-rectangle-contact-colorings/index.html)
