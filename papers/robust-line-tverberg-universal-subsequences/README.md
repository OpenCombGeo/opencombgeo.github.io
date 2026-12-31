# Sharp asymptotic bounds for robust Tverberg partitions on the line

[PDF](../../preprints/robust-line-tverberg-universal-subsequences.pdf) · [Read online](../../reading/robust-line-tverberg-universal-subsequences/index.html) · [Overview and history](../../notes/robust-line-tverberg-universal-subsequences/index.html)

This paper establishes an exact shortest-common-supersequence characterization of the robust line Tverberg problem for all separate interval budgets. It obtains the sharp uniform leading asymptotic (s−1)r² as r tends to infinity, for every s≥2, and the sharp fixed-r coefficient r(r−1)(s−1) with bounded additive error. The latter uses a two-sided weighted gap inequality, interval-cover LP duality and integrality, and the classical Stromquist–Woodall prescribed-ratio exact-share theorem; an elementary block LP rounding argument independently gives the same leading coefficient with a square-root error. For arbitrary fixed strictly positive heterogeneous budget ratios it establishes the exact leading coefficient by a certified finite-state maximum-cycle-mean approximation and an O(T^((r−1)/r)) remainder; the accompanying cycle_rate.py computes rational intervals for that coefficient. A companion result determines the exact maximum extended VC-dimension for ordinary VC-dimension one, with a higher-dimensional lower construction but no universal higher-dimensional exact formula. All general results are analytic. The separate finite diagnostic compares independent literal subsequence and interior-gap tests on 79,445 words and does not constitute a proof of the general statements.

## Reproduce the article

Python 3 with matplotlib and lxml, Pandoc, and cached Tectonic are required. Run from this source directory, in a working copy with a writable XDG_CACHE_HOME holding the previously cached Tectonic bundle:

```sh
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
python3 -B verify.py > verification.log
python3 -B cycle_rate.py --self-test >> verification.log
python3 -B make_figure.py
sh compile.sh
python3 -B build_reader.py
```

The gap figure is a schematic of the exact proofs, not a numerical experiment. Both finite diagnostics are entirely deterministic and use the Python standard library. To compute a coefficient interval for specific rational positive ratios, use e.g. `python3 -B cycle_rate.py 4 1 2 3` (first argument is grid resolution; computation can become expensive as resolution and number of colors grow). No claim that small-grid values are the exact heterogeneous limit. Two independent mathematical and bounded priority reviews of the exact original reduction and fixed-r and heterogeneous extensions passed. Article-level review and artifact validation remain distinct. No human verification or Lean formalization is claimed.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
