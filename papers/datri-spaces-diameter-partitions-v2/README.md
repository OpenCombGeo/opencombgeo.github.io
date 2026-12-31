# Diameter partitions in Cartesian powers characterize D'Atri spaces

Alexander Tolmachev, 31 December 2026 · v2  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Theorem 3 compares the exponential rates for partitions of bounded diameter and coverings by geodesic balls of half that diameter. The number of factors tends to infinity first. On a closed connected D’Atri manifold, the difference at small squared radius per factor is strictly positive, and its logarithmic asymptotic recovers the injectivity radius. The first edition gave an exponential upper bound in this case. On other closed connected manifolds, the first nonzero odd volume jet determines the leading power and coefficient.

## Reading the proof

- Sections 2–3 develop the functional bounds and the transport estimate.
- Sections 4–6 construct diameter cells, pass to covering rates and compute the cubic coefficient.
- Section 7 proves the new logarithmic asymptotic. It extends the entropy estimate to half the injectivity radius and uses a geodesic that stops minimizing to build a matching family of diameter cells.
- Section 8 computes the fifth-order gap for an Einstein metric on a flag manifold.

The proofs are analytic. The figure illustrates the transport and the shape of the cells; it is not a numerical certificate.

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

[PDF](../../preprints/datri-spaces-diameter-partitions-v2.pdf) · [HTML](../../reading/datri-spaces-diameter-partitions-v2/index.html) · [Notes](../../notes/datri-spaces-diameter-partitions/index.html)

First edition: [PDF](../../preprints/datri-spaces-diameter-partitions.pdf) · [HTML](../../reading/datri-spaces-diameter-partitions/index.html) · [Notes](../../notes/datri-spaces-diameter-partitions-v1-history/index.html)
