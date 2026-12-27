# Rigidity and bifurcation for a single overlap level of a convex body

This package contains the English manuscript, compiled PDF, HTML reader with native MathML, a result card, a citation, and Figure 1 with its source. Both the unequal-copy counterexamples and the equal-copy rigidity and stability theorems are analytic. The counterexamples follow from a compact-degree argument; the figure illustrates the linearization, not a reconstruction of a nonellipsoidal body.

To regenerate Figure 1 use Python 3, NumPy and Matplotlib and run `python3 make_figure.py`. The two disks have radius ratio one half; the right panel plots the exact quartic multiplier minus one in dimension two. The plotted formula and its derivation are in the final section of the paper. No numerical certificate is assumed.

Build `paper.tex` twice with pdfLaTeX and the supplied journal style. The second pass resolves the cross-references. With Pandoc and lxml installed, run `python3 build_reader.py` to recreate the HTML reader and citation from the manuscript and its auxiliary labels. The project provides the shared stylesheet and reading script. The SHA256SUMS file binds the package and release manifest.
