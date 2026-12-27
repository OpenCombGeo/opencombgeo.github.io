# Local and global independence densities for integral distances

Alexander Tolmachev, 27 December 2026.

This paper characterizes the local-versus-global density limits for polyhedral norms and integral forbidden distances. For circuit norms at a prime modulus it gives an additive-arithmetic criterion for the local density and ordinary fractional chromatic number, and an exact product law for maximum sums. The earlier global continuous-frequency criterion and the ordinary hexagonal classification are explicitly credited. The arithmetic classification for composite moduli and for arbitrary dependent facet systems is not claimed.

## Files
- `paper.tex`, `opencombgeo-journal.sty`: complete LaTeX proof.
- `make_figure.py`, `figure-1.pdf`, `figure-1.png`: illustration of the exact density and ratio formulas.
- `build_reader.py`, `reader.css`: native MathML reader and typography.
- `card.json`, `citation.bib`: collection card and citation.

The proof is analytical; there is no computational certificate or numerical optimization dependency. Run `python3 make_figure.py` (Python 3, NumPy and Matplotlib) to regenerate the illustration. Compile `paper.tex` three times with pdfLaTeX, disabling shell escape. Run `python3 build_reader.py` (Pandoc and lxml) to generate the native MathML reader. Shared site typography and reading scripts are provided by the public site assets.
