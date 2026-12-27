# A two-term bound and stability for almost-equidistant sets

Alexander Tolmachev · 27 December 2026

This analytic paper proves an unrestricted two-term upper bound for almost-equidistant point sets, describes necessary near-equality conditions, and classifies two-distance configurations with one full nonunit neighborhood at equality. Its lower construction propagates a known finite example to every sufficiently large dimension. The asymptotic upper coefficients are only conditionally sharp. No computational search or large data file is needed to reproduce a theorem.

## Materials and reproduction

1. Run `python3 make_figure.py` with Matplotlib. The vector figure (PDF) and the reader image (PNG) depict the neighbor incidences of two blocks in the Higman–Sims example. The diagram does not represent Euclidean coordinates or an independent certificate.
2. Run `pdflatex -halt-on-error paper.tex` twice, until references stabilize. Standard TeX Live, Latin Modern and AMS packages suffice. The collection stylesheet is included.
3. Run `python3 build_reader.py` with Pandoc and Python lxml installed. It derives the full native-MathML reader and citation from the TeX source, resolved auxiliary file and card metadata.
4. Integration paths are `preprints/two-term-bound-and-stability-for-almost-equidistant-sets.pdf` (PDF), `reading/two-term-bound-and-stability-for-almost-equidistant-sets/` (reader with its PNG), and `papers/two-term-bound-and-stability-for-almost-equidistant-sets/` (reproducibility sources). The reader uses the site's shared math stylesheet and narrow-screen script. Merge the reviewed literal spans and reader-derived overview excerpts in `integration/` with the corresponding catalogs. Nothing in this source package deploys the site.
