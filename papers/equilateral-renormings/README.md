# Renormings without uncountable equilateral sets

Alexander Tolmachev, 25 December 2026. Part of OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry.

For index sets of cardinality at most the continuum, a sum of Hilbert norms gives an arbitrarily small distortion of the usual Hilbert norm with no uncountable equilateral set. A different construction on c₀(κ) gives clique number ℵ₀ and chromatic number κ for every uncountable κ up to the continuum. These are unconditional results in ZFC. They concern exact distances; no claim about chromatic number is made for the Hilbertian example. See the article's introduction for the conditional predecessors and the precise questions.

## Files and reproduction

- paper.tex, opencombgeo-journal.sty, paper.pdf: source, publication style and compiled article.
- figure-1.pdf, figure-1.png, make_figure.py: original illustration for print and screen. The figure is illustrative and is not a computational certificate.
- index.html, reader.css, build_reader.py: native MathML reading edition and its generator.
- card.json: result description, chronological references and catalogue fields.
- SHA256SUMS: checksums for the supplied article package.

The proofs are analytic. From this directory use a standard TeX Live installation and run `pdflatex paper.tex` twice. With Python, NumPy and Matplotlib, `python make_figure.py` reproduces the illustration. With Python, lxml and Pandoc 3.1 or later, `python build_reader.py` rebuilds the reading edition.
