# Polynomial bounds for equilateral sets in rounded boxes

This package contains the English manuscript, compiled PDF, HTML reader with native MathML, a result card, citation and the source of the illustrative figure. All proofs are analytic; no numerical certificate or external computations are required.

To regenerate Figure 1 run `python3 make_figure.py` with NumPy and Matplotlib installed. The figure illustrates the parallel body of a rectangle and the two Hilbert factors for p=2, with a five-cell partition. It does not enter the proof.

Build `paper.tex` twice with pdfLaTeX using the supplied style file. Use `python3 build_reader.py` with Pandoc and lxml to regenerate the reader and citation from the LaTeX source and aux labels. The shared reading stylesheet and script are provided by the collection. SHA256SUMS covers the package payloads.
