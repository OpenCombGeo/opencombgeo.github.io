# The vertex threshold for injectivity of Wachspress mappings

Alexander Tolmachev, 27 December 2026.

The first possible failure of injectivity for matching convex polytopes in dimension at least three occurs at three more vertices than the dimension. Six points in space and a single rational projectivity give the sharp initial example. The deformation obtained by interpolating the projected vertices need not equal the projectivity itself. The smallest count for the subclass of simple polytopes is not determined here.

Read **paper.pdf** or **index.html**. The self-contained **verification.zip** contains the explicit coordinate table, two rational checks and a detailed README. Extract it and run **python3 -B -O verify.py**; no external Python packages, network access or optimization software are used for that check. The injectivity proof for smaller cages is analytic.

To regenerate the manuscript and reader, compile **paper.tex** with **pdflatex** twice (again if the log requests it) in this directory, alongside **opencombgeo-journal.sty** and **figure-1.pdf**. Then run **python3 build_reader.py** with Pandoc, Python lxml and the generated **paper.aux** available. The included **make_figure.py** uses Matplotlib to reproduce the PDF and PNG figure.

The card and the two files in **integration/** supply the site with the exact formula spans and excerpts from this edition. **SHA256SUMS** covers the fifteen payloads.
