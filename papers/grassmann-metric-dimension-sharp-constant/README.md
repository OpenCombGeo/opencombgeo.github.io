# The asymptotic metric dimension of Grassmann graphs

[PDF](../../preprints/grassmann-metric-dimension-sharp-constant.pdf) · [Read online](../../reading/grassmann-metric-dimension-sharp-constant/index.html) · [Overview and history](../../notes/grassmann-metric-dimension-sharp-constant/index.html)

This analytical manuscript gives the exact leading coefficient of the metric dimension of Grassmann graphs for every fixed prime power and fixed subspace dimension at least two. The proof uses a geometric covering lower bound and a random greedy or conflict-free matching upper construction. It includes a separate elementary factor-two construction. Two independent mathematical and bounded priority reviews of the exact proof passed. The finite consistency checker verifies 81 rank-cost relaxations and the binary conflict example; the full all-parameter theorem is proved analytically. No human verification or Lean formalization is claimed.

## Reproduce the article
With Python 3 (matplotlib and lxml), Pandoc and cached Tectonic, run from this source directory, in a working copy:

```sh
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
python3 -B make_figure.py
python3 -B check.py > check.log
sh compile.sh
python3 -B build_reader.py
```

Figure 1 illustrates a binary conflict pattern; it is not a computational proof of the theorem.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
