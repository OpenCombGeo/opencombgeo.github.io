# Covering the contractions of a compact set

Alexander Tolmachev, 27 December 2026.

The convex hull of two suitably placed unequal balls can cover all its nonexpansive images. A separate static criterion characterizes coverage of linear contractions for every nonempty compact set. The manuscript distinguishes these quantifiers and gives sharper descriptions for polyhedra and bodies with orthogonal blocks of symmetry.

Read **paper.pdf** or **index.html**. The all-dimensional results have analytic proofs. The self-contained **verification.zip** reproduces the exact finite illustrative quadrilateral: extract its two files, then run **python3 -B -O check_contacts.py**. The nested README explains all inputs, the eight rational contact stresses, and the geometric meaning of the check. It requires no external packages.

To regenerate the manuscript and reader, compile **paper.tex** with **pdflatex** twice (again if the log requests it) in this directory, alongside **opencombgeo-journal.sty** and **figure-1.pdf**. Then run **python3 build_reader.py** with Pandoc, Python lxml and the generated **paper.aux** available. The included **make_figure.py** uses NumPy and Matplotlib to reproduce the PDF and PNG figure.

The card and the two files in **integration/** supply the site with metadata and excerpts from this edition. The full mathematical reader uses native MathML. **SHA256SUMS** covers the fifteen payloads.
