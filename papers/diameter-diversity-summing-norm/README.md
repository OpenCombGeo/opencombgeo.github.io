# Sharp coordinate-range embeddings of diameter diversities

Alexander Tolmachev, 26 December 2026.

The paper proves the exact identity between the worst-case finite-subset distortion of a fixed normed space, using diameter and coordinate-range diversities, and the absolutely s-summing norm of its identity. The target dimension and the maps are unrestricted. For Euclidean spaces it yields the exact mean-width constant at s=1, and its general s counterpart. Classical summing theory, established width constructions and general n-point bounds are credited separately; the contribution is the lower bound against all nonlinear finite-subset embeddings.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib) to reproduce the vector PDF and preview PNG, evaluated directly from the explicit gamma formula.
- Run `pdflatex paper.tex` twice, or until references stabilize, on a LaTeX installation with the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The figure uses only the analytic formula in the paper. No numerical optimization, empirical estimate or additional data is needed. All reference links are public bibliographic or open preprint links.
