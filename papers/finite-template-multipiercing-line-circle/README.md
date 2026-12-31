# Finite Helly witnesses for multipiercing on the line and circle

[PDF](../../preprints/finite-template-multipiercing-line-circle.pdf) · [Read online](../../reading/finite-template-multipiercing-line-circle/index.html) · [Overview and history](../../notes/finite-template-multipiercing-line-circle/index.html)

Do translates of a fixed finite collection of one-dimensional interval templates have a finite Helly number for k-pierceability, and what are the exact critical configurations for congruent circular arcs? Every fixed finite menu of interval templates admits finite witnesses for all fixed labeled monotone multipiercing requirements, even with arbitrary real endpoints and open or half-open intervals. On the circle, every deletion-critical configuration of congruent closed arcs is characterized by its consecutive gap windows, and its maximum possible cardinality is determined exactly. The circular theorem gives an explicit lower bound for two-interval templates on the line; no shape-independent bound or exact line value is claimed.

## Scope and reproducibility

The proofs are analytic. The drawing is illustrative, not a certificate. The finite bound is not sharp in general. The exact critical-size theorem concerns congruent closed circular arcs, not all translates on the real line.

Compile paper.tex with the supplied opencombgeo-journal.sty using sh compile.sh and XDG_CACHE_HOME set to a populated Tectonic cache, or use a compatible LaTeX environment. Generate the card preview with python3 -B make_figure.py (Inkscape with DejaVu Sans). Use python3 -B build_reader.py with Pandoc and lxml after compilation for the native MathML reader.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
