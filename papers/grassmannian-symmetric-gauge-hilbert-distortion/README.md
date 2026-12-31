# Optimal Hilbert embeddings of Grassmannians with symmetric-gauge angular metrics

[PDF](../../preprints/grassmannian-symmetric-gauge-hilbert-distortion.pdf) · [Read online](../../reading/grassmannian-symmetric-gauge-hilbert-distortion/index.html) · [Overview and history](../../notes/grassmannian-symmetric-gauge-hilbert-distortion/index.html)

This analytical manuscript proves the exact least Hilbert distortion of every symmetric-gauge angular Grassmannian and the associated coordinate torus. The proof uses the classical projection embedding and Fourier analysis of arbitrary Lipschitz maps, not an optimization restricted to equivariant maps or finite-dimensional targets. Two independent mathematical and bounded priority reviews of the exact proof passed. The illustration shows closed-form corollaries, and the optional exact checker tests finite rational Ky Fan endpoint comparisons; the general proof is analytical. No human verification or Lean formalization is claimed.

## Reproduce the article
With Python 3 (matplotlib and lxml), Pandoc and cached Tectonic, run from this source directory, in a working copy:

```sh
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
python3 -B make_figure.py
python3 -B check.py > check.log
sh compile.sh
python3 -B build_reader.py
```

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
