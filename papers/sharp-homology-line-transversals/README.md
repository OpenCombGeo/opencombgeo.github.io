# Universality and Sharp Homological Bounds for Line Transversals

Alexander Tolmachev, 1 January 2027.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Every nonempty compact subset of n-space (n ≥ 1) is homeomorphic to the space of line transversals of n+3 disjoint compact convex sets in dimension n+2. For compact semialgebraic sets this yields realization up to homotopy by bounded open convex sets. For m ≥ 4 disjoint nonempty open convex sets in dimension d ≥ 3, reduced homology vanishes above degree min{d−3, m−4}. Congruent open cubes realize a sphere of exactly that dimension up to homotopy.

## Reading and checking the argument

- Keep the order of intersection fixed up to reversal. The slope and hitting-time descriptions both use open incidences with convex fibers.
- Check the reduction to a minimal relation in the direction argument, then the effect of projective transformations fixing the endpoints in the time argument. The two upper bounds are independent.
- In the cube construction, infeasibility is equivalent to a positive relation. The excluded tuples locally form a three-dimensional manifold. The radial argument keeps all time windows of the same size, as required for congruent cubes.
- The compact semialgebraic case uses a triangulated distance function. The unrestricted compact realization is a homeomorphism statement, distinct from realization up to homotopy after thickening.
- For the full-dimensional realization, compare the two bounds for the signed height at the last hit. They force every slack to vanish. Six arbitrary compact convex bodies in dimension five can have unbounded singular homology degrees; the compact upper bound needs the semialgebraic hypothesis here.
- The final section checks the homotopy type of the earlier Jiang–Tancer examples and discusses higher-dimensional flats. No matching upper bound for higher-dimensional flats is asserted.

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

[PDF](../../preprints/sharp-homology-line-transversals.pdf) · [HTML](../../reading/sharp-homology-line-transversals/index.html) · [Notes](../../notes/sharp-homology-line-transversals/index.html)
