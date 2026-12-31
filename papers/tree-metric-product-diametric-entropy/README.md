# Diameter bounds for products of finite tree metrics

[PDF](../../preprints/tree-metric-product-diametric-entropy.pdf) · [Read online](../../reading/tree-metric-product-diametric-entropy/index.html) · [Overview and history](../../notes/tree-metric-product-diametric-entropy/index.html)

The manuscript proves a uniform additive logarithmic approximation for maximum anticodes and half-diameter balls in products of arbitrary finite marked tree metrics, with positive real edge lengths and unmarked Steiner vertices permitted. It gives a scalar entropy profile, an explicit weighted mixed Hamming specialization, and diameter partition estimates for transitive factors only. The Euclidean interpretation concerns embedded finite vertices and ball centers restricted to embedded tree-product vertices. The old tree-median matching duality, four-point characterization, exact path-grid and homogeneous Hamming results, and earlier Hamming prefix-score upper-bound principle are credited. All proofs are analytic; the figure is explanatory, not a certificate.

## Reproduce the article
Use Python 3 with NumPy and Matplotlib, Pandoc, lxml, and a writable Tectonic cache containing the LaTeX dependencies. Run the following commands from this source directory, in a working copy:

```sh
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
python3 -B make_figure.py
sh compile.sh
python3 -B build_reader.py
```

Two independent mathematical and bounded priority reviews of the weighted Hamming proof and two independent reviews of the tree extension passed. No human verification or Lean formalization is claimed. See the manuscript for the complete mathematical arguments.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
