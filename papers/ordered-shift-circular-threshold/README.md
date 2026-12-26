# Circular chromatic thresholds for ordered shift graphs and unidirectional box contacts

Alexander Tolmachev, 26 December 2026.

The article resolves the exact circular chromatic threshold in Problem 36 of Gonçalves, Limouzy and Ochem, and gives a general ordered-shift homomorphism theorem and explicit sparse obstructions. All results are proved analytically; the figure is explanatory.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib) to regenerate the explanatory vector PDF and preview PNG.
- Run `pdflatex paper.tex` until the references stabilize, on a standard LaTeX installation with the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

No external data or search program is necessary for the proofs. All linked literature is public.
