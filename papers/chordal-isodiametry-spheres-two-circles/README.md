# Chordal isodiametry and diameter partitions in products of spheres

Alexander Tolmachev, 31 December 2026  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

The diameter constraint uses straight Euclidean chords in the orthogonal direct sum. All measures are normalized surface product measures. Neither intrinsic flat distance nor a sum of angles is used in the profile. The spherical section argument comes from [the angular predecessor, Section 2](https://opencombgeo.github.io/preprints/isodiametry-products-round-spheres.pdf).

## Reading and checking the argument

- In Section 3, check the weighted tangent Hessian estimate, then use angular midpoints to lift the orthogonal ball. The endpoint excludes a single sphere. The proof reverses compression one factor at a time.
- Section 4 gives every remaining nontrivial diameter on two circles. Parameter b is a quarter of the squared diameter, u and v are squared radii, and the polar area is divided by π². The first zero test does not require uniqueness of the zero. Check the reflected integral, the supporting tangent inequalities and the equality argument separately.
- Section 5 reduces equal radii to two competitors. Figure 1 uses b = 3/4 in the first panel; the other two panels use the unique interior switch derived there. The numerical bisection and curve samples illustrate the proof and are not inputs to it.
- Section 6 gives fractional equality and an upper bound for integral covers, not an exact integral partition number. The general finite-product large-diameter profile outside two circles remains open here.
- Section 7 proves exponential equality of the volume and diameter partition rates, and a strict gap against ambient balls, with a matching first-order estimate near full diameter in every fixed sphere dimension.
- Section 8 proves equality of two optimizing potentials on the circle, derives a scalar quadrature, and uses tilting with Berry–Esseen to bound the partition number up to polynomial factors. Check the normalization factor 1/2 in the dual expression, the free-boundary equation and endpoint expansions.

## Reproduction

The proofs are analytic. No solver, external data or numerical certificate is needed. From the directory containing paper.tex, with a populated Tectonic cache in XDG_CACHE_HOME:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    python3 -B build_reader.py

The plot uses NumPy and Matplotlib with DejaVu Sans. The PDF uses the supplied journal style and cached Tectonic bundle. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

## Online edition

[PDF](../../preprints/chordal-isodiametry-spheres-two-circles.pdf) · [HTML](../../reading/chordal-isodiametry-spheres-two-circles/index.html) · [Notes](../../notes/chordal-isodiametry-spheres-two-circles/index.html)
