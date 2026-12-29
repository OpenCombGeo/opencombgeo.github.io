# Coloring regular two-distance diameter graphs under Maxwell's edge bound

Alexander Tolmachev, 29 December 2026.

The article proves a special case of Kalai's conjecture for all dimensions at least five. A regular diameter graph of a Euclidean two-distance set needs at most one more color than the dimension whenever it satisfies Maxwell's edge count. The unrestricted conjecture remains open.

- [Article](../../reading/regular-two-distance-diameter-graphs/)
- [PDF](../../preprints/regular-two-distance-diameter-graphs.pdf)
- [Overview](../../notes/regular-two-distance-diameter-graphs/)
- [Verification](../../verification/regular-two-distance-diameter-graphs.zip)

## Reproduction

The vector figure is included. To recreate it and the corresponding web image, run the following command with Matplotlib installed.

    python3 make_figure.py

Compile using TeX Live with Latin Modern, then generate the MathML edition with Pandoc, Python and lxml. Keep the auxiliary file for the cross-references.

    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py

The reader is generated as index.html with local links relative to its published location. Install it together with figure-1.png and reader.css under the article's reading directory.

Extract the verification archive separately. It requires a POSIX shell, Python 3.10 or later and GNU C++17 with assertions enabled. Run the following in the extracted directory.

    sha256sum -c SHA256SUMS
    sh verify.sh > actual.txt
    diff -u expected.txt actual.txt

The checks cover the finite parameter ranges, the exceptional root systems and both switching enumerations. No graph catalogue or optimization library is required. The reductions to the finite checks are proved in the article.
