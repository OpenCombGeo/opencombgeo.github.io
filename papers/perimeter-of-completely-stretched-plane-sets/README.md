# The perimeter of completely stretched plane sets

Alexander Tolmachev, 27 December 2026.

This is an analytic proof of Lillington’s conjecture for arbitrary completely stretched convex sets in the Euclidean plane. It does not assume smoothness. The concluding compactness argument explains why no larger uniform factor holds. The proof requires no data, external computation, private manuscript, or numerical certificate.

* **Read:** open `paper.pdf` or `index.html`. The latter contains native MathML. The source and a vector and raster version of the mathematical figure are included.
* **Build the paper:** run `pdflatex paper.tex` at least twice with the included `opencombgeo-journal.sty`.
* **Regenerate the figure (optional):** run `python3 make_figure.py` with NumPy and Matplotlib. The left panel plots the support envelope and the translated isosceles triangle for a half-angle of 22 degrees. The right panel plots the five partial sums used in the proof for an illustrative pair of active-triangle directions; it is not a hypothetical counterexample.
* **Regenerate the reader:** after compilation, run `python3 build_reader.py` with Pandoc and Python lxml installed. The generator produces `index.html` and `citation.bib` from the exact paper, cross-references, and `card.json`. On the collection site the shared math styles, script and links to the overview and PDF use the same article slug.
* **Integration:** `card.json` holds the public summary and literature history. `integration/note_public_excerpts.json` binds the overview to the reading edition. The card is in ordinary text and needs no inline math spans. Source, PDF, figure, reading edition and integration files are covered by `SHA256SUMS`.
