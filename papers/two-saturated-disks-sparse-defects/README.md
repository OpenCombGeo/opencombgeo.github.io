# A sharp density bound for 2-saturated disk packings with sparse defects

Alexander Tolmachev, 29 December 2026.

The sharp lower density is about 0.461873 when the centers are at least 2.6 apart and no point belongs to four open disks of radius two about them. A second criterion allows a zero-density set of exceptions to bounds on the shortest side and smallest angle of Delaunay triangles. The unrestricted conjecture remains open. The proof uses no numerical computation.

- [Overview](../../notes/two-saturated-disks-sparse-defects/)
- [Article](../../reading/two-saturated-disks-sparse-defects/)
- [PDF](../../preprints/two-saturated-disks-sparse-defects.pdf)

## Reproduction

The vector and raster figures are included. To recreate them run the first line below with Matplotlib installed. Build the paper with TeX Live and Latin Modern, then generate the reader with Pandoc, Python and lxml. Keep the auxiliary file for the cross-references.

    python3 make_figure.py
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py

Install the generated index.html and figure-1.png in the article's reading directory.
