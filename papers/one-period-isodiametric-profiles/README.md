# Exact isodiametric profiles of cylinders with one circular factor

Alexander Tolmachev, 27 December 2026.

The manuscript gives exact maximal volumes and attaining ball-fiber profiles on a circle times any finite-dimensional normed vector space, for any absolute product norm. The same theorem holds with real hyperbolic factor at every finite diameter and spherical factor strictly below that sphere's diameter. Rectangular normed tori before the second half-period are included. Prior circle compression, the constant-curvature rearrangement theorem, and the complete square-torus area solution are credited.

- `paper.tex`, `opencombgeo-journal.sty`: self-contained LaTeX source (compile twice with `pdflatex paper.tex`).
- `figure.py`, `figure-1.png`: illustrative profiles and volume ratios; regenerate using Python 3, NumPy and Matplotlib. The proofs are analytical and do not depend on numerical quadrature.
- `build_reader.py`, `reader.css`: native MathML reading edition generated with Pandoc and lxml from the same LaTeX source.
- `card.json`, `citation.bib`: publication metadata and standalone citation.
