# Arithmetic bounds for Grassmannian codes at the orthoplex distance

Alexander Tolmachev, 27 December 2026.

The article bounds the cardinality of real, complex and quaternionic Grassmannian codes at the orthoplex distance using the minimum number of terms in a complex equal-rank tight fusion frame. It adapts the rank-one projector-block argument of Cohn et al. and the published Casazza–Fickus–Mixon–Wang–Zhou arithmetic existence test to positive weighted frames. The claims are upper bounds; no exact optimal cardinality or comparison against all higher-degree bounds is asserted.

## Reproduce the arithmetic

From this directory, run `python3 check_bounds.py`. This uses only the Python standard library and integer arithmetic (with exact rational squared distances). It reproduces the three examples in the article and checks the explicit consequences of the existence test in a finite range of parameters. The paper's mathematical proof does not depend on these checks.

To regenerate the standalone card illustration, install Matplotlib and run `python3 make_figure.py`. The figure shows the two upper bounds divided by D before rounding, for rank k=60 and dimensions n=2k+r (1≤r<k). It is not a packing construction.

## Reproduce the editions

Compile `paper.tex` with `pdflatex` twice, or until references stabilize. The bundled `opencombgeo-journal.sty` is the common publication style. With Pandoc and Python lxml installed, run `python3 build_reader.py` to generate the native MathML reader `index.html`. The card metadata and BibTeX cite the prospective canonical PDF route on OpenCombGeo.
