# Unbounded diameter partitions by higher-dimensional cylinders

Alexander Tolmachev, OpenCombGeo, 27 December 2026.

The theorem shows that for every normed space with a C² positively curved unit sphere and every body of constant Minkowski width one, there are positively curved, nonconstant-width bodies of norm diameter one converging to it for which the optimized number of convex-base cylinders is finite but tends to infinity simultaneously for every common axis dimension from two through codimension one. When the limit body itself is C² with positive principal curvatures, convergence can be taken in the C² support-function topology. This contrasts the finite bound for ordinary line axes and for polytopal norms. It is not a claim about unrestricted Borsuk partitions, nor a counterexample to Heppes and Kuperberg's line-cylinder theorem.

The proof is analytic. It uses a finite-dimensional odd-polynomial jet construction, exact support perturbations preserving a finite list of diameter chords, and a compactness argument for convex bases. There is no numerical certificate on which the result depends.

## Build and reproducibility

- paper.tex, opencombgeo-journal.sty, figure-1.pdf: complete TeX source. Compile twice with pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex in a standard TeX Live installation.
- paper.pdf: complete proof.
- make_figure.py, figure-1.png, figure-1.pdf: a diagram for a selected slab axis, not a proof of the all-axis theorem. The script uses NumPy and Matplotlib and evaluates the opposite support points of the body with support function 1/2 + 0.1 z x^2 on the Euclidean unit sphere. It checks the unit chord lengths and strict separation of their projected intervals. Run python3 make_figure.py to regenerate the images.
- build_reader.py, index.html, reader.css: article reader; run after two TeX passes using Pandoc and Python lxml. Shared collection typography and navigation load at the usual site paths.
- card.json, citation.bib, integration/: card and citation, reviewed literal formula spans and reader-derived Notes excerpts.
- SHA256SUMS.txt, release-manifest.json: exact file identity.

## Research and authorship disclosure

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
