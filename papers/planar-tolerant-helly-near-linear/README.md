# A near-linear bound for Helly's theorem with tolerance in the plane

[PDF](../../preprints/planar-tolerant-helly-near-linear.pdf) · [Read online](../../reading/planar-tolerant-helly-near-linear/index.html) · [Overview and history](../../notes/planar-tolerant-helly-near-linear/index.html)

How large a subfamily must be tested to guarantee that all but t members of a planar convex family have a common point, and how large can its maximum depth be without a member containing every maximum-depth point? The planar Helly number with tolerance t is at most O((t+1) log(t+2)), improving the earlier quadratic upper bound. The proof uses a geometric estimate for maximum-depth points of a convex family. Whether a linear upper bound suffices remains open.

## Scope and reproducibility

The proof is analytic. The schematic uses a regular arc for illustration only; the proof permits arbitrary convex-position representatives and uses no spacing hypothesis. Run make_figure.py to create the diagram before compiling. The estimate does not give the optimal linear order or replace small-parameter results.

Compile paper.tex with the supplied opencombgeo-journal.sty using sh compile.sh and XDG_CACHE_HOME set to a populated Tectonic cache, or use a compatible LaTeX environment. Generate the card preview with python3 -B make_figure.py (Matplotlib). Use python3 -B build_reader.py with Pandoc and lxml after compilation for the native MathML reader.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
