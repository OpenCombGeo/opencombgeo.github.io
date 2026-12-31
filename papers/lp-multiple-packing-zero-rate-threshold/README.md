# The zero-rate threshold for multiple packings in ℓp balls

[PDF](../../preprints/lp-multiple-packing-zero-rate-threshold.pdf) · [Read online](../../reading/lp-multiple-packing-zero-rate-threshold/index.html) · [Overview and history](../../notes/lp-multiple-packing-zero-rate-threshold/index.html)

The paper characterizes the zero-rate threshold for finite-p bounded multiple packings and fixed list size. The scalar optimization is effective for fixed computable p. It does not give a closed-form optimizer in general, determine the full positive-rate function, or treat unbounded constellations. The ordinary pair case, Euclidean case, and finite-alphabet antecedents are credited explicitly.

The proof is analytical. The common-label diagram is illustrative only. There is no computational certificate: the finite approximation algorithm is specified mathematically, not implemented as a numerical experiment. Two independent mathematical and bounded priority reviews of the argument were conducted. No human verification or Lean formalization is claimed.

## Reproduce the article
Use Python 3, Matplotlib, lxml, Pandoc, Latin Modern and a writable Tectonic cache containing the LaTeX dependencies. Run from this source directory, in a working copy:

```sh
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
python3 -B make_figure.py
sh compile.sh
python3 -B build_reader.py
```

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
