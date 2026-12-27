# X-raying cap bodies with reflection symmetry

Alexander Tolmachev, 27 December 2026.

This paper determines the number of unoriented X-ray directions for every cap body invariant under a finite irreducible real reflection group of full rank. It separates the exact simplex-orbit obstruction from the ordinary illumination problem. The proof is analytic and does not rely on numerical data or a computational certificate.

* Read the paper in **paper.pdf** or in **index.html** with native MathML.
* To rebuild the PDF, run **pdflatex paper.tex** twice with **opencombgeo-journal.sty** alongside the TeX source.
* To regenerate the mathematical illustration, run **python3 make_figure.py** with NumPy and Matplotlib. The first panel draws the unit circle tangent to the edges of its critical equilateral triangle. The second draws the three admissible open sets in the circle of *unoriented* line directions: one turn in the plot is a half-turn in the plane.
* After compiling, run **python3 build_reader.py** with Pandoc and Python lxml installed to regenerate **index.html** and **citation.bib**.
* **card.json** contains the public summary and literature history. The two **integration/** sidecars describe the mathematical fields in that card and the Notes excerpts tied to the exact reader. All source, PDF, figure and site payloads are covered by **SHA256SUMS**. Only the public earlier article is cited.
