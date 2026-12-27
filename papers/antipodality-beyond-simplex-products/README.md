# Higher-rank antipodality beyond products of simplices

Alexander Tolmachev · 27 December 2026

This is a self-contained two-regime comparison for full products of simplices versus higher-rank antipodal configurations. No numerical certificate, data download or private material is required. The illustration explains a barycentric margin and coordinate collisions; it does not supply evidence for the bounds.

## Reproducing the materials

1. Run `python3 make_figure.py` with NumPy and Matplotlib to regenerate `figure-1.pdf` and `figure-1.png`. Both files are supplied.
2. Run `pdflatex -halt-on-error paper.tex` twice, or until cross-references stabilize. A standard TeX Live installation with Latin Modern, AMS and microtype is sufficient.
3. With Pandoc and Python lxml installed, run `python3 build_reader.py` to derive the MathML text and standalone BibTeX entry from the same TeX source, using numbering from `paper.aux`.
4. Read `index.html` beside `figure-1.png`. The reader uses the collection's shared math typography and reflow assets, with native MathML as a fallback. Normal collection paths place the PDF at `preprints/antipodality-beyond-simplex-products.pdf`, the reader and diagram at `reading/antipodality-beyond-simplex-products/`, and the sources at `papers/antipodality-beyond-simplex-products/`.
5. The files `integration/card_math_spans.json` and `integration/note_public_excerpts.json` supply the reviewed card notation and reader-derived overview excerpts. Merge those individual entries into the site's matching catalogs; do not overwrite unrelated records. The artifact has no site-deployment workflow and does not change public settings.

