# An exponential saving over the orthant bound for power-norm diameter partitions

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For each fixed finite 1 ≤ p < ∞, the own-gauge unit ball B_p^d admits, for sufficiently large d, a partition into at most exp((log 2−c_p)d) sets of powered diameter at most 2−η_p, with positive constants c_p and η_p. The proof uses a deterministic net on sparse coordinate supports, a random anchor-and-sign cell for points with many tiny coordinates, and a random sign cell allowing a controlled number of bounded-magnitude mismatches for the remaining points. Common-sign savings offset the aggregate opposite-sign excess. Finite-net thickening preserves a uniform strict diameter margin.

For fixed p ≥ 2, the old Pichugov Jung inequality transfers this estimate to arbitrary diameter-one subsets of ℓ_p^d, giving an exponential base strictly less than two and a fixed strict diameter margin. The bound improves the base two of the recent Bikeev–Voronov–Raigorodskii explicit Theorem 2 and implicit Lemma 3 estimates in the fixed large-exponent range (in particular p ≥ 4). Existing stronger near-Euclidean estimates are credited. The finite-dimensional Ivanov–Pichugov inequality and its immediate 2^d orthant corollary are old, not asserted new. Wang–Xue–Zong (2024) already established the general asymptotic upper bound with base two. For p=1 the earlier sharp OpenCombGeo cross-polytope homothetic covering entropy implies stronger own-ball diameter bounds; this special case is not asserted new.

The earlier random signed-coordinate and heavy-support/net methods of Chen–He–Wu (especially Lemmas 4.2–4.4 and Proposition 4.6 in their November 2026 v2) concern homothetic ball coverings and are explicitly credited, along with Chen–Gao–Li–Wu and the standard probabilistic-net argument. Our cells are arbitrary subsets, not translates. No general Boltyanski–Gohberg resolution, ambient theorem for p < 2, optimal exponent, uniform p→∞ estimate, or improvement to the special Euclidean/Manhattan bounds is claimed.

- paper.tex, opencombgeo-journal.sty, figure-1.pdf: complete LaTeX source.
- paper.pdf: compiled manuscript.
- figure-1.png, make_figure.py: reproducible coordinate-class schematic, not a proof certificate.
- index.html, reader.css, build_reader.py: native MathML reader and generator.
- card.json, citation.bib: card metadata and citation.
- integration/, build_integration.py: reviewed literal card math spans and exact reader-derived Notes excerpts.

Rebuild the figure with python3 make_figure.py (Matplotlib). Compile paper.tex twice using pdflatex -interaction=nonstopmode -halt-on-error. Run python3 build_reader.py (Pandoc and lxml), then python3 build_integration.py PATH_TO_SITE_TOOLS using the canonical OpenCombGeo site tools. To reproduce deterministic PDF metadata use SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1 (28 December 2026 UTC). Verify the distributed payload using SHA256SUMS.txt. The package does not deploy the site.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
