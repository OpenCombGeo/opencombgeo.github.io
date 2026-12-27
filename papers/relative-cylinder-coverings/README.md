# Strict lower bounds for relative cylinder coverings

Alexander Tolmachev, 27 December 2026.

The first theorem improves the Rogers–Shephard/Bezdek–Litvak covering bound for every convex body in each fixed dimension. A single probability density works for mixed dimensions of the cylinder axes. The second theorem gives stronger bounds for line axes: 5/14 for a tetrahedron, and a constant times the inverse three-quarter power of the dimension for simplices and two symmetry classes. The small universal improvement is not the latter asymptotic estimate. Neither the best universal constant nor the optimal order is determined.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figure-1.pdf` are the complete LaTeX source inputs. Run `pdflatex -halt-on-error paper.tex` twice from this directory. The supplied `paper.pdf` is the typeset article; rebuilding can change PDF creation metadata without changing the mathematics.
- `make_figure.py` recreates `figure-1.pdf` and `figure-1.png` with Python 3, Matplotlib, and NumPy. The two-panel illustration is schematic and no argument depends on its coordinates.
- `build_reader.py` regenerates `index.html` and `citation.bib` with Pandoc and Python 3/lxml; run it after the TeX passes so that `paper.aux` contains the reference numbers. The `reader.css` source is embedded in the resulting native-MathML reader. The PNG is its only local image.
- `card.json` supplies the article metadata. `integration/card_math_spans.json` pins the displayed formulas in the card; `integration/note_public_excerpts.json` contains excerpts taken only from this reader, with resolvable local theorem and citation anchors. In the collection the PDF belongs at `preprints/relative-cylinder-coverings.pdf`, the reader and PNG at `reading/relative-cylinder-coverings/`, and the sources at `papers/relative-cylinder-coverings/`.
- Paper, card, and reader report the same mathematics. No search data, optimization output, certificate, or private dependency is required to reproduce the proofs.
- Run `sha256sum -c SHA256SUMS.txt` in the unpacked directory to check the distributed file bytes.
