# Big lines and convex polygons with linear collinearity dependence

[PDF](../../preprints/big-line-convex-polygon-linear-collinearity.pdf) · [Read online](../../reading/big-line-convex-polygon-linear-collinearity/index.html) · [Overview and history](../../notes/big-line-convex-polygon-linear-collinearity/index.html)

What is the correct joint dependence of the generalized Erdős–Szekeres number on the polygon size and the maximum permitted collinearity? The dependence on collinearity is linear, with the leading exponential dependence on polygon size and only a polynomial factor in that size. The elementary joint downset proof first removes the quadratic collinearity loss. The stronger proof extends the Hu–Shao–Shen rank-path reduction to bounded collinearity using weak sweeps, complementary bounds at two thresholds, grouping in weak levels and the two vertical orientations. The newest general-position bound itself is not improved, and the exact Erdős–Szekeres conjecture is not claimed.

## Scope and reproducibility

Both proofs are analytic. The elementary argument uses the support-region construction of Conlon and coauthors. Read the second argument alongside Hu, Shao and Shen, arXiv:2612.37321v1. We prove the modifications needed for collinear points, relying on the indicated unchanged arguments of that preprint. The illustration is not a computational certificate.

Compile paper.tex with the supplied opencombgeo-journal.sty using sh compile.sh and XDG_CACHE_HOME set to a populated Tectonic cache, or use a compatible LaTeX environment. Generate the card preview with python3 -B make_figure.py (Inkscape with DejaVu Sans). Use python3 -B build_reader.py with Pandoc and lxml after compilation for the native MathML reader.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
