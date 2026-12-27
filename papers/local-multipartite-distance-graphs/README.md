# Local dimensions of multipartite distance graphs and regular colorings

The package contains the English manuscript, compiled PDF, HTML reader with native MathML, card, citation, and source for the explanatory figure. The proofs are analytic; no computational certificate is required.

To regenerate Figure 1 run `python3 make_figure.py` with NumPy and Matplotlib installed. It illustrates the planar and local three-dimensional realizations of the four-cycle.

Compile `paper.tex` with pdfLaTeX twice using the supplied style file. Run `python3 build_reader.py` with Pandoc and lxml to regenerate the reader and citation from the LaTeX source and aux labels. The shared reading stylesheet and script are provided by the collection. SHA256SUMS covers the package payloads.
