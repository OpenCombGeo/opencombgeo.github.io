# Fractional Borsuk numbers and exponential rates of maximum-norm products

This archive contains a single OpenCombGeo research note, its LaTeX source and PDF, native MathML reader, publication card, figure source, and reader-derived integration sidecars.

The mathematical object is the supremum of the established fractional Borsuk invariant over diameter-one sets in a fixed finite-dimensional normed space. The new results concern exact maximum-sum product rates, strict fractional cube rigidity, a uniform deficit for fixed-dimensional factors separated from cubes, and a rational finite-witness and eventually affine-periodic multiple-cover theory for polyhedral norms. The latter gives an effective noncube product deficit with bounded facet complexity even without Banach--Mazur separation. The compact metric product section gives a finite near-diameter graph transfer and exact max-product or strictly increasing-product fractional formulas. The note does not solve an unrestricted normed-space Borsuk conjecture or assert a formula for the space-level invariant in arbitrary finite-p sums. Nor does it assert finite exact-diameter witnesses inside every compact set, or an ordinary categorical-product minimum.

## Build and verification

The proofs are analytic. The two-panel figure illustrates the diameter graphs of one four-point product; no computation supplies a proof certificate. To recreate it and the manuscript, use Python 3 (Matplotlib) and LaTeX:

```sh
python3 make_figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
```

The included journal style and figure PDF are sufficient to compile the supplied source. Native MathML is generated from the same source with Pandoc, Python 3 and lxml; run

```sh
python3 build_reader.py
python3 build_integration.py /path/to/public/site/tools
```

The second command requires the public OpenCombGeo tools directory, including math_markup.py and collect_note_public_excerpts.py. The integration JSON files contain the literal card math spans and exact reader-derived Notes excerpts. They can be merged into the corresponding public site registries in an additive release; they do not themselves perform a site update. Author QA used an isolated one-card fixture with the actual public renderer. See release-manifest.json for the scope, review status, measured checks and installation locations. The SHA256SUMS.txt checks the exact supplied payload; fresh LaTeX PDF bytes can depend on the compiler configuration.

## Antecedents and scope

The paper credits the existing fractional Borsuk definition and multiple-cover work by Hujter--Lángi and Lángi--Naszódi; standard finite graph product formulas by Scheinerman--Ullman and Zhu; geometric weighted covering and Gorodzha's exact convolution rigidity; and the classical Euclidean polytope vertex transfer as formulated by López-Campos, Meunier and Ramírez Alfonsín. The fractional coloring denominator argument is explicitly credited to Alon--Tuza--Voigt, with recent related work of Xu--Zhu. The Hamming anticode illustration is classical. There is no unpublished manuscript dependency.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
