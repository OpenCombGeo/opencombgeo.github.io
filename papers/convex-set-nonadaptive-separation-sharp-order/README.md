# The order of nonadaptive separation by planar convex sets

[PDF](../../preprints/convex-set-nonadaptive-separation-sharp-order.pdf) · [Read online](../../reading/convex-set-nonadaptive-separation-sharp-order/index.html) · [Overview and history](../../notes/convex-set-nonadaptive-separation-sharp-order/index.html)

This article proves the sharp order of the number of convex queries needed to separate a planar point set in general position without adaptive information. The bounds have asymptotic lower coefficient 2/3 and upper coefficient 1 in units of n/log_2 n; the exact coefficient remains open. The upper bound applies in every fixed dimension at least two, without a matching lower bound in dimensions at least three. The manuscript addresses one hidden point, not multiple defectives or containment/intersection separation of k-subsets. Two independent mathematical and bounded priority reviews of the strengthened proofs passed. The Gerbner–Tóth hull and twin methods and the simultaneous dense-family separation framework of Lángi et al. are credited. No numerical certificate is required; the figure illustrates the one-query trace argument and does not replace the proof. No human verification or Lean formalization is claimed.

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
