# Diameter partitions of products of planar length spaces

Alexander Tolmachev, 1 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/diameter-partitions-planar-length-spaces.pdf) · [Read online](../../reading/diameter-partitions-planar-length-spaces/index.html) · [Overview](../../notes/diameter-partitions-planar-length-spaces/index.html)

Consider finite subsets of length spaces admitting a continuous injection into the two-sphere. Give their product a weighted sum of the ambient distances. We estimate the maximum size of a set of bounded diameter and the minimum number of such parts in a partition. Formulas using the individual factors determine both quantities up to factors polynomial in the number of coordinates and the largest alphabet size. Bounding only the distances between two sets gives the same estimate for the geometric mean of their sizes. Examples include weighted planar graphs with shortest-path distances and subsets of any normed plane. For powers of a compact factor we give the variational partition rate at positive normalized diameter, with logarithmic error in finite upper box dimension.

Two six-point subsets of Euclidean three-space establish strictness of both implications, from the swapping condition to equality of the ordinary and cross exponential bounds and from that equality to universal ordinary factorization. Six letters and dimension three are minimal for each separation. An intrinsic variational formula gives the worst ordinary factorization ratio over all finite symmetric costs on the other factor. Nearly equilateral metrics with counting measure give the same supremum.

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

[PDF](../../preprints/diameter-partitions-planar-length-spaces.pdf) · [HTML](../../reading/diameter-partitions-planar-length-spaces/index.html) · [Notes](../../notes/diameter-partitions-planar-length-spaces/index.html)
