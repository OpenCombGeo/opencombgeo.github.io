# Sharp volume bounds for tubes about complex hypersurfaces

This package contains the English manuscript, compiled PDF, HTML reader with native MathML, a result card, a citation and Figure 1 with its source. Both tube estimates and the stated Gaussian consequence are analytic. No data, stochastic simulation or computational certificate is required for the proofs.

To regenerate Figure 1, use Python 3, NumPy, SciPy and Matplotlib and run `python3 make_figure.py`. On the left the squared coordinate thresholds are 0.22 and 0.14; on the right, the squared threshold is 0.3 and the displayed binomial tails use the three degrees in the legend. No figure enters the proof.

Build `paper.tex` twice with pdfLaTeX, with the supplied OpenCombGeo style and ordinary TeX fonts. The first pass writes the labels and the second resolves them. Use `python3 build_reader.py` with Pandoc and lxml to regenerate the reader from the LaTeX source and aux labels. The shared reading stylesheet and script are provided by the collection. `SHA256SUMS.txt` covers the public package and manifest.
