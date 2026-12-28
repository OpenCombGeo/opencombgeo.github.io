# Exact first diameter reductions for cube sections

This archive contains the manuscript, native online reading page, publication card, and exact mathematical excerpt sidecars for a single OpenCombGeo result.

The paper proves exact first strict reductions of the maximum within-piece coordinate cost for constant-sum cube sections, simultaneously for all continuous, strictly increasing convex costs with zero at the origin. It also proves the exact bisection separation in the odd central band, and the resulting finite ℓp conclusions. The linear-cost three-piece value in the odd central band is not proved here. The paper concerns these specific cube sections, not arbitrary normed-space sets.

## Build and verification

The argument is analytic and does not rely on computer searches. The figure illustrates the proved formulas for n = 7; its numerical evaluations are not proof certificates. Recreate it and the manuscript with Python 3 (NumPy and Matplotlib) and LaTeX:

```sh
python3 make_figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
```

The LaTeX source uses the included journal style and figure. The native MathML reader is generated from the same source with Pandoc, Python 3, and lxml; run

```sh
python3 build_reader.py
python3 build_integration.py /path/to/public/site/tools
```

The second command requires the public OpenCombGeo tools directory, including math_markup.py and collect_note_public_excerpts.py. The two integration JSON files contain the literal card math spans and exact reader-derived Notes excerpts. They can be merged into the corresponding public site registries in an additive release; they do not themselves perform a site update. The author QA used an isolated one-card fixture with the actual public renderer. See release-manifest.json for the scope, review status, measured checks and installation locations. The delivered SHA256SUMS.txt checks the exact supplied payload; fresh LaTeX output can depend on the compiler configuration.

## Prior results

The introduction and bibliography distinguish the earlier public total-variation cube-section and general convex-coordinate-cost simplex results, Lovász and Chen's Kneser coloring theorems (including the precise common-core form used here), classical majorization, and qualitative matroid-base-polytope results. The new claims are the exact cost reductions for general cube sections and simultaneous explicit optimizers, not those underlying results.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
