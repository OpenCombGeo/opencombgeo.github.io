# Macroscopic chordal entropy, rate distortion, and packing on unitary groups

[PDF](../../preprints/unitary-chordal-entropy-rate-distortion-packing.pdf) · [Read online](../../reading/unitary-chordal-entropy-rate-distortion-packing/index.html) · [Overview and history](../../notes/unitary-chordal-entropy-rate-distortion-packing/index.html)

This analytical manuscript uses the classical unitary matrix free energy to give exact macroscopic covering and quantization limits at fixed normalized chordal distortion. It includes a comparison of two classical Hamming-type upper volume exponents with an explicitly evaluated cap-restriction packing upper, and a fixed-distortion counterexample to the universal Hamming-type upper-rate reading of Equation (80) in the accessible arXiv:1506.07259v1. The proof is analytical; verify.py checks rational constants only and make_figure.py illustrates the derived formulas. Reproductions lie in the unquotiented unitary group. No claim is made about whether a subsequent journal version includes the same equation, or about the optimal packing exponent. Two independent full AI-based reviews of the mathematical source and priority scope passed; no human or Lean verification is claimed.

## Reproduce the article
Use Python 3, Matplotlib, NumPy, lxml, Pandoc, Latin Modern and a writable Tectonic cache containing the LaTeX dependencies. Run from this source directory, in a working copy:

```sh
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
python3 -B verify.py > verification.log
python3 -B make_figure.py
sh compile.sh
python3 -B build_reader.py
```

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
