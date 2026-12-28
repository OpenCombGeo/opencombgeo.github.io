# The spherical dimension law for pairs of diameter simplices

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

The note determines the least ambient dimension for two unit regular simplices with prescribed vertex counts, exact intersection size, diameter-one union and common sphere radius up to and including 1/sqrt(2). It distinguishes all parity and small unshared-side cases. The new ingredient is the exact inverse-functional cost and Perron balance in the known nonnegative bipartite Gram representation. The prior Gram representation, affine dimension and orthogonal block machinery are explicitly credited. The result is not a named Schur-conjecture disproof, an unrestricted nonspherical theorem, or a claim about larger radii.

Figure 1 is an illustration of the exact theorem for disjoint equal vertex counts 12 and 11. The script calculates the phase transition and endpoint directly from the formulas in Theorem 1; it is not a computational certificate or an optimization search. The proof in the paper is entirely analytic.

## Reproduction and integration

The archive contains the manuscript (paper.tex and paper.pdf), style file, source and rendered figures, a catalogue card, a standalone citation, the native-MathML reader and source-exact integration sidecars. Generate the figure and compile twice in an extracted folder using Python 3, Matplotlib, and a standard LaTeX installation:

    python3 make_figure.py
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The reader requires Pandoc and lxml; it uses paper.aux from the second LaTeX run for equation and statement labels. The integration step uses the current public renderer and Notes extractor only to generate the two local sidecars. It does not publish or deploy anything. SHA256SUMS.txt and release-manifest.json record integrity of the frozen files.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
