# Dimension dependence in discrete Helly and piercing theorems for boxes

[PDF](../../preprints/discrete-box-fractional-helly-piercing-dimension.pdf) · [Read online](../../reading/discrete-box-fractional-helly-piercing-dimension/index.html) · [Overview and history](../../notes/discrete-box-fractional-helly-piercing-dimension/index.html)

How do the discrete Helly, fractional intersection and piercing bounds for axis-parallel boxes depend on dimension? The pairwise forcing number and the discrete piercing number for fixed p grow doubly exponentially with dimension. The gap between one and the fractional threshold decreases doubly exponentially. These bounds establish the growth scale, not its exact leading constant.

## Scope and verification

All proofs are analytical. The finite family of pairwise intersecting boxes of depth two, its multipartite enlargement, and the argument using three ordered boxes play different roles. In the enlargement only pairs from distinct classes are guaranteed to meet at the specified points. The resulting density statement is not a family of arbitrarily many pairwise intersecting traces at depth two. The piercing bounds do not assert the optimal dependence on p or settle the planar three-point question.

The preview shows the mechanism for three ordered boxes, not the high-dimensional construction. Their lower corners are (0,0), (1,1) and (2,2), and their upper corners are (5,4), (6,5) and (7,6). The middle box contains the full intersection of the other two, including the point (3,3).

## Building

Use sh compile.sh with XDG_CACHE_HOME set to a populated Tectonic cache, or compile paper.tex with the supplied opencombgeo-journal.sty in a compatible LaTeX environment. Use python3 -B make_figure.py (Matplotlib) to draw the preview and python3 -B build_reader.py (Pandoc and lxml) after compilation for the native MathML reader.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
