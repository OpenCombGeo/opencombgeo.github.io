# The restricted Larman conjecture for intersection sizes one, two and three

Alexander Tolmachev, 29 December 2026.

The main theorem proves the partition bound in [Kalai's Problem 2.4](https://arxiv.org/abs/1505.04952) for sufficiently large ground sets when the largest pairwise intersection is at most three. A separate proposition handles any ground set size under the assumption that each ground pair occurs at most twice. The unrestricted problem remains outside the scope of this note. The proof uses no numerical certificate or external computation.

- [Article](../../reading/larman-intersections-one-two-three/)
- [PDF](../../preprints/larman-intersections-one-two-three.pdf)
- [Overview](../../notes/larman-intersections-one-two-three/)

## Reproduction

The vector figure is included. To recreate it and the corresponding web image, run `python3 make_figure.py` with Matplotlib installed. The script checks the maximum matching number in the illustrative graph by exhaustive recursion.

Compile the manuscript using TeX Live with Latin Modern, then generate the MathML edition with Pandoc, Python and lxml. Keep the auxiliary file for the cross-references.

    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py

The reader is generated as `index.html` with local links relative to its published location. Install it together with `figure-1.png` under the article's reading directory. The overview generator uses the same public tools and the exact reader digest.
