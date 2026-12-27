# Tight frames and the volumetric zone conjecture

This package contains the English manuscript, its PDF, an HTML reader with native MathML, a result card, a citation, and a figure with its source. The signed-sum theorem and the orthogonal-sum theorem are analytic. No data, computer search, or numerical certificate is used in their proofs.

To rebuild the figure, use Python 3 with NumPy, SciPy and Matplotlib and run `python3 make_figure.py`. It evaluates the displayed spherical pencil integral for four normals and plots the explicit transport bound. The numerical quadrature is for illustration only.

Build `paper.tex` twice with pdfLaTeX, with the supplied OpenCombGeo style and ordinary TeX fonts. The first compilation writes labels; the second resolves them. Use `python3 build_reader.py` with Pandoc and lxml to regenerate the reader from the LaTeX source and aux labels. The shared reading stylesheet and script are provided by the collection. `SHA256SUMS.txt` lists the complete release payload and manifest.
