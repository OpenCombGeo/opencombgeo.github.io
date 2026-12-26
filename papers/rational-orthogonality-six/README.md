# A nine-color lower bound for the six-dimensional rational sphere

Alexander Tolmachev, 25 December 2026. Part of OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry.

The graph of six coordinate axes and 120 rational half-rays has ordinary chromatic number nine and fractional chromatic number eight. Thus at least nine colors are required on the whole rational unit sphere in six ambient dimensions; we do not claim a matching upper bound there. The coordinate configuration is not new: it extends Mushtari's 2001 finite obstruction and lies in the 332-ray six-dimensional master of Pavičić and Megill (2018). The analytic weighted lower bound, ordinary-color obstruction, exact fractional coloring and finite ordinary upper bound are the contributions of this note.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, `paper.pdf`: manuscript and publication style.
- `verify_coloring.py`: exact standard-library verification of the nine-color certificate in Table 1, using twice the rational unit representatives. It checks all 7,875 unordered pairs, of which 1,875 are orthogonal. No computational assumption enters the lower bound or the fractional-color proof.
- `figure-1.pdf`, `figure-1.png`, `make_figure.py`: extremal omitted-support diagram (requires Matplotlib).
- `index.html`, `reader.css`, `build_reader.py`: native MathML reading edition (requires Pandoc and lxml).
- `card.json`: catalogue metadata.
- `SHA256SUMS`: checksums of the supplied article files.

Run `python3 verify_coloring.py`. Run `python3 make_figure.py`, followed by `pdflatex paper.tex` twice, to create the manuscript; run `python3 build_reader.py` to recreate the reader. Fresh PDF and figure compilations may have different bytes from the delivered files.
