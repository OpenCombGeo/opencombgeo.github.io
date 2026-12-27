# The arithmetic of Banach–Mazur distance between polygons

Alexander Tolmachev, OpenCombGeo, 27 December 2026.

- `paper.tex` and `paper.pdf`: full source and final paper. Compile with PDFLaTeX, using the included `opencombgeo-journal.sty`, and run a second time for cross-references.
- `make_figure.py`: regenerates the explanatory illustration using Python, NumPy and Matplotlib. The supplied vector and raster figures are ready to use; their rendering is not part of the mathematical certificate.
- `verification.zip`: exact, standard-library Python proof checker for the irrational distance between two integral hexagons, with a separate reproducibility README. Extract and run `python3 -B -O verify.py`. The two general structural theorems are analytic.
- `index.html`, `reader.css`, `build_reader.py`, and `citation.bib`: complete reader and bibliography. To regenerate the reader, compile the paper first, then run `python3 build_reader.py` with Pandoc and lxml installed.
- `card.json` and the two `integration/` sidecars: collection card, verified math spans, and reader-bound note excerpts. The figure, PDF, source, reader and certificate use the collection's stable public routes.
- `SHA256SUMS`: per-file integrity manifest.

The quadratic degree is sharp in the plane without symmetry; central symmetry of both polygons guarantees a map in the original coordinate field. No assertion is made for higher dimensions.
