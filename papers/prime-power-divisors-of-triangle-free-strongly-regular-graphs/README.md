# Prime-power divisors of the orders of triangle-free strongly regular graphs

Alexander Tolmachev · 27 December 2026

This paper proves a uniform order bound for primitive triangle-free strongly regular graphs after the full power of any one prime is removed, and determines the two graphs of prime-power order. Its geometric interpretation applies only to spherical two-distance 2-designs with a primitive triangle-free distance relation. All arguments are exact and analytic. There are no computational searches, numerical certificates, or hidden data.

## Reproduce the article and diagram

1. Run `python3 make_figure.py` with Matplotlib installed. This draws a pentagon and the five specified neighbors of a pair in the Clebsch labeling. The schematic is not an embedding certificate.
2. Run `pdflatex -halt-on-error paper.tex` twice, until references stabilize. Standard TeX Live, Latin Modern and AMS packages suffice. The collection stylesheet is included.
3. Run `python3 build_reader.py` with Pandoc and Python lxml installed. It derives the full native-MathML reader and displayed BibTeX from the resolved auxiliary file and the manuscript.
4. Integration paths are `preprints/prime-power-divisors-of-triangle-free-strongly-regular-graphs.pdf` (PDF), `reading/prime-power-divisors-of-triangle-free-strongly-regular-graphs/` (reader with its PNG), and `papers/prime-power-divisors-of-triangle-free-strongly-regular-graphs/` (reproducibility sources). The reader uses the site's shared math stylesheet and narrow-screen script. Merge the reviewed literal spans and reader-derived overview excerpt in `integration/` with the respective site catalogs. This source package does not deploy the site.
