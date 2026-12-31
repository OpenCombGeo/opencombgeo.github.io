# Exact L₁ distortion of transportation cost spaces on cycles and complete bipartite graphs

[PDF](../../preprints/transportation-cost-graph-distortion.pdf) · [Read online](../../reading/transportation-cost-graph-distortion/index.html) · [Overview and history](../../notes/transportation-cost-graph-distortion/index.html)

What is the least L₁ embedding distortion of transportation cost spaces over cycles and complete bipartite graphs, and can it be computed exactly? An exact cut linear program applies to any connected weighted finite graph. We obtain exact formulas for cycles and two-hub graphs, distortion two for the geodesic circle, and a polynomial-size rational linear program for unweighted complete bipartite graphs. The target dimension is unrestricted, and the metric is on measures, not just vertices.

## Scope and reproducibility

The article studies the transportation cost and probability-measure spaces equipped with their transport metric, not just the vertex metric. Run python3 -B verify.py for the exact finite illustrations recorded in verification.log. These checks are not a proof or a general LP implementation. Generate figure-1.png before compiling; only the plotted values use floating-point arithmetic.

Compile paper.tex with the supplied opencombgeo-journal.sty using sh compile.sh and XDG_CACHE_HOME set to a populated Tectonic cache, or use a compatible LaTeX environment. Generate the card preview with python3 -B make_figure.py (Matplotlib). Use python3 -B build_reader.py with Pandoc and lxml after compilation for the native MathML reader.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
