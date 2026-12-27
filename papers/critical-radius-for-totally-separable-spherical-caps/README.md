# A critical radius for totally separable spherical caps

This is an analytical paper. It determines the high-dimensional packing transition for fixed angular radius, including the eventual exact critical count and the extremal center configurations. The word “eventual” is essential: the paper does not determine the sharp value in every small dimension. No numerical experiment or external data is needed for the proof.

## Reproducing the figure and the reading editions

1. Run `python3 make_figure.py` with NumPy and Matplotlib installed. The figure is the explicit three-dimensional construction. The signed products are computed from the displayed vectors; the picture is not evidence that the construction is optimal in dimension three.
2. Run `pdflatex -no-shell-escape paper.tex` twice, keeping the style and figure PDF in the same directory.
3. Run `python3 build_reader.py` with Pandoc and Python lxml installed. The reader uses native MathML and reads its theorem and equation numbers from the TeX auxiliary file. It also writes the stand-alone citation.

The two files under `integration/` bind the Notes material and literal card math to the exact reading edition. The release manifest and `SHA256SUMS.txt` identify the article files.
