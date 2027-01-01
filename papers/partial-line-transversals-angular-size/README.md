# Partial line transversals for disks of slowly decreasing angular size

Alexander Tolmachev, 1 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/partial-line-transversals-angular-size.pdf) · [Read online](../../reading/partial-line-transversals-angular-size/index.html) · [Overview](../../notes/partial-line-transversals-angular-size/index.html)

Let $A,D_1,\ldots,D_n$ be pairwise disjoint closed disks in the plane, every three of which meet a common line. Write $c_n$ for the least ratio of the radius of a disk $D_i$ to the distance between its center and the center of $A$. If $nc_n/\log n\to\infty$, some line meeting $A$ meets at least $(1/2-o(1))n$ of the other disks.

The proof first obtains an exact half bound for a fixed number of disks at widely separated distances. It then uses a packing estimate and uniform sampling. The construction of Garcia, Lidický and Zerbib shows that the asymptotic fraction cannot be increased, even for a fixed positive lower bound on angular size. The result does not settle their unrestricted half conjecture.

## Reproduction

Use Python 3 with NumPy, Matplotlib, Pillow and lxml, Pandoc, and Tectonic. For an offline build, set and export TECTONIC_BUNDLE to the absolute path of a populated local bundle and XDG_CACHE_HOME to the matching populated cache root. Run these commands in the source directory:

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Compilation uses --only-cached and --untrusted. Retain paper.aux for the native MathML reader and check its formulas and cross-references against the PDF. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/partial-line-transversals-angular-size.pdf) · [HTML](../../reading/partial-line-transversals-angular-size/index.html) · [Notes](../../notes/partial-line-transversals-angular-size/index.html)
