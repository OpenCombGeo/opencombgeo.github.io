# Helly numbers with tolerance and transversals of maximum faces

Alexander Tolmachev, 2 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/tolerant-helly-maximum-face-transversals.pdf) · [Read online](../../reading/tolerant-helly-maximum-face-transversals/index.html) · [Overview](../../notes/tolerant-helly-maximum-face-transversals/index.html)

For each fixed dimension $d\ge 3$, the Helly number for convex sets with tolerance $t$ has order $(t+1)^{d-1}$. Even when the maximum depth is $n-o(n)$, covering all points of maximum depth can require order $\log\log n$ members of the family.

For $d$-Leray complexes with $d\ge 2$ and fixed positive integer $a$, the smallest deficit from $n$ that allows every set of $a$ elements to miss a maximum face has order $n^{1-((d-1)/d)^a}$. The matching complexes are $d$-collapsible; they need not be realized by the convex constructions in this paper.

The proof does not depend on a computation. To redraw Figure 1, use Python 3.12.16 with ReportLab 4.4.10 and PyMuPDF 1.26.6. No bundle or cache variables are needed for the figure. From this directory run:

    unset SOURCE_DATE_EPOCH FORCE_SOURCE_DATE
    python3 -B make_figure.py

## Reproduction

Use Python 3 with ReportLab, PyMuPDF and lxml, Pandoc, and Tectonic. For an offline build, set and export TECTONIC_BUNDLE to the absolute path of a populated local bundle and XDG_CACHE_HOME to the matching populated cache root. Run these commands in the source directory:

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    unset SOURCE_DATE_EPOCH FORCE_SOURCE_DATE
    python3 -B make_figure.py
    sh compile.sh
    python3 -B build_reader.py

Compilation uses --only-cached and --untrusted. Retain paper.aux for the native MathML reader and check its formulas and cross-references against the PDF. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/tolerant-helly-maximum-face-transversals.pdf) · [HTML](../../reading/tolerant-helly-maximum-face-transversals/index.html) · [Notes](../../notes/tolerant-helly-maximum-face-transversals/index.html)
