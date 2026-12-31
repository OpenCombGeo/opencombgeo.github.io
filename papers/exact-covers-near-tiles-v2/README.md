# Exact point coverings and translative tiles

[PDF](../../preprints/exact-covers-near-tiles-v2.pdf) · [Read online](../../reading/exact-covers-near-tiles-v2/index.html) · [Overview and history](../../notes/exact-covers-near-tiles/index.html) · [First edition](../../preprints/exact-covers-near-tiles.pdf)

Alexander Tolmachev, 31 December 2026 · v2 (first published 25 December 2026).

A convex body admits exact covers of every finite point set with prescribed multiplicity q if and only if it admits a translative q-tiling, allowing repeated copies in the whole-space tiling. The article establishes lower and upper bounds on the finite exact-cover threshold in terms of the deficits of periodic multiple packing and covering densities. The upper bound supplies a cubical mesh that obstructs exact covering. The corresponding congruent-copy theorem has constants depending additionally on a circumscribed-to-inscribed radius ratio.

## History

- **25 December 2026, v1:** [Exact point coverings near a translative tile](../../preprints/exact-covers-near-tiles.pdf) proves the sharp order ε⁻² for clipped planar lattice tiles at multiplicity one, and for rounded planar lattice tiles at every fixed multiplicity. The [first-edition source](https://github.com/OpenCombGeo/opencombgeo.github.io/blob/d0521f221349c084f94e8edfe1f2c9babc7737f6/papers/exact-covers-near-tiles/paper.tex) remains available.
- **31 December 2026, v2:** The original planar results and their proofs are retained. The new general theorems characterize infinite exact-cover thresholds and bound finite thresholds in terms of the two periodic density deficits, with a fixed-body congruent-copy extension. The discussion of prior work now includes Chun’s and Roch’s accepted 2026 doctoral theses. No improved numerical bound for unit disks, optimal general deficit exponent, or uniform congruent packing-covering inequality of Kuperberg is claimed.

## Build

All proofs are analytic. The schematic figure is the same illustration of the two corner-scale limiting shapes as in the first edition. The figure is supplied; regenerate it optionally with `python3 figure.py`. With a writable cached Tectonic bundle in `XDG_CACHE_HOME`, Python 3, lxml and Pandoc installed, run in this edition's source directory (copy the canonical card from the same commit first, if it is not already present):

```sh
cp ../exact-covers-near-tiles/card.json . # if needed
sh compile.sh
python3 -B build_reader.py
```

The commands generate `paper.pdf` and the native-MathML `index.html`. The latter, with its figure, is deployed under `reading/exact-covers-near-tiles-v2/` at the collection root. The current article's metadata are in the canonical card; this edition has its own citation. The prior edition is not overwritten.

## Review

Independent AI reviews checked the new mathematical argument and searched for relevant prior work; literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
