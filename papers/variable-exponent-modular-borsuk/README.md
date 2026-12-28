# Diameter partitions for coordinate-dependent power norms

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For every fixed finite upper bound P ≥ 1 and every finite-dimensional profile 1 ≤ p_i ≤ P, put F(x) = sum_i |x_i|^(p_i). In sufficiently large dimension d the modular unit ball admits a cover by at most exp((log 2−c_P)d) sets of modular diameter at most 2−η_P. Both constants are positive and depend only on P, not on how the coordinate exponents vary. This is an adaptation of the earlier public OpenCombGeo constant-power three-class construction: sparse-coordinate nets, a random anchor cell for points with many tiny coordinates, and a random bounded-magnitude-mismatch sign cell. The mixed-profile estimate uses the individual modular powers, a uniform scalar excess and a Luxemburg-norm thickening.

For finite profiles p_i ≥ 2, the modular center theorem gives a translated sublevel containing an arbitrary bounded positive-diameter set: its modular radius is at most d/(2(d+1)) times its modular diameter, with no uniform bound on the exponents required. The proof uses the classical contact-functional, Hölder and negative-type method. This gives the ordinary Borsuk bound 2^d in the Luxemburg norm. Coordinate-dependent scaling then transfers the strict exponential saving uniformly for all profiles 2 ≤ p_i ≤ P, with a fixed smaller-diameter margin.

The fixed-power result is already public and explicitly credited, along with Chen–He–Wu's heavy-coordinate, net and sign methods, the old finite-dimensional Jung estimates and general asymptotic base-two bound. Alfuraidan–Khamsi–Manav's relative modular radii and Zhang's norm Jung contact method are previous results; our center is free in the ambient space and its sublevel retains the coordinate-dependent power profile. No novelty is claimed for homogeneous powers or the classical dual method, and no ambient transfer below exponent two, general normed-space theorem, optimal constant, or uniform saving as P tends to infinity is asserted.

- paper.tex, opencombgeo-journal.sty, figure-1.pdf: complete LaTeX source.
- paper.pdf: compiled manuscript.
- figure-1.png, make_figure.py: reproducible illustrative sublevel sets (not a proof of the cover).
- index.html, reader.css, build_reader.py: native MathML reader and generator.
- card.json, citation.bib: card metadata and citation.
- integration/, build_integration.py: reviewed literal card math spans and exact reader-derived Notes excerpts.

Rebuild the figure with python3 make_figure.py (Matplotlib). Compile paper.tex twice using pdflatex -interaction=nonstopmode -halt-on-error. Run python3 build_reader.py (Pandoc and lxml), then python3 build_integration.py PATH_TO_SITE_TOOLS using the canonical OpenCombGeo site tools. To reproduce deterministic PDF metadata use SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1 (28 December 2026 UTC). Verify the distributed payload using SHA256SUMS.txt. The package does not deploy the site.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
