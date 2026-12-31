# Large simultaneous multiplicity gaps for prescribed planar distances

[PDF](../../preprints/planar-prescribed-distance-multiplicity-gaps.pdf) · [Read online](../../reading/planar-prescribed-distance-multiplicity-gaps/index.html) · [Overview and history](../../notes/planar-prescribed-distance-multiplicity-gaps/index.html)

Can several prescribed planar distances be made the most frequent in a fixed order, with superlinear gaps between their multiplicities even when the number of distances grows? For every fixed B > 0 and positive ε, uniformly for 2 ≤ k ≤ exp(B√ln n), all prescribed k distances can be made the most frequent in the specified order. Every successive gap is at least (n/k²) exp((ln 2−ε) ln n/(ln k+ln ln n)), with n/k instead for the final gap. The leading coefficient ln 2 for fixed k is exact within the generic full-lattice-disk class, not in the unrestricted plane.

## Scope and reproducibility

The proof is analytic and existential. Neither the schematic nor a finite numerical check is needed to establish the theorem. The matching upper bound is restricted to generic unions of full square-lattice disks; no optimality claim concerns arbitrary planar sets. Render figure-1.png from the original SVG embedded in make_figure.py before compiling the paper.

Compile paper.tex with the supplied opencombgeo-journal.sty using sh compile.sh and XDG_CACHE_HOME set to a populated Tectonic cache, or use a compatible LaTeX environment. Generate the card preview with python3 -B make_figure.py (Inkscape with DejaVu Sans). Use python3 -B build_reader.py with Pandoc and lxml after compilation for the native MathML reader.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
