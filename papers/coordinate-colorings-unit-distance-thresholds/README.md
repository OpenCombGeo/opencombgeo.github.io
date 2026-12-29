# Sharp thresholds for coordinate colorings of Euclidean unit-distance graphs

Alexander Tolmachev, 29 December 2026.

This note determines when a product of scalar coordinate colorings with specified palette bounds can be proper on a Euclidean unit-distance graph in dimension at least five. It gives the first impossible dimension for every common palette size, including a distinction between the rational and real cases for two colors. The separate block application gives a lower bound for refining product labels. The unrestricted chromatic limit in Erdős problem 704 remains outside the scope of this note.

- [Article](../../reading/coordinate-colorings-unit-distance-thresholds/)
- [PDF](../../preprints/coordinate-colorings-unit-distance-thresholds.pdf)
- [Overview](../../notes/coordinate-colorings-unit-distance-thresholds/)

## Reproduction

The vector figure is included. To recreate it and the corresponding web image, run `python3 make_figure.py` with Matplotlib installed. The manuscript contains a theoretical proof and uses no numerical certificate.

Compile using TeX Live with Latin Modern, then generate the MathML edition with Pandoc, Python and lxml. Keep the auxiliary file for the cross-references.

    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py

The reader is generated as `index.html` with local links relative to its published location. Install it together with `figure-1.png` under the article's reading directory. The overview generator uses the same public tools and the exact reader digest.
