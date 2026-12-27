# Rational-distance simplices in quadratic metrics

The package contains the English manuscript, compiled PDF, HTML reader with native MathML, card, citation, and source for the explanatory figure. The proofs are entirely analytic; no numerical certificate or external computation is required.

To regenerate Figure 1 run `python3 make_figure.py` with NumPy and Matplotlib installed. It illustrates the conic construction in the elementary Euclidean planar example, not a proof-specific numerical calculation.

Compile `paper.tex` with pdfLaTeX twice using the supplied style file. Run `python3 build_reader.py` with Pandoc and lxml to regenerate the reader and citation from the LaTeX source and aux labels. The shared reading stylesheet and script are provided by the collection. SHA256SUMS covers the package payloads.
