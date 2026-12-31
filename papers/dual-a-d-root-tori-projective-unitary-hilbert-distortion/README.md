# Exact Hilbert distortion of dual root-lattice tori of types A and D and projective unitary groups

[PDF](../../preprints/dual-a-d-root-tori-projective-unitary-hilbert-distortion.pdf) · [Read online](../../reading/dual-a-d-root-tori-projective-unitary-hilbert-distortion/index.html) · [Overview and history](../../notes/dual-a-d-root-tori-projective-unitary-hilbert-distortion/index.html)

This analytical manuscript resolves the uniform-root conjecture of Heimendahl–Lücke–Vallentin–Zimmermann for dual A-type root-lattice tori, evaluates the exact parity-dependent distortion of their previously known optimal D-type root-frequency embedding, and determines the exact intrinsic Hilbert distortion of projective unitary groups. The proof uses a sharp circular Fourier residual inequality, a finite face reduction with elementary trigonometric estimates, and matching explicit Fourier semidefinite-program certificates. The low-rank cases and old uniform D-root support are expressly distinguished. The figure illustrates the circle estimate and exact formula curves. The rational verifier checks arithmetic constants and finite small-rank cases only; the general proof is analytic. No human verification or Lean formalization is claimed. Two independent mathematical and bounded priority reviews were completed for each constituent theorem before unified manuscript preparation.

## Reproduce the article
Use Python 3, NumPy, Matplotlib, Pandoc, lxml, and a writable Tectonic cache with cached LaTeX dependencies and standard installed Latin Modern fonts. In this source directory, in a working copy:

```sh
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
python3 -B verify.py > verification.log
python3 -B make_figure.py
sh compile.sh
python3 -B build_reader.py
```

The rational verifier must print PASS.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
