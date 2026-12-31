# Colored Tverberg partitions with a bounded number of colors

[PDF](../../preprints/colored-tverberg-balanced-splitting.pdf) · [Read online](../../reading/colored-tverberg-balanced-splitting/index.html) · [Overview and history](../../notes/colored-tverberg-balanced-splitting/index.html)

In an abstract convexity space, can the number of colors be independent of the number of rainbow parts when each color class is exactly large enough to give one point to every part? Yes. If disjoint convex sets can be separated by a halfspace, a quadratic number of colors in the Radon number suffices and is optimal in order along a sequence. Each part uses exactly one label of every color, and all hulls meet. With only point–convex-set separation, balanced splits give a quadratic bound with an extra logarithmic factor.

## Scope and reproducibility

The argument is analytic. It does not settle the sharp Euclidean colored Tverberg conjecture. The diagram illustrates the recursion, not the numerical threshold of the theorem.

Compile paper.tex with the supplied opencombgeo-journal.sty using sh compile.sh and XDG_CACHE_HOME set to a populated Tectonic cache, or use a compatible LaTeX environment. Generate the card preview with python3 -B make_figure.py (Matplotlib with DejaVu Sans). Use python3 -B build_reader.py with Pandoc and lxml after compilation for the native MathML reader.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
