# Antipodal illumination near the cube

Alexander Tolmachev, 27 December 2026.

The proof is analytic. It uses the detailed near-cube illumination construction of Livshyts and Tikhomirov, and the theorems of Sun and Vritsiou on exact 1-symmetry and, in dimension four, unconditional symmetry for the compactness corollary. It does not assert the unrestricted Lassak conjecture or its three-dimensional near-cube case. There is no computational certificate.

## Reproduction

1. Run `python3 make_figure.py` with Matplotlib and NumPy installed. The figure is the Hamming graph on the two or three signs transverse to a cube edge, with the two closed radius-one neighborhoods marked. It is an illustration, not experimental evidence.
2. In a TeX Live installation run `pdflatex paper.tex` until references stabilize, keeping `opencombgeo-journal.sty` and the generated `figure-1.pdf` alongside it.
3. Run `python3 build_reader.py`. The script uses Pandoc and Python lxml to translate TeX into native MathML; reference numbers are taken from `paper.aux`. It requires `card.json` and `reader.css` and writes `index.html` and `citation.bib`.

The reader is deployed at the relative URL in the card, next to its PNG. Its shared mathematical typography and reader script are served from the collection’s existing assets. The two integration records describe checked card formula spans and excerpts taken from this exact reader.
