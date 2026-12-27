# Finite witnesses for homothetic coverings of smooth convex disks

Alexander Tolmachev, 27 December 2026.

The boundary theorem treats any fixed number of homothets. For the entire disk, the manuscript proves a sharp two-copy curvature law without symmetry and, for three copies, a bounded comparison with boundary witnesses under central symmetry. The analytic exponents and their coefficients are not asserted for unrestricted whole-body covers.

Read **paper.pdf** or **index.html**. All proofs are analytic. There is no computational certificate or verification archive. The figure illustrates the constructions; no inference depends on numerical output.

To regenerate the figure, run **python3 make_figure.py** with NumPy and Matplotlib installed. To rebuild the PDF, compile **paper.tex** with **pdflatex** twice (again if the log requests it), keeping **opencombgeo-journal.sty** and **figure-1.pdf** alongside the source. Run **python3 build_reader.py** with Pandoc, Python lxml, the compiled **paper.aux** and **card.json** present to render the full article in native MathML.

The card and the two files in **integration/** supply the site with metadata and excerpts from this edition. **SHA256SUMS** covers the fourteen payloads.
