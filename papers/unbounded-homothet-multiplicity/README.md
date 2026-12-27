# Covering space with unbounded prescribed homothets

The paper proves a staggered-shell construction for prescribed unbounded
homothets. It gives sharp universal multiplicity d+1 in the centrally
symmetric, smooth and planar cases, and a general upper bound 2d−1
in dimension at least two. The proof is analytical and does not rely
on a numerical optimization or computational certificate.

## Files
- paper.tex: complete LaTeX source.
- opencombgeo-journal.sty: shared typesetting style.
- figure-1.pdf and figure-1.png: the schematic illustration.
- make_figure.py: reproducible geometry illustration (Python 3, NumPy,
  Matplotlib). Left: clipping a shell by the largest violated facet;
  right: the triangular index restriction. The picture does not claim
  to exhibit actual homothets or certify a numerical cover.
- build_reader.py and reader.css: source-to-native-MathML reader generator
  and styles (Python 3, lxml, Pandoc); the generated HTML is in the reading
  directory.
- card.json and citation.bib: public metadata.

Run `python3 make_figure.py`, followed by `pdflatex paper.tex` twice
(or three times for settled cross-references), with a standard LaTeX
installation. Run `python3 build_reader.py` from the directory with
the generated paper.aux to reproduce the HTML reader and bibliography.
Use links in the paper to find primary published references.

