# Diameter Partitions and Ball-Covering Rates of Permutation Orbits

Alexander Tolmachev, 1 January 2027 · v2.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Three exponential covering rates are determined for real permutation orbits whose empirical laws converge in Wasserstein distance: arbitrary diameter partitions, half-diameter balls with arbitrary centers, and balls of that radius centered in the orbit. For full-support laws on the line, the second edition gives a necessary and sufficient criterion for equality of the first two rates when the external ball rate is positive and $p>1$. It constructs examples for every such $p$ in which their common value exceeds the Shannon lower bound. Equality also forces the reciprocal of the density of the absolutely continuous part to be locally integrable. Small positive amplitudes in the periodic family produce equality; amplitudes sufficiently close to one produce strict inequality despite symmetric posteriors.

## Reading and checking the argument

- The limiting law must have finite pth moment and convergence is in the p-Wasserstein metric. Finite-type formulas are transferred by matched coordinate lists before passing to the limit.
- Check the entropy cut and sequential coupling for the cross-family converse; the cut itself and related finite-type ingredients are credited to the earlier OpenCombGeo power-ball article.
- The prescribed-output information quantity and fixed-margins permutation large deviations are known. The contribution is the geometric comparison and equality characterization, not the underlying weighting measures or classical scalar rate-distortion formulas.
- For full support, start with an optimal arbitrary-center channel. Theorem 7 tests reflection invariance and an integral inequality over Lipschitz curves. This is a variational criterion, not a finite decision procedure.
- In Theorem 8 the reproduction law is supported on a lattice, but the source law has full support. Check the normalization of the periodic modulation and the bound on its amplitude before applying the curve inequality.
- Theorem 9 uses an odd perturbation of an optimal posterior and a weighted energy inequality to derive the reciprocal-density obstruction. The conclusion excludes purely singular source laws but does not rule out a singular component.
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

[PDF](../../preprints/diameter-partitions-permutation-orbits-v2.pdf) · [HTML](../../reading/diameter-partitions-permutation-orbits-v2/index.html) · [Notes](../../notes/diameter-partitions-permutation-orbits/index.html)

## History

- 1 January 2027 · v2: Added Sections 6–8 on the equality criterion, the lattice examples, the density obstruction and the modulation contrast.
- 1 January 2027 · v1: [Original PDF](../../preprints/diameter-partitions-permutation-orbits.pdf) · [Reader](../../reading/diameter-partitions-permutation-orbits/index.html) · [Notes](../../notes/diameter-partitions-permutation-orbits-v1-history/index.html)
