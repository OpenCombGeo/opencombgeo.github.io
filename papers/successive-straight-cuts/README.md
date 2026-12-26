# The asymptotic cost of successive straight cuts
Alexander Tolmachev, 25 December 2026.

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source.
- `paper.pdf`: compiled manuscript.
- `make_figure.py`: reproducible illustration used in the PDF and card.
- `index.html`, `reader.css`, `build_reader.py`, `figure-1.png`: accessible native-MathML reading edition, generated from the same TeX source.
- `card.json`: result catalogue metadata.

Run `python3 make_figure.py` (Matplotlib and NumPy), then `pdflatex -halt-on-error paper.tex` twice on a normal TeX Live installation. Run `python3 build_reader.py` with Pandoc and lxml to rebuild the HTML. The estimates use analytic proofs; no computational theorem certificate is required. The few rational inequalities in Lemma 4 can be checked directly from the displayed table. The precise diameter coefficient is not claimed to be optimal. The radius theorem extends a classical globally separable bound, explicitly credited; the noncentral counterexample concerns finite successive subdivisions by pieces fitting congruent copies, not arbitrary affine images.
