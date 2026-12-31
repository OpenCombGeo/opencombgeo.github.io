# Sparse resolving sets at optimal relative separation in Cartesian powers

[PDF](../../preprints/sparse-cartesian-endpoint-resolving-sets.pdf) · [Read online](../../reading/sparse-cartesian-endpoint-resolving-sets/index.html) · [Overview and history](../../notes/sparse-cartesian-endpoint-resolving-sets/index.html)

How many distinct landmarks are needed in Cartesian powers of a graph if every pair of vertices must be distinguished by at least the limiting optimal fraction of landmarks? A convex criterion gives a support dichotomy: under a strict two-coordinate gap, the least cardinality has order n/log n; otherwise every attaining distribution needs linearly many support points, and a rational optimizing law gives a matching linear construction. Thus the exact endpoint changes order between ternary and larger Hamming alphabets. Star powers have linear endpoint sets and forced pairwise independent leaf marginals for stars with at least three leaves. We determine the exact fractional metric dimension of every Cartesian power of pineapple graphs with at least two pendant and two noncentral clique vertices; all their limits are irrational. A polynomial-size distinct endpoint construction holds without rationality. Exact leading cardinality constants are not claimed.

## Scope and reproducibility

The paper addresses the smallest support at the limiting optimal separation, not the sharp leading cardinality constant. For the pineapple family it separately determines the exact weighted fractional metric dimension of every Cartesian power. The proofs are analytic. Run python3 -B verify.py without optimization to check five-vertex irrational arithmetic, exact exceptional-square primal and dual tables, a composite-alphabet strength-two array and balanced-sign correlations. These are finite checks, not proofs of asymptotic statements.

Compile paper.tex with the supplied opencombgeo-journal.sty using sh compile.sh and XDG_CACHE_HOME set to a populated Tectonic cache, or use a compatible LaTeX environment. Generate the card preview with python3 -B make_figure.py (Inkscape with DejaVu Sans). Use python3 -B build_reader.py with Pandoc and lxml after compilation for the native MathML reader.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
