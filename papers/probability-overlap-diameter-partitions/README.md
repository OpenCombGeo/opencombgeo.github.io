# Exact first diameter partitions for bounded statistical divergences

This archive contains a single OpenCombGeo research note, native online reading page, publication card, reproducible figure and exact mathematical excerpt sidecars. It determines the optimal maximum separation with the first reducing number of pieces of a probability simplex for every continuous nonnegative concave homogeneous overlap vanishing on the axes. This includes all nontrivial bounded f-divergences with finite endpoints, even asymmetric ones. It also gives forced face intersections under a strictness condition, exact positive finite-p norm-sphere and ball partitions, and the leading coefficient with its transition at p=2.

The proof uses the classical closed KKM theorem on complementary faces, incidence averaging and coordinate-maximal chambers. The theorem does not determine larger piece counts, assert that a divergence is a metric, handle infinite-endpoint divergences or p=infinity, or give arbitrary-set partition bounds. Cover pieces need not be regular, measurable, convex or connected.

## Build and verification

The proof is analytic; no numerical search or computer certificate is required. The figure illustrates the N=3 coordinate-maximal chambers and two face barycenters with a common coordinate. It is not a numerical proof.

With Python 3 (Matplotlib) and LaTeX, run:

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

The classical KKM theorem, definitions and finite range of f-divergences, the sharp total-variation comparison, uniform-level decomposition, radial extension and prior ordinary simplex and full signed sphere/ball partition results are credited. The new results concern exact general overlap partitions, forced face incidences, and positive norm-sphere/ball formulas and asymptotics. The earlier exact total variation first-partition formula is a special case, not claimed as new.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
