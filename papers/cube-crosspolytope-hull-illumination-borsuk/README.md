# Fractional illumination and strict diameter covers of cube–cross-polytope hulls

**Alexander Tolmachev, 28 December 2026.** OpenCombGeo research note, significance 3/5. This archive is a self-contained English manuscript and additive site integration package, not a publication action.

## Result and scope

For the convex hull of the signed coordinate unit vectors and a cube of half-side 1/t, with 1 ≤ t ≤ n, the note determines the exact fractional illumination and fractional strict Borsuk numbers of that single own-norm ball. It gives exact ordinary values for 1 < t < 2, t = 2, and a range near t = n; an explicit 9/10 diameter cover at t = 2; and fixed-parameter order estimates and two asymptotically sharp Hamming-code subsequences. The t = 2 hull is the Voronoi region of the D-series root lattice. The compact vertex transfer, rational LP, maximum binary anticode theorem, and perfect Hamming codes are classical. The low-dimensional planar, rhombic dodecahedron, and 24-cell results are prior. Eriksson's December 25 paper concerns the dual intersections, not these hulls. The 24-cell has a stronger prior homothetic contraction bound. No ambient Borsuk number, all-parameter ordinary exact count, optimal contraction, general illumination conjecture, or original coding-theory method is claimed.

## Files and rebuilding

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source and figure; `paper.pdf`: eight-page compiled note.
- `make_figure.py`: reproducible analytic two-panel figure, including the fractional phase diagram for n=8; `figure-1.png`: reader/card preview. This is an illustration, not a proof certificate. No computational certificate is required for the analytical proofs.
- `index.html`, `reader.css`, `build_reader.py`: full native HTML/MathML reader generated from the source with Pandoc, numbered equation/statement anchors, figure and citation panel.
- `card.json`, `citation.bib`, `history-labels.json`, `build_integration.py`, and `integration/`: exact additive card and canonical Notes reader excerpts and literal formula spans, including the prior-work links.
- `release-manifest.json`, `SHA256SUMS.txt`: integrity and integration metadata.

To regenerate from this directory, install Python 3, Matplotlib, NumPy, Pandoc, lxml, and a standard LaTeX distribution with packages listed in `opencombgeo-journal.sty`. Run:

```sh
python make_figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python build_reader.py
python build_integration.py
sha256sum -c SHA256SUMS.txt
```

The PDF binary can differ in timestamps or trailer identifiers on another LaTeX installation; the rendered pages and extracted mathematical text should match. Reader and integration regeneration use the `.aux` numbering from the TeX build. The HTML has relative links for the designated public site tree. The card math spans preserve exact literal source text under the canonical OpenCombGeo parser. The reader and Notes retain native MathML derived directly from LaTeX; the figure and bibliography are included.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
