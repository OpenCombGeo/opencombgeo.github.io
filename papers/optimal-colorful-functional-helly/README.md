# Optimal thresholds in functional Helly theorems

Alexander Tolmachev, 26 December 2026.

The colorful theorem answers the optimal-count question of Ivanov and Naszódi. In one family, retaining at most 2d+1 functions attains the optimal dth-root loss of order √d. The proofs exploit a common supporting halfspace of the classical ratio-of-uniforms lift: an auxiliary sign in Ivanov’s two-bases method and a prescribed row in Chang’s sparse contact determinant. Friedland’s larger-budget result and matching lower bound are credited. We do not claim a sharp dimensional loss for distinct colors, or a new ordinary convex-body volume theorem. All proofs are analytic.

## Reproduction

Run `python3 make_figure.py` (Matplotlib); compile `paper.tex` twice with pdfLaTeX; run `python3 build_reader.py` (Pandoc and lxml) to build the native MathML page. The figure illustrates the indicator of [−2, 0.55] and 1.44 times the indicator of [−0.45, 1.45]. Its dark lifted triangle has area half the common mass. Verify integrity with `sha256sum -c SHA256SUMS`. The build writes only local files and does not publish the site.
