# Exact diameter bisections of reflection-group orbit polytopes

This archive contains a single OpenCombGeo manuscript, native online reading page, publication card, reproducible figure and mathematical excerpt sidecars.

The paper proves the exact least possible maximum separation of a two-piece cover of the convex hull of a single orbit under any finite real reflection group, with every continuous even invariant convex cost. The generating point need not be generic and the polytope need not be centrally symmetric. The optimum is attained by an explicit coloring of parabolic cosets and the corresponding chamber sections. The exact Euclidean formula and the strict-reduction criterion for strictly convex costs follow. The theorem does not impose connection or convexity on the cover pieces and does not determine the optimum with larger numbers of pieces or for arbitrary normed-space sets.

## Build and verification

The proof is analytic; no numerical search or computer certificate is required. The figure illustrates the signed-permutation orbit of (1,3) and its optimal two-colored chamber cover. Its labeled distances follow directly from the displayed coordinates.

To recreate the figure and PDF, use Python 3 (NumPy and Matplotlib) and LaTeX:

```sh
python3 make_figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
```

Generate the native HTML reader from the same source with Pandoc, Python 3 and lxml; generate the literal card formula spans and exact reader-derived Notes excerpts with the current public renderer:

```sh
python3 build_reader.py
python3 build_integration.py /path/to/public/site/tools
```

The second command requires the public OpenCombGeo math_markup.py and collect_note_public_excerpts.py. The two integration JSON files are additive sidecars, not an update operation. Author QA used an isolated one-card fixture with the actual public renderer. See release-manifest.json for the scope, review status, measured checks and intended installation paths. SHA256SUMS.txt checks the exact supplied payload; fresh LaTeX output may depend on the compiler configuration.

## Prior results

The paper credits classical reflection-group and group-majorization theory, the established parabolic averaging description of regular Weyl chamber section vertices, current Coxeter permutahedron subdivision work, earlier planar bisections, and the exact older cube-section (total variation) and Cartesian box bisections as special cases. It claims the general exact two-piece formula and chamber coloring, not the underlying classical facts or those individual previous formulas.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
