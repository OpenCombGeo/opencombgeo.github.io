# The small-distortion rate of nearly equilateral sets in power norms

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For fixed 1 ≤ p < ∞, let M_p(d, ε) be the largest cardinality of a subset of ℓ_p^d having all distinct pairwise distance powers in [1−ε, 1]. For small ε, log M_p is at most O_p(d ε^(2−1/p) log²(2/ε) + log(2/ε)); for 1 ≤ p ≤ 2 the exponent of ε improves to 2. A large-coordinate entropy partition, relative-bin polynomial approximation, and negative-type Hilbert projection followed by a symmetric-tensor trace test give the estimates. The latter strengthens the earlier Lee–Moharrami dimension bound for an approximately embedded equilateral metric in ℓ_1. It is not a claim about their stronger star-metric bound, which assumes a distinguished center. Random words from known large equilateral alphabets give a lower logarithmic cardinality rate Ω_p(ε² log(2/ε)) when 4j < p < 4j+2, so the exponential rate for 1 ≤ p < 2 is determined up to one logarithmic factor.

For a real d-dimensional space containing an isometric cube subspace of codimension 1 ≤ r ≤ d/2, the logarithm of the dual equilateral number is O(r log(ed/r) + log(2d)); a suitable near-isometric version holds as well. In particular Swanepoel's conjectured dual product inequality follows for sequences with an asymptotically full-dimensional almost-isometric cube subspace. This does not resolve the general conjecture. Related almost-full-dimensional coordinate-power subspaces yield subexponential equilateral cardinality.

Classical binary lower bounds, large exact equilateral alphabets, scalar polynomial and negative-type tools, and the rank estimate are credited explicitly. The earlier public OpenCombGeo moving-distortion result provides a stronger polynomial-cardinality threshold in its stated range and the antecedent tensor test. No new even-integral p bound, general dual inequality, general L_p subspace theorem, or exponential-rate limit is claimed.

- paper.tex, opencombgeo-journal.sty, figure-1.pdf: complete LaTeX source.
- paper.pdf: compiled manuscript.
- figure-1.png, make_figure.py: reproducible scalar-bin illustration, not a proof certificate.
- index.html, reader.css, build_reader.py: native MathML reader and generator.
- card.json, citation.bib: card metadata and citation.
- integration/, build_integration.py: reviewed literal card math spans and exact reader-derived Notes excerpts.

Rebuild the figure with python3 make_figure.py (Matplotlib and NumPy). Compile paper.tex twice using pdflatex -interaction=nonstopmode -halt-on-error. Then run python3 build_reader.py (Pandoc and lxml); for integration sidecars run python3 build_integration.py PATH_TO_SITE_TOOLS using the canonical OpenCombGeo site tools. To reproduce deterministic PDF metadata use SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1 (28 December 2026 UTC). Verify the distributed payload using SHA256SUMS.txt. The package does not deploy the site.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
