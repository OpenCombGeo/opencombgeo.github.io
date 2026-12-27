# The largest volume hidden by the shadows of a simplex

Alexander Tolmachev, 27 December 2026.

This paper determines the exact maximum volume behind a fixed simplex in the translative hyperplane-shadow problem in every dimension. It identifies the unique maximizing body. In dimensions at least three, its container can be truncated, giving a strict counterexample to the proposed extremizing pair of Chen, Khovanova and Klain. It does not determine the maximum for arbitrary containers. The proof is analytic; numerical evaluation is used only to illustrate an explicit radical.

* Read **paper.pdf** or **index.html** (native MathML). To rebuild the PDF, run **pdflatex paper.tex** twice, keeping **opencombgeo-journal.sty** and **figure-1.pdf** beside the source.
* Run **python3 make_figure.py** with Matplotlib, NumPy and SciPy to regenerate **figure-1.pdf** and **figure-1.png**. In dimension three the figure takes v = 1/3. It uses the four vertices of the positive-coordinate simplex and three endpoints on each of the four negative-coordinate slices. Its right-hand quotient records the last two barycentric coordinates and the sum of the first two, then applies the indicated translation. Affine coordinates in that quotient preserve containment; the illustration is not used as a certificate.
* After compiling the PDF, run **python3 build_reader.py** with Pandoc and Python lxml installed to regenerate **index.html** and **citation.bib**.
* **card.json** contains the question, answer and prior work. Two files in **integration/** supply the exact native-reader Notes excerpts and the reviewed formula spans for this card. **SHA256SUMS** covers the source, figure, PDF and site payloads.
