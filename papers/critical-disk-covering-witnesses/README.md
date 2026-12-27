# The size of finite obstructions to lattice coverings by disjoint disks

Alexander Tolmachev, 26 December 2026.

The note answers the obstruction-growth alternative in Question 10.3 of Kittipassorn, Phetmak and Sriamorn (2026) for the endpoints of their fifteen density-forbidden triangular-lattice intervals. The sharp order for circumradius and circular patches is distinguished from the still-open exponent for minimum cardinality among arbitrary finite subsets. All disks are closed with pairwise disjoint interiors. The finite density upper argument is credited to their Remark 4.4 and Oler. A general interior-margin criterion also gives the endpoint classification for square and honeycomb point sets, using the published classification of the last honeycomb endpoint.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib) to produce the diagram PDF and PNG.
- Run `pdflatex paper.tex` twice, or until references stabilize, using the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The proof is analytical. The companion card diagram shows an existing 19-point covering motif illustrating the strict interior margin; it is not a computational certificate or an extra theorem.
