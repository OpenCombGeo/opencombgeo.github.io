# Incidences with Nondegenerate Spheres in All Dimensions

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

A sphere is geometrically nondegenerate if no proper subsphere carries more than a prescribed fraction of its incident points. This paper proves the estimate proposed in [Do's Conjecture 1.12](https://arxiv.org/pdf/1810.01043#page=6) without an extra exponent loss. The bound depends on the dimension of the spheres and the prescribed fraction, not on how large a Euclidean space contains them.

## Guide to the proof

A partition can concentrate a sphere's incident points on a lower-dimensional sphere even if the original set was nondegenerate. Before discarding such a pair, count ways of extending that smaller sphere's affine span by points of the parent group. The resulting tuples determine the larger sphere. This local count is combined with polynomial bisections at successive scales, including the points that land on the cutting surfaces.

The [companion paper on popular distances](https://opencombgeo.github.io/preprints/popular-distances-three-space.pdf) gives the two-dimensional sphere case by a separate argument. The general proof here proceeds directly from circles. Neither paper claims that matching lower bounds are known in every range.

## Figure

Both panels use the unit circle in the horizontal plane. The two centers at left have heights of equal magnitude and opposite sign. At right the marked point is on the sphere and outside the plane of the circle. The diagram is illustrative, not a numerical experiment.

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

[PDF](../../preprints/nondegenerate-sphere-incidences.pdf) · [HTML](../../reading/nondegenerate-sphere-incidences/index.html) · [Notes](../../notes/nondegenerate-sphere-incidences/index.html)
