# Linear dimension bounds for complete bipartite ball graphs — version 2

Alexander Tolmachev, 30 December 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

This edition retains the first results on linear dimension bounds and adds the exact congruent-radius hyperbolic extension of Maehara’s Euclidean spherical-code laws for smaller parts of size two and three, including the known strict star case, a radius transition and general unbalanced dimension comparisons. The exact general balanced value remains open. See [the preceding edition](../../preprints/linear-dimension-complete-bipartite-ball-graphs.pdf), the [current PDF](../../preprints/linear-dimension-complete-bipartite-ball-graphs-v2.pdf), and the [result history](../../notes/linear-dimension-complete-bipartite-ball-graphs/index.html#history).

The proofs are analytic. The figure illustrates the normal/tangential feasible locus. With Python 3, NumPy, Matplotlib, lxml, Pandoc (native MathML) and standard Tectonic, use:

    export SOURCE_DATE_EPOCH=1798588800
    export FORCE_SOURCE_DATE=1
    export MPLCONFIGDIR="$(mktemp -d)"
    export XDG_CACHE_HOME=/path/to/writable/tectonic-cache
    python3 -B make_figure.py
    sh compile.sh

The native HTML proof is in the public reading directory. The reader generation script uses the article's actual auxiliary labels and corresponding bibliographic metadata. No human verification or Lean formalization is claimed.
