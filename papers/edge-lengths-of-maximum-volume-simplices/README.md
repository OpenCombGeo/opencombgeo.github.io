# Edges of maximum-volume simplices in normed balls

Alexander Tolmachev, 27 December 2026.

The paper computes the smallest possible diameter of a largest-volume simplex when the norm ball varies, and the smallest length of a single edge in each dimension. One consequence settles Lassak’s planar perimeter conjecture. The proof compares generating simplices in a finite polytope and evaluates minors from graphs. The all-edge sum inequality is attained through dimension five; the exact optimal total in higher dimensions is not determined.

Read **paper.pdf** or **index.html**. To rebuild with TeX Live, run `pdflatex paper.tex` twice, retaining **opencombgeo-journal.sty** and **figure-1.pdf** in the working directory. Repeat once if cross-references have not stabilized. Given the resulting **paper.aux**, `python3 build_reader.py` regenerates the reader with native MathML and the BibTeX citation; it requires Pandoc and Python lxml. Run `python3 make_figure.py` with Matplotlib to reproduce both the vector figure and its PNG version. This is a deterministic illustration of the combinatorial proof, not data for a computer-assisted bound. The proofs do not require a separate computational certificate.

**card.json** contains the question, answer and literature history. The two **integration/** files bind the card formulas and Notes excerpts to the current text. **SHA256SUMS** covers the fourteen payloads. The target site supplies the shared reader typography and navigation script.
