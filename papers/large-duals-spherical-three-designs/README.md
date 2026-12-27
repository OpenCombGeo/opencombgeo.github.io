# Large dual configurations of spherical three-designs

Alexander Tolmachev, OpenCombGeo, 27 December 2026.

The paper completely classifies finite, distinct-point, equal-weight spherical three-designs whose dual has more than half the sign-cube bound, in every ambient dimension at least three. In particular it obtains the exact second-largest dual cardinality and unique equality class in all those dimensions. The cross-polytope product has a full-dimensional dual which is not an isotropic set, answering Borodachov's question negatively for stiffness two. The same family disproves the reciprocal-minimum assertion of Conjecture 1.17 of Borodachov et al. (arXiv:2512.25037v2, 2026): it is PULB-optimal with full-dimensional universal minima, yet its points fail to minimize a strictly absolutely monotone exponential potential for the dual. This is stronger than failure of maximality alone. No higher-stiffness, weighted or repeated-point classification is claimed.

## Reproduce the manuscript, exact checks and reader

The proof is analytic. As an additional integer-arithmetic check, run `python3 check_counts.py` (Python 3.10 or later, standard library only). It checks the two finite binomial tables and separately enumerates all minimal odd-support covers of the sign cube in dimensions three through seven. The latter is a cross-check, not a dependency of the general theorem.

The provided vector figure is sufficient. Regenerate its PDF and PNG with `python3 make_figure.py` using NumPy and Matplotlib. The diagram displays the three-dimensional orthographic projections separately from the fourth coordinate; it is not a purported four-dimensional embedding in the plane.

Build with a standard TeX Live distribution including the packages in opencombgeo-journal.sty:

    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex

Then run `python3 build_reader.py` with Pandoc and Python lxml installed. It generates an HTML reader containing native MathML and the article's citation. The collection's current shared typography and navigation accompany the deployed reader; both registry sidecars in integration/ are bound to the reviewed edition. A fresh copy of the exact manuscript and source archive can be checked against SHA256SUMS.txt.

## Research and authorship disclosure

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
