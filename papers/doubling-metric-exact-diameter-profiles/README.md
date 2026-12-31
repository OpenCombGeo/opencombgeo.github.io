# Exact diameter partition profiles of doubling metric spaces

[PDF](../../preprints/doubling-metric-exact-diameter-profiles.pdf) · [Read online](../../reading/doubling-metric-exact-diameter-profiles/index.html) · [Overview and history](../../notes/doubling-metric-exact-diameter-profiles/index.html)

How many pieces of a prescribed relative diameter are needed in a metric space with a given doubling constant? The exact maximum is determined at every scale. For strict bounds at dyadic scales, finite spaces with doubling constant two require half as many pieces in the worst case as compact ones. The article also gives sharp comparisons between the two doubling constants and determines the largest possible increase on passing to a subset.

## Scope and reproducibility

All results are proved analytically. The ball convention uses closed balls with centers in the space whose constant is being computed. The figure illustrates the midpoint and finite chain constructions; no computation is used as evidence. Run make_figure.py before compiling the paper.

Compile paper.tex with the supplied opencombgeo-journal.sty using sh compile.sh and XDG_CACHE_HOME set to a populated Tectonic cache, or use a compatible LaTeX environment. Generate the card preview with python3 -B make_figure.py (Matplotlib). Use python3 -B build_reader.py with Pandoc and lxml after compilation for the native MathML reader.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
