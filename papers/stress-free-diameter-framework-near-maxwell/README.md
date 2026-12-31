# Stress-free diameter frameworks near the Maxwell bound

[PDF](../../preprints/stress-free-diameter-framework-near-maxwell.pdf) · [Read online](../../reading/stress-free-diameter-framework-near-maxwell/index.html) · [Overview and history](../../notes/stress-free-diameter-framework-near-maxwell/index.html)

This package contains the analytic manuscript, native MathML reader, reproducible figure, and exact symbolic consistency checker. The mathematical argument has received two independent AI mathematical and bounded priority reviews. The checker verifies the exact Gram, root-sign, derivative, barycentric, Maxwell and edge-count identities; the geometric and stress arguments are proved analytically in the manuscript. No numerical stress-rank certification, human verification, or Lean formalization is claimed. The result does not determine the exact general additive term.

To reproduce the PDF, reader, figure and checker using Python 3 (SymPy, matplotlib, lxml), Pandoc and cached Tectonic, run:

```sh
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
python3 -B make_figure.py
python3 -B check.py > check.log
sh compile.sh
python3 -B build_reader.py
```

Figure 1 illustrates a sample construction; the proof covers all parameters stated in the theorem.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
