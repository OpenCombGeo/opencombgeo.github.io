# Shortest billiards in bodies of constant width

Alexander Tolmachev, 27 December 2026.

This paper proves a sharp all-dimensional length bound and classifies every minimizing closed generalized Euclidean billiard in a body of constant width. It deduces the translation-cover theorem for closed curves, including the endpoint and the precise minimizers of mean width. The proof is analytical; no computation or numerical certificate is required.

## Reproducing the article

- paper.tex, opencombgeo-journal.sty and figure-1.pdf are the complete typesetting sources. Run pdflatex paper.tex three times with a standard TeX Live installation, including Latin Modern, AMS-LaTeX, microtype, graphicx and hyperref.
- make_figure.py regenerates figure-1.pdf and figure-1.png with Python and Matplotlib. The first panel shows three equally phased ternary partitions. The second uses arcs of unit circles and exact opposite support points of a Reuleaux triangle. Only the drawing, not the proof, uses sampled points on an arc.
- build_reader.py and reader.css regenerate index.html and citation.bib from the same paper.tex, its paper.aux labels and card.json. Install Pandoc with MathML support and Python lxml, then run python3 build_reader.py.
- card.json contains the collection metadata. The two integration files pin the card formula spans and Notes excerpts to the same reader. Relative reader assets and collection routes resolve on the website.
- SHA256SUMS and release-manifest.json record the release payload and the scope of its technical checks.
