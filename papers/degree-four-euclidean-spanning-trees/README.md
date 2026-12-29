# A 1.135 bound for degree-four Euclidean spanning trees

Alexander Tolmachev, 29 December 2026.

The theorem bounds the total length of a spanning tree on a finite planar set with maximum degree at most four. The sharp ratio suggested by a regular pentagon and its center remains open.

- [Article](../../reading/degree-four-euclidean-spanning-trees/)
- [PDF](../../preprints/degree-four-euclidean-spanning-trees.pdf)
- [Overview](../../notes/degree-four-euclidean-spanning-trees/)
- [Angular certificate](../../verification/degree-four-euclidean-spanning-trees.zip)

## Reproduction

The vector figure is included. To recreate it and the corresponding web image, run the following command with Matplotlib installed.

    python3 make_figure.py

Compile using TeX Live with Latin Modern, then generate the MathML edition with Pandoc, Python and lxml. Keep the auxiliary file for the cross-references.

    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py

The reader is generated as index.html with local links relative to its published location. Install it together with figure-1.png and reader.css under the article's reading directory.

Extract the angular certificate separately and run the following command in its directory with Python 3.10 or later and assertions enabled.

    python3 verify.py

The standard-library checker uses integer and rational arithmetic. The package also contains the original integer witnesses, expected output, checksums and an optional C++17 discovery program.
