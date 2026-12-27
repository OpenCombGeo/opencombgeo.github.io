# Three geometric permutations for pairwise-inflatable balls

A self-contained proof that three is the sharp maximum number of transversal orders under strict pairwise inflation, even for arbitrarily large finite families. The scope includes unequal radii, but not every family of disjoint balls. The unordered Helly estimates are upper bounds, not asserted to be exact. No computation or machine-generated certificate is required for the theorem.

## Reproducing the presentation

1. Run `python3 make_figure.py` with Matplotlib installed. This draws exactly the three disks and the three midstrip lines used in the lower-bound construction and saves both vector and PNG versions.
2. Run `pdflatex -no-shell-escape paper.tex` twice, keeping the included style and vector figure alongside the source.
3. With Pandoc and Python lxml installed, run `python3 build_reader.py` after the PDF build. It uses the auxiliary file for reference numbers and writes the native-MathML HTML reader and the BibTeX citation.

The two files under `integration/` bind the Notes material and any literal card math to the exact public-facing text. The release manifest and `SHA256SUMS.txt` cover the scientific and presentation payload.

