# Contact independence in normed planes with one long facet direction

## Public checkout and reproduction

- [Compiled PDF](../../preprints/contact-independence-one-long-facet-direction.pdf) and [native MathML reader](../../reading/contact-independence-one-long-facet-direction/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For every normed plane in which there is a boundary segment of norm length greater than one and all such segments are parallel, finite separated contact graphs have a distribution on independent sets with common marginal probability (5−√5)/10. Thus both unweighted and weighted independence ratios are at least this constant, and the fractional chromatic number is at most (5+√5)/2. This adapts the established Euclidean completed-row coupling of de Groot (Hexagon 2612.02197v1, §§2–3, Lemmas 2–5 and Proposition 6) by proving its geometric hypotheses for concave horizontal sections, including sheared asymmetric sections, exact direction ties and the limiting plateau case. The bound is uniform for the indicated class, including hexagons tending to a parallelogram. No new Euclidean coupling or numeric Euclidean result is claimed.

For every norm in a fixed finite dimension, the ordinary and weighted worst-case separated near-contact ratios have rigorous uniform bounded-size approximations for tolerances between zero and one. They converge to their exact contact values at tolerance zero and obey a one-sided transfer inequality under multiplicative changes of norms. For rational polyhedral unit balls, integer facet inequalities and the bounded denominator of a finite linear program give an explicit tolerance radius for small graphs, a modulus of order at most (log(1/δ))^(−1/d), and exact finite rational approximation and strict-bound certificates for rational tolerances. The finite size and convergence bounds are not claimed computationally efficient or optimal. The application to nearby octagons with two long directions is a direct consequence of stability at one-long-direction octagons, not a result for all such norms or uniform across the entire two-direction family. At the square the contact ratios can drop to one quarter, so only lower semicontinuity is asserted.

The classical ingredients are the Euclidean row coupling, the prior contact-graph bounds of Swanepoel and Gimbel–Kündgen–Li–Thomassen, shifted grids, local graph approximation, fractional fragility and duality, and rational linear programming. The publicly accessible one-long-facet-pair rigidity result concerns unit-distance preserving maps and is cited as related geometry, not a previous contact-independence theorem. The note does not solve Swanepoel's general Conjecture 9, arbitrary unit-distance graph independence, or a measurable distance-avoiding density problem.

- paper.tex, opencombgeo-journal.sty, figure-1.pdf: complete LaTeX source.
- paper.pdf: compiled manuscript.
- figure-1.png, make_figure.py: reproducible illustrative long-facet normalization and completed rows.
- index.html, reader.css, build_reader.py: native MathML reader and generator.
- card.json, citation.bib: card metadata and citation.
- integration/, build_integration.py: reviewed literal card math spans and exact reader-derived Notes excerpts.

Rebuild the figure with python3 make_figure.py (Matplotlib). Compile paper.tex twice using pdflatex -interaction=nonstopmode -halt-on-error. Run python3 build_reader.py (Pandoc and lxml), then python3 build_integration.py PATH_TO_SITE_TOOLS using the canonical OpenCombGeo site tools. For deterministic PDF metadata use SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1 (28 December 2026 UTC). Verify the distributed payload using SHA256SUMS.txt. The package does not deploy the site.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
