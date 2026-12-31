# The sharp spherical Fourier envelope of convex bodies

Alexander Tolmachev, 31 December 2026.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

The article gives the optimal asymptotic perimeter coefficient for convex bodies in every dimension. The oriented-line measures quantify interactions of opposite boundary sheets, with a sufficient condition for convergence of the normalized spectrum and the lattice-count variance. It also distinguishes the convex-body result from smooth connected nonconvex domains.

## Reading and checking the argument

- Section 3: projected derivative measures obey a growth condition; Du–Zhang gives a strictly better decay exponent than the endpoint needed for negligibility.
- Sections 4–5: the slice Jacobian and normal-sheet integration give negligible nonstationary terms and an exact diagonal limit.
- Section 6: the mixed boundary integral is controlled by inserting reciprocal multipliers, integrating the angular phase gradient, and optimizing the Hellinger affinity.
- Sections 7–8: geometric singularity, lattice-count variance, and the smooth comb obstruction. The meridian figure is illustrative, not a numerical certificate.

## Reproduction

The proofs are analytic. With Python, NumPy, Matplotlib, and a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Set TECTONIC_BUNDLE to an absolute path of the populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

## Online edition

[PDF](../../preprints/spherical-fourier-envelope-convex-bodies.pdf) · [HTML](../../reading/spherical-fourier-envelope-convex-bodies/index.html) · [Notes](../../notes/spherical-fourier-envelope-convex-bodies/index.html)
