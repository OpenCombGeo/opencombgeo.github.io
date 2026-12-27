# The diameter formula for polar billiards in every norm

Alexander Tolmachev, 27 December 2026.

The article proves a sharp polar billiard length in every finite-dimensional norm, characterizes all optimal centers and gives an explicit gap at every other center. The proof is analytical; no sampled data, optimization output or numerical certificate is used.

## Contents and reproduction

- paper.tex, opencombgeo-journal.sty, figure-1.pdf: complete LaTeX source and the exact vector illustration used in paper.pdf. Run pdflatex paper.tex three times with a standard TeX Live installation (including Latin Modern, AMS-LaTeX, microtype, graphicx and hyperref).
- make_figure.py: reproduces the vector illustration and the PNG used by the reader. Run python3 make_figure.py with Matplotlib. The diameter endpoints are (-1,0), (1,0), and the third vertex of the triangle is (0,0.7). Its polar is a strip cut off above at height 10/7.
- build_reader.py and reader.css: create index.html and citation.bib from the same TeX manuscript, labels in paper.aux, and card.json. Run python3 build_reader.py after LaTeX, with Pandoc (MathML support) and Python lxml installed. The article text is not maintained a second time in a separate reader document.
- card.json and integration/: result metadata, reviewed card math spans and Notes excerpts matched to this exact public reader.
- SHA256SUMS and release-manifest.json: hashes of the release payload and the technical scope of its checks. Relative shared stylesheet, JavaScript and Notes routes are resolved by the collection site.

The geometric example illustrates the boundary-center case. It does not impose any smoothness or bounded-polar assumption on the proof.
