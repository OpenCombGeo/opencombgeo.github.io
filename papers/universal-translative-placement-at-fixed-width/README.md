# Universal translative placement in bodies of given width

Alexander Tolmachev, 27 December 2026.

The proof is analytic. No data, solver, numerical certificate, or private repository is needed. A finite-dimensional balanced-support formula applies to any norm; the regular-simplex contact characterization applies to Euclidean space. The planar discussion distinguishes classical stretch, inscribed-square and triangular covering results from the all-dimensional statements.

* **Read:** `paper.pdf` or `index.html`. The latter contains native MathML; the collection provides the optional shared typography and navigation script. Notes, figures, citation and the reader are linked with the same article slug as on the collection site.
* **Build the manuscript:** `pdflatex paper.tex` at least twice from this directory. The supplied `opencombgeo-journal.sty` is the project style. Figures are already supplied as vector PDF and as PNG for the reader.
* **Regenerate the figure (optional):** run `python3 make_figure.py` with NumPy and Matplotlib. The first panel intersects three supporting lines from the Fermat point of a right isosceles terminal triple. The second projects the four alternating vertices of a cube. Neither construction is needed as an assumption of the proof.
* **Regenerate the reader:** after LaTeX has written `paper.aux`, run `python3 build_reader.py` with Pandoc and Python lxml installed. The command produces `index.html` and `citation.bib` from the exact manuscript and card.
* **Collection integration:** `card.json` contains the public summary and literature history. `integration/note_public_excerpts.json` binds the Notes excerpts to the reader; `integration/card_math_spans.json` records the card formula spans. The card is in ordinary language. `SHA256SUMS` covers the source, figure, PDF, reader and their integration payloads.
