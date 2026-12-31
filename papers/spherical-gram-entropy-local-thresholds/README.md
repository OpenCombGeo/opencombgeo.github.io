# Local Gram entropy thresholds and critical radii in random spherical configurations

[PDF](../../preprints/spherical-gram-entropy-local-thresholds.pdf) · [Read online](../../reading/spherical-gram-entropy-local-thresholds/index.html) · [Overview and history](../../notes/spherical-gram-entropy-local-thresholds/index.html)

This paper establishes a largest-principal-subpattern log-determinant threshold for robust fixed-size spherical configuration families and independent pools of unequal exponential sizes. It gives a corresponding alteration bound, and computes explicit distinct curvature constants for the ordinary and average-radius multiple-packing events with the same known first-order threshold. Schubr's recent marked spectral Gram law already contains the general rare-event machinery; the differential is the arbitrary family/colored threshold, alteration, and explicit geometric curvature calculation. All proofs are analytic; neither a computational theorem checker nor an optimal deterministic packing rate is claimed.

## Reproduce the article

Python 3 with numpy, matplotlib and lxml, Pandoc, and cached Tectonic are required. Run from this source directory, in a working copy, with a writable XDG_CACHE_HOME holding the previously cached Tectonic bundle:

```sh
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
python3 -B make_figure.py
sh compile.sh
python3 -B build_reader.py
```

The graph plots exact formulas in Sections 2 and 4, not Monte Carlo data or an experimental theorem check. Two independent mathematical and bounded priority reviews of the exact proof passed. Article-level review and artifact validation remain distinct. No human verification or Lean formalization is claimed.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
