# Three-coloring great-circle arrangements with a large face

Alexander Tolmachev, 29 December 2026.

The theorem treats simple arrangements of n great circles having a face with at least n−1 sides. This is a partial result on [Problem 44 of the Open Problems Project](https://topp.openproblem.net/p44). The graph has separate vertices at antipodal crossings.

- [Article](../../reading/great-circles-one-interior/)
- [PDF](../../preprints/great-circles-one-interior.pdf)
- [Overview](../../notes/great-circles-one-interior/)
- [Finite verification and explicit colorings](../../verification/great-circles-one-interior.zip)

## Reproduction

The vector figure is included. To recreate it and the corresponding web image, run the following command with Matplotlib installed. The script checks the event order used in the diagram.

    python3 make_figure.py

Compile using TeX Live with Latin Modern, then generate the MathML edition with Pandoc, Python and lxml. Keep the auxiliary file for the cross-references.

    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py

The reader is generated as index.html with local links relative to its published location. Install it together with figure-1.png under the article's reading directory.

Extract the verification package separately and run the following command in its directory with Python 3.10 or later and assertions enabled.

    python3 verify.py

The package includes the standard-library checker, the 207 explicit small colorings, a deterministic generator, expected output and checksums.
