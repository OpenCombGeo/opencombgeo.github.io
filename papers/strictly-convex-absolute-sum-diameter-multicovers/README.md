# Diameter multicovers of strictly convex absolute sums of two norm balls

This archive contains a single OpenCombGeo research note, native online reading page, publication card, reproducible figure and exact mathematical excerpt sidecars. It proves exact strict j-fold Borsuk numbers of two-block unit balls with normalized strictly convex absolute outer norm, when each factor's ordinary strict Borsuk number equals its own diametral clique number. If these factor values are a,b, the exact cardinality is j max(a,b)+min(a,b)-1; the largest diametral clique of the sum unit ball has only max(a,b) points. For arbitrary factors, the general q-fold block transition bound gives the exact strict fractional number: the maximum of the two factor values. Both proofs use continuous positive support families on the radial join and compactness to give a genuine strict supremal-diameter margin.

The scope is individual compact norm unit balls in their own gauges, not arbitrary bounded subsets or equilateral sets in the entire sum space. The old fractional formula for a fixed Cartesian product with a strictly increasing product metric is the minimum, by the prior OpenCombGeo compact-product result and Zhu's fractional Hedetniemi theorem; the radial sum ball differs because it includes both axes. No general finite-multiplicity equality is claimed without the factor clique-equality hypothesis; no arbitrary non-strictly-convex outer norm or exact three-or-more-factor finite formula is claimed. Endpoint l1 and maximum norm comparisons are elementary. The main new ingredient is the continuous row-to-column obstruction and partially shared palette transition, not the known categorical-product row/column structure or individual graph bodies.

## Build and verification

The proofs are analytic. The figure illustrates the join radius arc and two projection colorings of a 4-by-4 grid; it is not computational evidence.

With Python 3 (NumPy and Matplotlib) and LaTeX, run:

```sh
python3 make_figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
```

Generate the native HTML reader with Pandoc, Python 3 and lxml; generate the literal card formula spans and exact reader-derived Notes excerpts with the current public renderer:

```sh
python3 build_reader.py
python3 build_integration.py /path/to/public/site/tools
```

The latter command requires the public OpenCombGeo math_markup.py and collect_note_public_excerpts.py. The integration JSON files are additive sidecars, not an update operation. Author QA used an isolated one-card fixture with the actual public renderer. See release-manifest.json for the scope, review status, measured checks and intended installation paths. SHA256SUMS.txt checks the exact supplied payload; fresh LaTeX output may depend on the compiler configuration.

## Prior results

The Hujter–Lángi multiple and fractional Borsuk definitions and boundary reduction, Lángi–Naszódi normed-space definitions, Swanepoel ambient-space/max-sum survey, Zhu fractional categorical-product theorem, Hon et al. row/column structure, Babson–Kozlov and Dochtermann Hom framework, and Nilakantan–Shukla's exact ordinary order-two-factor connectivity theorem are explicitly credited. Kohl–Olsen–Sanyal's unconditional graph symmetrized stable-set polytopes and the earlier public strict polyhedral vertex transfer give a natural class of clique-equality factors. The exact fixed Cartesian product fractional minimum and maximum-metric multiplicativity of the earlier public compact-product paper are explicitly distinct from the present continuous join of variable-radius unit-sphere products. No novelty is claimed for these antecedents.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
