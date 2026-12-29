# Random rank cuts for diameter partitions in power norms

Alexander Tolmachev, 29 December 2026.

The bound applies to arbitrary bounded sets of positive diameter in all sufficiently large dimensions. It is uniform under a common bound on the exponents. The paper includes the extension to convex coordinate costs with a common doubling constant. The proof is analytical and requires no computation.

- [Overview](../../notes/random-rank-cuts-power-norms/)
- [Article](../../reading/random-rank-cuts-power-norms/)
- [PDF](../../preprints/random-rank-cuts-power-norms.pdf)

## Reproduction

The vector and raster figures are included. To recreate them run the first line below with Matplotlib installed. Build the paper with TeX Live and Latin Modern, then generate the reader with Pandoc, Python and lxml. Keep the auxiliary file for the cross-references.

    python3 make_figure.py
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py

Install the generated index.html and figure-1.png in the article's reading directory.
