# The optimal collinear covering sausage

Alexander Tolmachev, 29 December 2026.

The article optimizes the body and every gap of a collinear covering by unit balls. Its threshold is uniform in dimension and is not explicit. The unrestricted covering sausage conjecture remains open. The proof is analytic and uses no computational certificate.

- [Article](../../reading/collinear-covering-sausage/)
- [PDF](../../preprints/collinear-covering-sausage.pdf)
- [Overview](../../notes/collinear-covering-sausage/)

## Reproduction

The vector figure is included. To recreate it and the corresponding web image, run `python3 make_figure.py` with NumPy and Matplotlib installed. The plot illustrates the removal argument at a fixed pair of centers in dimension two.

Compile with TeX Live and Latin Modern, then generate the MathML edition with Pandoc, Python and lxml. Keep the auxiliary file for the cross-references.

    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py

Install the generated index.html and figure-1.png in the article's reading directory. The overview generator uses the public tools and the reader digest.
