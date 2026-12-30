# Linear dimension bounds for complete bipartite ball graphs

Alexander Tolmachev, December 30, 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

This note proves linear dimension lower bounds for balanced complete bipartite ball intersection graphs. It treats each prescribed common hyperbolic radius and, via a shared Lorentzian separation lemma, the arbitrary-radius Euclidean/hyperbolic model. For congruent hyperbolic balls the lower bound is n+1 for K_nn, n≥3; upper bound n−1+ceil(n/2). It does not determine the exact general balanced dimension. The stronger lower bound is not asserted for variable radii.

## Reproduction

The proofs are entirely analytic. The included figure illustrates the feasible region in spatial coordinates, rather than constituting a computational certificate. With Python 3, NumPy, Matplotlib, lxml, Pandoc (native MathML) and standard Tectonic, run from the source directory:

    export SOURCE_DATE_EPOCH=1798588800
    export FORCE_SOURCE_DATE=1
    export XDG_CACHE_HOME=/path/to/your/normal/tectonic/cache
    export MPLCONFIGDIR="$PWD/mpl"
    python3 -B make_figure.py
    sh compile.sh
    python3 -B build_reader.py

The tested TeX engine is Tectonic 0.17.0, which reruns LaTeX until auxiliary files stabilize. Tectonic may need its standard public TeX bundle on the first run. The native MathML reader uses the actual LaTeX auxiliary labels. The included checksums bind the exact manuscript and derived outputs. No human verification or Lean formalization is claimed.

The separate build_integration.py prepares reviewed formula spans and reader excerpts with the current public presentation tools. The author_fixture.py reproduces an isolated Notes preview for this manuscript using the checked canonical site fixture; this is not a production release plan. The Notes preview is a review aid rather than a deployed Notes payload.
