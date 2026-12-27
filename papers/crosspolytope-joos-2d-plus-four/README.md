# Diameter partitions of the cross-polytope: 2d+4 parts

Alexander Tolmachev, OpenCombGeo, 27 December 2026.

This note proves the exact homothetic and arbitrary-diameter values for an individual cross-polytope in its own taxicab norm: for every integer d≥3 the least largest diameter for 2d+4 pieces is 2(2d−3)/(2d−1), and the corresponding homothetic radius is (2d−3)/(2d−1). Joós's Conjecture 3 for d≥5 follows. The homothetic special cases d=3 and d=4 were already stated by Lian–Zhang and Joós, respectively; the previous OpenCombGeo Conjecture 2 note is separate and credited for the upper construction. Joós's original nodal points are credited. The new argument proves the needed coloring obstruction uniformly in dimension, using elementary degree facts and Borsuk–Ulam. It does not claim a Borsuk bound for all sets in a normed space.

## Reproduction

- Compile `paper.tex` twice with `pdflatex -interaction=nonstopmode -halt-on-error paper.tex`. A regular LaTeX distribution with AMS packages, hyperref, geometry, graphicx and font support is sufficient. `opencombgeo-journal.sty` supplies formatting.
- The supplied figure can be regenerated with `python3 -B figures/make_figure.py` (Matplotlib). It illustrates the exact eight-vertex local pattern and forced missing star colors, and is not part of the proof.
- The proof is analytic, including the local degree lemma. For an optional exact cross-check, extract `verification.zip`, verify its SHA256SUMS.txt, run `python3 -B verify.py`, and compare its output with `expected-output.txt`. It enumerates 16,384 representative patterns, confirms 7,102 pass all square/star checks, and rules out all 36 nonzero-degree patterns via singleton forced opposite colors. No external package, SAT solver, numerical tolerance or dimension-dependent search is used.
- For the native reader, card and Notes sidecars see `ADAPTER-README.md`. The article is a local additive package only; no site was copied, built or published.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
