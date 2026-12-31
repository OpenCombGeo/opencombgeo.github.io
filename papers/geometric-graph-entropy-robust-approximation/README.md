# Graph entropy for exact geometric relations and robust finite approximations

[PDF](../../preprints/geometric-graph-entropy-robust-approximation.pdf) · [Read online](../../reading/geometric-graph-entropy-robust-approximation/index.html) · [Overview and history](../../notes/geometric-graph-entropy-robust-approximation/index.html)

This analytical manuscript establishes an unrestricted measurable-set-system graph entropy theorem, then obtains robust finite approximations and a fractional-cover dual for literal closed geometric relations. Its torus results characterize the local feasible hull and maximum-entropy Radon source measures for bipartite finite-translation graphs. The literal relation is distinct from the ordinary graphon, which ignores product-null edges. Two independent mathematical and bounded priority reviews of the exact proof passed, including independent reviews of the torus extension. The figure illustrates the sinusoidal-source threshold for irrational shifts only, and is not a numerical certificate. No human verification or Lean formalization is claimed.

## Reproduce the article
With Python 3 (NumPy, matplotlib and lxml), Pandoc and cached Tectonic, run:

```sh
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
python3 -B make_figure.py
sh compile.sh
python3 -B build_reader.py
```

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
