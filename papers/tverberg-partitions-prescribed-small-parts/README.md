# Prescribed-size Tverberg partitions in convexity spaces

[PDF](../../preprints/tverberg-partitions-prescribed-small-parts.pdf) · [Read online](../../reading/tverberg-partitions-prescribed-small-parts/index.html) · [Overview and history](../../notes/tverberg-partitions-prescribed-small-parts/index.html)

One self-contained article answers the two parts of Cho–Holmsen–Jung–Liu's Question 3.21. The prescribed-size local-to-global transfer proves linear growth for each fixed local threshold and prescribed sizes. The cyclic finite convexity construction refutes the stronger proposed exact coefficient even for the ordinary third Tverberg number. The manuscript does not prove the exact extremal value of that number.

## Reproduce the article

- paper.tex — complete manuscript
- opencombgeo-journal.sty — standard layout style
- verify.py — wrapper for two standard-library Python diagnostics
- verify_averaging.py — exact small ordered-template count and threshold diagnostic
- verify_counterexample.py — exact cyclic pairings, convexity-hull and partition diagnostic
- figure.svg — illustrative reader/card preview source
- README.md — this document

Run sh compile.sh with XDG_CACHE_HOME pointing to a populated Tectonic cache, or use a suitable LaTeX distribution. Run python3 -B make_figure.py with Inkscape installed to render the preview, and python3 -B build_reader.py with Pandoc and lxml to regenerate the reader after compilation. From this source directory, in a working copy run python3 -B verify.py. Expected output:

templates=6 permutations=51960 assignments=8580 thresholds=9450
PASS: exact finite diagnostics of averaging and rounding only
old_CHJL_balanced_failure=PASS
cyclic_pairings=35 points=63 generators=56
balanced_quadruples=595665 unpartitionable_3_partitions=301
PASS: R=4; ordinary and prescribed-size r_3>=8

The first diagnostic tests the permutation marginal distributions of six ordered block templates, and checks exact integer threshold arithmetic. The second reconstructs the cyclic family from its five base pairings, defines hulls by integer bit masks, exhaustively checks every four-point subset for a 2+2 Radon partition, and checks every three-part partition of the seven original points for nonintersection. It also checks the explicit balanced failure in the earlier all-pairings Cho–Holmsen–Jung–Liu model. All main proofs are analytical and independent of these finite diagnostics.

The preview shows the logical anchor mechanism and five cyclic pairing labels. No figure is needed by the proof. The code is deterministic, uses no third-party mathematical packages, and performs no network access.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
