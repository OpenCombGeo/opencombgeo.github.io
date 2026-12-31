# Diameter Partitions and Ball-Covering Rates of Permutation Orbits

Alexander Tolmachev, 1 January 2027.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Three exponential covering rates are determined for real permutation orbits whose empirical laws converge in Wasserstein distance: arbitrary diameter partitions, half-diameter balls with arbitrary centers, and balls of that radius centered in the orbit. Strict inequalities and the absolute-error equality criterion yield an explicit footrule anticode exponent.

## Reading and checking the argument

- The limiting law must have finite pth moment and convergence is in the p-Wasserstein metric. Finite-type formulas are transferred by matched coordinate lists before passing to the limit.
- Check the entropy cut and sequential coupling for the cross-family converse; the cut itself and related finite-type ingredients are credited to the earlier OpenCombGeo power-ball article.
- The prescribed-output information quantity and fixed-margins permutation large deviations are known. The contribution is the geometric comparison and equality characterization, not the underlying weighting measures or classical scalar rate-distortion formulas.
- Strict comparison with arbitrary-centered balls for p>1 requires proper support. The remaining full-support lattice reproduction case is not settled.
- The final footrule exponent concerns macroscopic diameter, not exact extremizers for finite permutations.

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

[PDF](../../preprints/diameter-partitions-permutation-orbits.pdf) · [HTML](../../reading/diameter-partitions-permutation-orbits/index.html) · [Notes](../../notes/diameter-partitions-permutation-orbits/index.html)
