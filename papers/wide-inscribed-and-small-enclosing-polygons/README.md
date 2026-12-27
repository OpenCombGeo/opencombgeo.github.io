# Wide inscribed polygons and small enclosing polygons

Alexander Tolmachev, 27 December 2026.

The first theorem gives the exact maximum minimum width in a disk for every even polygon size and classifies equality, including a possible interior vertex. The general theorems improve the classical bounds for arbitrary planar convex bodies. The diameter ratio for four enclosing sides is exactly the square root of two, attained only by a disk. For larger even sizes the enclosing improvement is strict, not an asserted exact optimum. The article does not address three-vertex approximation for arbitrary bodies.

The proofs are analytic; the figure is illustrative and no numerical search or machine certificate is required.

* Run **pdflatex paper.tex** twice with **opencombgeo-journal.sty** and **figure-1.pdf** alongside the source to reproduce the PDF.
* Run **python3 make_figure.py** with Matplotlib and NumPy to regenerate **figure-1.pdf** and **figure-1.png**. The first panel uses the closed form for the six-vertex angular gap; in the second, the six tangencies follow the second-variation formula in the paper with parameter 0.18.
* After compiling the PDF, run **python3 build_reader.py** with Pandoc and Python lxml to regenerate the self-contained text and native MathML in **index.html**, plus **citation.bib**. The site's shared typography and reading script are used when deployed; the reader also has local article styles.
* **card.json** contains the question, answer and history. **integration/** contains the reviewed literal math spans and Notes excerpts from this particular reader. **SHA256SUMS** covers all fourteen release payloads.

