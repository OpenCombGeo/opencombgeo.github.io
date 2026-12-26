# Cylindrical partitions in Minkowski spaces

Alexander Tolmachev · 25 December 2026 · Significance: 4/5.

## Result and scope

Heppes and Kuperberg (2005, §5) asked whether the uniform Euclidean bound on the number of diameter-reducing cylinders extends to Minkowski spaces. This paper gives affirmative results for polytopal norms, positively curved (C^2) unit spheres, and finite intersections of such unit balls and symmetric slabs. In each case the cylinders may have any prescribed admissible line as axis (a direction containing no diameter). The polyhedral theorem also treats higher-dimensional axes.

For a polyhedral unit ball with (m) pairs of opposite facets, strict separation of projected opposite faces by hyperplanes gives a bound of (sum_{j=0}^{n-k}inom{m}{j}) for an admissible (k)-dimensional axis. The maximum over nonconstant-width bodies in the maximum norm is exactly (2^n-1), or (2^n-2) for centrally symmetric bodies. The curved-ball proof establishes a uniform angular exclusion using a mixed Hessian difference on a compact inner lens, then rotates an attained diameter direction into the prescribed missing direction while retaining control of the number of pieces. In every strictly convex norm the sharp centrally symmetric bound is (n).

The question for arbitrary Minkowski norms remains unresolved by these results. The classical Euclidean and arrangement theorems are explicitly credited. The proof does not assume the existence of constant-width completions in arbitrary normed spaces.

## Build and verification

Compile `paper.tex` with `pdflatex -no-shell-escape -halt-on-error paper.tex` three times, using the supplied journal style and both figure PDFs. A standard TeX Live installation with Latin Modern, AMS, needspace, geometry, hyperref, microtype, xcolor and graphics packages suffices. Both figures can be regenerated with `python make_figure.py` (NumPy and Matplotlib). This is an analytical result; no computational certificate is required for the proof.

The MathML reading edition is generated from the same source with `python build_reader.py` (Python 3, Pandoc 3.1 or later and lxml), using `card.json` and `reader.css`. Both figure PNGs accompany the reader. The checksums specify the exact edition.
