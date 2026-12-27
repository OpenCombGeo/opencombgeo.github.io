# Separated points in a high-dimensional Reuleaux simplex

Alexander Tolmachev, 27 December 2026. OpenCombGeo.

Let a regular simplex of edge length one have N vertices in dimension N−1. Its Reuleaux simplex is the intersection of the unit balls centered at those vertices. After the original vertices are excluded, at most floor(N/2) points can have all their mutual distances at least one, provided N ≥ 2^320. The known paired construction attains the bound. This implies Kupavskii and Polyanskii's Conjecture 11 for all sufficiently large dimensions. It does not settle the conjecture in every dimension or the arbitrary two-color version of the distance problem of Morić and Pach.

The upper bound is analytic; it does not depend on a search, a code-generated certificate, or the figure. The figure's left panel projects a regular tetrahedron and a paired packing into the plane; Euclidean distances in space need not equal projected distances. The right panel illustrates the support assignment used in the proof. The public literature in the paper credits the conjecture, the matching construction, the four-dimensional antecedent, and the distance-deficit identities.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: full LaTeX source and figure; `paper.pdf`: compiled manuscript.
- `make_figure.py`: generates both `figure-1.pdf` and `figure-1.png` from the exact coordinates printed in the script. Requires Python 3, NumPy and Matplotlib.
- `build_reader.py`, `reader.css`, `index.html`, `citation.bib`: source-derived HTML reader, native MathML and citation.
- `card.json`, `history-labels.json`, `build_integration.py`, `integration/`: result card, exact citation labels, and the two inputs used by the shared site template for Notes and formula rendering.

From this directory, run `python3 make_figure.py`, then `pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex` twice, then `python3 build_reader.py` and `python3 build_integration.py` (Pandoc and Python lxml). The second LaTeX pass resolves equation, theorem and bibliography references. The public card and reader use the site's shared assets; they do not enable or deploy a site. To verify the distributed files, use `sha256sum -c SHA256SUMS.txt`.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
