# Finite tests for unavoidable arrangements of pseudolines and pseudocircles

[PDF](../../preprints/packable-k-arrangements-finite-tests.pdf) · [Read online](../../reading/packable-k-arrangements-finite-tests/index.html) · [Overview and history](../../notes/packable-k-arrangements-finite-tests/index.html)

Which simple k-arrangements of pseudolines and pseudocircles are unavoidable in the Ramsey sense? A signed pattern on three ordered curves generates unavoidable arrangements of all sizes precisely when its crossing orders are consistent and its four-curve map has genus zero. The four-curve test uses Jandhyala’s recent preprint. The published graph-arrangement theorem already gives a five-curve test for circles and a four-curve test for lines. The classification is effective and gives an exponential upper bound with base 100 up to a polynomial factor in the number of crossings per pair.

## Scope and reproducibility

The argument is analytic. The classification algorithm is mathematical, not an implemented enumerator. The diagram shows homogeneous arrangements of lines and circles. No closed formula for meander numbers is asserted.

Compile paper.tex with the supplied opencombgeo-journal.sty using sh compile.sh and XDG_CACHE_HOME set to a populated Tectonic cache, or use a compatible LaTeX environment. Generate the card preview with python3 -B make_figure.py (NumPy and Matplotlib with DejaVu Sans). Use python3 -B build_reader.py with Pandoc and lxml after compilation for the native MathML reader.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
