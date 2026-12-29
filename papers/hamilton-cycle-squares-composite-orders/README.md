# Decompositions into squares of Hamilton cycles at composite orders

Alexander Tolmachev, 29 December 2026.

The paper counts composite orders by combining parameters from a density-one set of primes. It also constructs decompositions for the orders 4 · 41^d + 1 for all positive integers d. The conjecture for all admissible graph orders remains open.

- [Article](../../reading/hamilton-cycle-squares-composite-orders/)
- [PDF](../../preprints/hamilton-cycle-squares-composite-orders.pdf)
- [Overview](../../notes/hamilton-cycle-squares-composite-orders/)
- [Verification package](../../verification/hamilton-cycle-squares-composite-orders.zip)

## Reproduction

The vector figure is included. To recreate it and the corresponding web image, run the following command with Matplotlib installed.

    python3 make_figure.py

Compile using TeX Live with Latin Modern, then generate the MathML edition with Pandoc, Python and lxml. Keep the auxiliary file for the cross-references.

    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py

The reader is generated as index.html with local links relative to its published location. Install it together with figure-1.png and reader.css under the article's reading directory.

Extract the verification package separately and run the following command in its directory with Python 3.10 or later.

    python3 verify.py

The checks use standard Python. They cover the three small fields, every edge of the graph on 165 vertices, the finite tables, and an additional example using both row words. The density argument and the large-field theorem have analytic proofs.
