# Extremal pairs at nearly equal distances

Alexander Tolmachev · 27 December 2026

The proofs are analytic. There are no computational certificates, hidden datasets or private dependencies. The vector figure illustrates the explicit double-rail construction and its four additional short neighbors, not a numerical experiment.

## Reproducing the materials

1. Run `python3 make_figure.py` with Matplotlib to regenerate `figure-1.pdf` and `figure-1.png`. Both files are supplied.
2. Run `pdflatex -halt-on-error paper.tex` twice, until references stabilize. Standard TeX Live with Latin Modern, AMS and microtype is sufficient.
3. With Pandoc and Python lxml installed, run `python3 build_reader.py`. This regenerates the native MathML reader and standalone BibTeX from the exact paper source and its numbering in `paper.aux`.
4. Open `index.html` beside `figure-1.png`. On the site the reader also uses the shared math CSS and small-screen display script. The standard destinations are `preprints/nearly-equal-distances-turan-bounds.pdf` for the supplied PDF, `reading/nearly-equal-distances-turan-bounds/` for the reader and its PNG, and `papers/nearly-equal-distances-turan-bounds/` for reproducible sources and the vector figure.
5. The two files under `integration/` supply the article's checked literal-math spans and exact reader-derived overview excerpts. Merge only the new entries into the site's matching catalogs. The package does not deploy or change site settings.
