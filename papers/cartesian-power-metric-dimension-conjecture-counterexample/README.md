# A counterexample to the Cartesian-power metric dimension conjecture

[PDF](../../preprints/cartesian-power-metric-dimension-conjecture-counterexample.pdf) · [Read online](../../reading/cartesian-power-metric-dimension-conjecture-counterexample/index.html) · [Overview and history](../../notes/cartesian-power-metric-dimension-conjecture-counterexample/index.html)

Does the number of vertices of a fixed connected graph determine the leading asymptotic of the metric dimension of its Cartesian powers? No. The Johnson graph on the 21 pairs of a seven-element set violates the coefficient conjectured by Jiang and Polyanskii. A separate family built from a wheel gives a relative gap exceeding one percent for sufficiently large fixed members. The exact asymptotic for the six-vertex graph singled out by the authors remains open.

## Reading the constructions

The vertices of J(7,2) are the edges of a complete graph on seven vertices. Two vertices are adjacent exactly when their pairs share an endpoint. The card depicts these 21 pairs, not the 21-by-21 adjacency matrix. The mathematical argument concerns optimal deterministic resolution, not independently sampled landmarks.

The other construction uses the six rim vertices of a wheel and at most one hub coordinate per vertex. Only the small wheel is drawn and checked. No enormous product graph is generated. The section concerning the six-vertex case proves limitations of particular methods, not its metric dimension.

The appendix classifies the strict improvement for the single-factor Fourier bound on Johnson graphs of pairs. Equality for that bound does not determine the true metric dimension. The checker verifies the exact small cases and arithmetic in the phase constructions.

## Reproduce the article

- Run python3 -B verify.py with assertions enabled to reproduce the finite checks. Compare the output with verification.log. The inequalities in the manuscript are proved analytically; the diagnostic is not a substitute for the proofs.
- Run python3 -B make_figure.py with Matplotlib installed. This draws the Johnson preview in figure-1.png and runs figures/wheel.py for the separate wheel illustration. For the latter only, use python3 -B figures/wheel.py.
- Run sh compile.sh with XDG_CACHE_HOME set to a populated Tectonic cache, or compile paper.tex with the included opencombgeo-journal.sty using a compatible LaTeX installation. The wheel illustration should already be present in figures/.
- After compilation use python3 -B build_reader.py (Pandoc and lxml) to create the MathML text. The relative links in that text assume the standard collection layout.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
