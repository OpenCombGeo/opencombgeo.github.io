# The limiting profile of homothetic self-packings

Alexander Tolmachev, 27 December 2026.

The paper proves an asymptotically sharp test for which lists of positive homothets fit inside every convex body of a given high dimension. The limiting region has a one-variable characterization; equal copies give the two limiting constants asked about by Lassak. The range in the number of copies is a sufficient one. The result is not an exact fixed-low-dimensional packing formula.

Read **paper.pdf** or **index.html**. From this directory use TeX Live to run **pdflatex paper.tex** twice (once more if requested). **opencombgeo-journal.sty** and **figure-1.pdf** must be alongside the TeX source. With the resulting **paper.aux**, running **python3 build_reader.py** regenerates the reader and BibTeX entry; it uses Pandoc and Python lxml. **python3 make_figure.py** reproduces both versions of Figure 1 with NumPy and Matplotlib. The figure illustrates the analytic criterion and is not required for the proof. There is no computational certificate.

**card.json** contains the question, answer and literature history. The two **integration/** files bind the literal card formulas and Notes excerpts to the accepted text. **SHA256SUMS** covers the fourteen payloads. The site supplies common reader typography and navigation.
