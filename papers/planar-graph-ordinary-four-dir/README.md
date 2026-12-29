# A planar graph outside ordinary 4-DIR

Alexander Tolmachev, 29 December 2026.

The paper answers the ordinary four-direction question posed in Section 4 of [Gonçalves (2020)](https://doi.org/10.7155/jgaa.00533). The geometric step forces distinct directions at each original edge of an extended plane graph. Theorem 1 of that earlier paper supplies the required pure obstruction. The argument allows arbitrary choices of directions and single-point contacts. It uses no computational certificate.

- [Article](../../reading/planar-graph-ordinary-four-dir/)
- [PDF](../../preprints/planar-graph-ordinary-four-dir.pdf)
- [Overview](../../notes/planar-graph-ordinary-four-dir/)

## Reproduction

The vector figure is included. To recreate it and the corresponding web image run the following command using Python with Matplotlib installed.

    python3 make_figure.py

The script checks the displayed face insertions and projected coordinates using exact arithmetic. Those checks concern only the illustration.

Compile with TeX Live and Latin Modern, then generate the MathML edition with Pandoc, Python and lxml. Keep the auxiliary file for the cross-references.

    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py

Install the generated index.html and figure-1.png in the article's reading directory. The overview generator uses the public tools and the reader digest.
