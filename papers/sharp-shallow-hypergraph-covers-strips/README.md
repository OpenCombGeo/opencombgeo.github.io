# Sharp asymptotics for shallow covers of regular hypergraphs and axis-parallel strips

[PDF](../../preprints/sharp-shallow-hypergraph-covers-strips.pdf) · [Read online](../../reading/sharp-shallow-hypergraph-covers-strips/index.html) · [Overview and history](../../notes/sharp-shallow-hypergraph-covers-strips/index.html)

How small can a universal shallow hitting bound be for regular r-uniform hypergraphs and equal-cardinality axis-parallel strips in d dimensions? The leading bounds are t(r) = e ln r + O(ln ln r) for regular hypergraphs and T(d) = e ln d + O(ln ln d) for strips. A single formula using binary relative entropy also describes prescribed degrees and strip sizes in intervals of bounded ratio, up to a uniform additive error of order log log. Exact finite thresholds are not claimed.

## Scope and reproducibility

Sections 3–5 give the universal bounds, while Section 6 proves the uniform profile for prescribed sizes. The proof is analytic. Run python3 -B verify.py to reproduce verification.log: these are finite grid and arithmetic sanity checks for Sections 3–5, not a proof of the asymptotics. The original SVG illustration is included in make_figure.py. Render figure-1.png before compiling the paper.

Compile paper.tex with the supplied opencombgeo-journal.sty using sh compile.sh and XDG_CACHE_HOME set to a populated Tectonic cache, or use a compatible LaTeX environment. Generate the card preview with python3 -B make_figure.py (Inkscape with DejaVu Sans). Use python3 -B build_reader.py with Pandoc and lxml after compilation for the native MathML reader.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
