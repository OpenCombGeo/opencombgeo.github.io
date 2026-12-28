# Diameter-reducing convex dissections of centrally symmetric bodies

Alexander Tolmachev, 28 December 2026. OpenCombGeo, Diameter partitions (significance 4).

## Result and scope

For an origin-symmetric compact full-dimensional convex body in a strictly convex normed space of dimension n≥5, let h be the maximum dimension of a linear subspace avoiding all diametric directions. The least number of compact convex subsets with pairwise disjoint interiors and strictly smaller diameters is c=n−h+1. The same number s is attained by successive genuine hyperplane cuts. This is different from ordinary Borsuk covers, where convex hulls can overlap.

The full possible pair region for ordinary number b and true convex-dissection number c is 2≤b≤c≤n together with (n+1,n+1). Every pair is realized by origin-symmetric analytic positively curved Euclidean bodies arbitrarily close to the unit ball (the special pair by the ball itself). The largest gap is n−2. The set of diametric directions has Hausdorff dimension at least c−2, and each pair is realized with equality. For r=c−2>0 the proof also gives a positive r-dimensional Hausdorff-measure bound by a random-kernel argument.

This note does not determine the minimax numerical diameter for a given number of parts, make an unrestricted Borsuk conjecture claim, or assert results for nonsymmetric bodies or nonstrict ambient norms. The classical antipodal theorem, old planar equality, Euclidean nonball upper bound, simplex-fan method, and conventional antipodal-free subspace covers are prior. The earlier OpenCombGeo cylindrical results impose common axes and are distinguished in the paper. The 1988 Kołodziejczyk Appendix result is credited as reported by Cañete and Schnell, not as a directly accessed original text.

## Contents and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `paper.pdf`: complete mathematical text and compiled PDF.
- `figure-1.pdf`, `figure-1.png`, and `make_figure.py`: original illustration of the exact integer pair region in dimension seven. It is not a computational certificate or an assumption of the proof.
- `index.html`, `reader.css`, and `build_reader.py`: full reader with native MathML converted from the TeX source.
- `card.json`, `citation.bib`, and `integration/`: result card, citation, exact reader-derived Notes excerpts and literal reviewed card math spans.
- `SHA256SUMS.txt` and `release-manifest.json`: exact payload inventory and local QA receipt.

To regenerate the figure, use Python 3 and Matplotlib:

```sh
python make_figure.py
```

To compile the paper with a complete TeX Live installation (LaTeX, Latin Modern, standard AMS packages, hyperref, microtype), run twice:

```sh
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
```

The supplied PDF was built with `SOURCE_DATE_EPOCH` set to 1798416000 (28 December 2026 UTC) and `FORCE_SOURCE_DATE=1`. For exact-source reader reproduction, use Pandoc with `--mathml` support and Python's lxml package after compiling the LaTeX twice, then run `python build_reader.py`. The `build_integration.py` script takes as its sole argument the path to the compatible site's `tools` directory (containing `math_markup.py` and `collect_note_public_excerpts.py`). It reads the card and full reader, validates the literal math spans, and writes the two integration sidecars. Do not copy the figure from another article or replace the native MathML with images.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
