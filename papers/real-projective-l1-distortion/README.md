# The sharp asymptotic L₁ distortion of real projective spaces

[PDF](../../preprints/real-projective-l1-distortion.pdf) · [Read online](../../reading/real-projective-l1-distortion/index.html) · [Overview and history](../../notes/real-projective-l1-distortion/index.html) · [Verification ZIP](../../verification/real-projective-l1-distortion.zip)

What is the limiting least L₁ distortion of geodesic real projective space as its dimension tends to infinity?

The limit is an explicit one-variable Gaussian threshold constant C\*, with 1.37335 &lt; C\* &lt; 1.37336. The same constant is an upper bound in every dimension and the sharp limiting supremum for finite-subset ℓ₁ distortion. Gaussian radial cuts give the upper bound; Viana's real-projective isoperimetric classification and a mean-pair coarea comparison give a matching limit. An exact rational rank reduction proves that one-dimensional Gaussian thresholds minimize the limiting comparison. No fixed-dimensional equality is claimed.

## Reproduce the article

Run the following commands in this source directory, in a working copy. Use Tectonic with its TeX bundle in a writable `XDG_CACHE_HOME`, Python 3, Pandoc and lxml. The figure is supplied; to regenerate it, run `python3 -B make_figure.py` with Matplotlib and NumPy installed.

```sh
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
sh compile.sh
python3 -B build_reader.py
```

The build produces `paper.pdf` and the MathML reader `index.html`. The reader uses the collection’s relative links.

## Verification

Run `unzip ../../verification/real-projective-l1-distortion.zip -d verification` and follow the [verification instructions](VERIFICATION-README.md) from the extracted directory.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
