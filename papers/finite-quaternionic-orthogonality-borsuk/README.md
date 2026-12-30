# Finite quaternionic orthogonality graphs and Borsuk's problem

Alexander Tolmachev, December 30, 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

For quaternionic dimension at least 17, the infimum of independence ratios of finite sets of distinct rational quaternionic lines equals the measurable projective independence density. The proof transfers exact quaternionic perpendicularity using a four-frequency Fourier integral, a profinite noncommutative congruence group and a Hurwitz-order primitivity argument. In Euclidean dimension 2n²−n−1 it gives a finite Borsuk lower bound of floor(4^(n−1)/n)+1, and hence finite asymptotic lower base 2^(√2) on the square-root-dimension scale. It does not assert equality of the finite and unrestricted Borsuk numbers generally, or improve the known smallest finite counterexample dimension.

## Reproduction

The mathematics is entirely analytic: it does not depend on computational searches or numerical certificates. The proof is self-contained except for the cited prior projective cap theorem. The two successive weak limits are existence arguments and do not provide a practical point count. The included figure is an explanatory real two-coordinate slice of the projector map, not an enumerated Borsuk configuration.

With Python 3, NumPy, Matplotlib, lxml, Pandoc (native MathML) and standard Tectonic, run from the source directory:

    export SOURCE_DATE_EPOCH=1798588800
    export FORCE_SOURCE_DATE=1
    export XDG_CACHE_HOME=/path/to/your/normal/writable/tectonic/cache
    export MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    python3 -B build_reader.py

The tested TeX engine is Tectonic 0.17.0, which reruns LaTeX until auxiliary files stabilize. Tectonic may need its standard public TeX bundle on the first run. The native MathML reader uses actual LaTeX auxiliary labels. The included checksums bind the exact manuscript and derived outputs. No human verification or Lean formalization is claimed.

The separate build_integration.py prepares reviewed formula spans and reader excerpts with the current public presentation tools. The author_fixture.py reproduces an isolated Notes preview for this manuscript using the checked canonical site fixture; this is not a production release plan. The Notes preview is a review aid rather than a deployed Notes payload.
