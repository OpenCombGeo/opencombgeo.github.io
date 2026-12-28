# Even-sign-invariant diameter multicovers and illumination of products

This archive contains one OpenCombGeo research note, native online reading page, publication card, reproducible figure and exact mathematical excerpt sidecars. It determines the number of indexed sets in a strict j-fold cover of a maximum-norm product of centrally symmetric balls, with the cover multiset invariant under flips of an even number of factors. The exact value is 2^(r-1)(A+2j), where A=sum_i(m_i-1), r>=2 and all factor dimensions m_i>=3. Each factor must admit a continuous odd boundary map sending diametral pairs to antipodal unit vectors; this includes strictly convex and smooth balls. Its lower bound requires no such boundary map. The same formula holds for j-fold illumination with that symmetry for arbitrary smooth convex factors, even nonsymmetric ones. Both unrestricted counts are bounded but not determined.

The symmetry belongs to the family, not to the individual sets. The two-factor invariant illumination formula is exactly twice the already-known multiple X-ray number (at most one orientation illuminates a given boundary point). The new illumination scope is therefore r>=3. The strict-subset theorem uses a projection and Borsuk–Ulam argument for arbitrary smaller-diameter subsets, including the two-factor case. No general unrestricted product equality, arbitrary bounded-set space-wide assertion, planar-factor theorem, new single-sphere or fractional-growth claim is made.

## Build and verification

The proofs are analytic; the figure illustrates the two parity classes for three factors and is not a computational certificate.

With Python 3 (Matplotlib) and LaTeX, run:

```sh
python3 make_figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
```

Generate the native HTML reader with Pandoc, Python 3 and lxml; generate the literal card formula spans and exact reader-derived Notes excerpts with the current public renderer:

```sh
python3 build_reader.py
python3 build_integration.py /path/to/public/site/tools
```

The latter command requires the public OpenCombGeo math_markup.py and collect_note_public_excerpts.py. The integration JSON files are additive sidecars, not an update operation. Author QA used an isolated one-card fixture with the actual public renderer. See release-manifest.json for the scope, review status, measured checks and intended installation paths. SHA256SUMS.txt checks the exact supplied payload; fresh LaTeX output may depend on the compiler configuration.

## Prior results

The single-sphere Gale–Stahl and Fiedler hemisphere results, Hujter–Lángi multiple Borsuk framework and Theorem 4 (Euclidean ball count, Gaussian map and distance-form Borsuk–Ulam argument), Lángi–Naszódi normed-space framework, Sriamorn's multiple illumination lower bound, classical product illumination literature, Davis and OpenAI Codex's December 2026 product normal bound and fractional product analysis, and earlier public OpenCombGeo multiple X-ray and strict fractional Borsuk maximum-product papers are credited precisely. The earlier two-factor X-ray theorem already uses a signed product of moment-curve polynomials and orthogonal selection; this note extends that method rather than claiming its invention or the old two-factor illumination result. The exact even-sign-invariant family count in the strict-cover setting and in illumination of three or more smooth factors is the contribution. The known fractional slope and ordinary product lower method are not independently novel.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
