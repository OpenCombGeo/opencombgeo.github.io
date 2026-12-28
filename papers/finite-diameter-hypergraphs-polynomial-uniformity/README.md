# Finite diameter hypergraphs of polynomially growing uniformity

Alexander Tolmachev, 27 December 2026. OpenCombGeo.

For every fixed A > 0, there are positive constants delta and B such that, in every sufficiently large dimension d, one finite diameter-one set of at most d^B points needs at least d^A colors to avoid a monochromatic simplex of full diameter, simultaneously for each integer order from 2 through floor(d^delta). The construction takes disjunctive powers of a fixed sign orthogonality graph and realizes them exactly with tensors and rank-one projectors. The novelty is the growing-uniformity finite arbitrary-coloring assertion. The fixed-uniformity result of Frankl, Pach, Reiher and Rödl, stronger compact-set bounds for the enclosing-ball variant, and the graph amplification and intersection methods are prior and credited in the manuscript. No improvement of ordinary Borsuk bounds is claimed.

The proof is analytical and does not rely on code, search or numerical evidence. The figure illustrates the join of neighboring fibers and the tensor/projector distance identity.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: full LaTeX source and figure; `paper.pdf`: compiled manuscript.
- `make_figure.py`: generates both figure formats, using Python 3, NumPy and Matplotlib.
- `build_reader.py`, `reader.css`, `index.html`, `citation.bib`: source-derived full reader, native MathML and citation.
- `card.json`, `history-labels.json`, `build_integration.py`, `integration/`: result card, exact history titles, and two inputs for the site's shared template for Notes and formula rendering.

Run `python3 make_figure.py`, then `pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex` twice, then `python3 build_reader.py` and `python3 build_integration.py` (Pandoc and Python lxml). Two LaTeX passes resolve numbered equations, theorem references and bibliography. The standalone reader and card use the site's shared assets; these scripts do not enable or deploy a site. Verify distributed files using `sha256sum -c SHA256SUMS.txt`.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
