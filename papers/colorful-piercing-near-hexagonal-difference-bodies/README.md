# Three-point piercing near an affine-regular hexagonal difference body

Alexander Tolmachev, 27 December 2026.

## Verify the proof certificate

Extract `verification.zip`; it contains `verify.py`, `geometry.py`, `exact-fullcollar.json` and a README describing the data. In that directory run `python3 -B verify.py` using Python 3.9 or later, without `-O`. No external libraries or network are needed. The expected output reports 132 tetrahedra and 119 exact witnesses. The checked certificate is the proof of the three-parameter cube-section covering assertion; the paper explains interpolation and the analytic passage to general convex bodies. The asymmetry-dependent neighborhood does not resolve the general conjecture.

## Reproduce the article and reader

1. Keep `verification.zip` alongside `make_figure.py`; with Python 3.9 or later and Matplotlib installed, run `python3 make_figure.py`. Both panels are extracted from the included exact witnesses at tetrahedral barycenters. This creates a vector PDF figure and a corresponding reader PNG. It does not modify the proof certificate.
2. With the provided journal style, figure PDF and a standard TeX Live installation, run `pdflatex paper.tex` until cross-references stabilize.
3. Run `python3 build_reader.py` with Pandoc and Python lxml installed. This generates the native-MathML reader and standalone BibTeX, using the LaTeX reference numbers in `paper.aux` and the metadata in `card.json`.

The site places the verification archive at the exact `archive` path in `card.json` and the PNG next to the reader. The two integration records contain exact-reader excerpts for the result note and the checked mathematical spans for the card. The site provides its shared typography and reader script.
