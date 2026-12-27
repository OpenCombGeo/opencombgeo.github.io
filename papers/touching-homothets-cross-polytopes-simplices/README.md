# Touching homothets of cross-polytopes and simplices

The article bounds touching positive homothets of a fixed cross-polytope or simplex in any dimension. The scales may vary. Known equal-radius constructions give the matching order for cross-polytopes and, by transfer, for simplex translates. The article does not assert the Bezdek–Pach conjecture for all convex bodies or determine the optimal leading constant. All proofs are analytical; there is no computational certificate or external dataset.

## Reproducing the documents

1. Run `python3 make_figure.py` with Matplotlib to regenerate the vector figure and PNG preview. The left panel shows singleton coordinate gaps; the right panel uses the first two barycentric coordinates of two triangles with one common point.
2. With pdfLaTeX, Latin Modern and standard AMS, graphics and hyperlink packages, run `pdflatex -no-shell-escape paper.tex` twice, keeping `opencombgeo-journal.sty` and `figure-1.pdf` beside the manuscript.
3. Run `python3 build_reader.py` using Pandoc and Python lxml to regenerate the native-MathML reader and citation. The reader uses the site's shared typography and reading script.

The integration sidecars bind card typography and Notes excerpts to the accepted materials. The manifest and checksum list bind the publication files.
