# All possible ranges of edge-colored distance graphs

[PDF](../../preprints/unbounded-two-distance-graph-ranges.pdf) · [Read online](../../reading/unbounded-two-distance-graph-ranges/index.html) · [Overview and history](../../notes/unbounded-two-distance-graph-ranges/index.html) · [Verification ZIP](../../verification/unbounded-two-distance-graph-ranges.zip)

For injective placements of a finite edge-colored graph in the Euclidean plane, the possible ranges of positive edge-length parameters are precisely the rational semialgebraic sets invariant under common positive scaling. For two colors, normalizing the first length to one gives all finite unions of positive intervals with algebraic finite endpoints, including unbounded rays.

## Scope and prior work

Miklós Laczkovich observed the necessity of the algebraic-endpoint condition. Péter Ágoston proved sufficiency when the range is bounded above and bounded away from zero. The article removes both bounds and answers Problem 3.4.8 in [Ágoston’s dissertation](https://doi.org/10.15476/ELTE.2026.010) (p. 65). The dissertation uses positive parameters. The paper treats the zero second length separately under the convention of [the preprint](https://arxiv.org/abs/2601.07828v1). For Problem 3.4.11 it addresses more distances in the plane, not higher dimensions.

## Reproduce the article

Run in this source directory with a writable Tectonic bundle cache in `XDG_CACHE_HOME`, Python 3, Pandoc and lxml. The figure is supplied. To regenerate it, run `python3 -B make_figure.py` with Matplotlib and NumPy installed.

```sh
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
python3 -B check_anchor.py
sh compile.sh
python3 -B build_reader.py
```

The build produces `paper.pdf` and the MathML reader `index.html`. The reader uses the collection’s relative links. The finite check verifies the grid and anchor data, not the analytic proof. See [verification instructions](VERIFICATION-README.md) for the expected output. Run `python3 -B build_verification.py` to recreate the standalone verification archive.

## Review

Independent AI reviews checked the argument, prior work and reproducibility materials. One initial review could not access the dissertation. A further independent review obtained the full 118-page ELTE PDF and checked the relevant chapter, the manuscript and the finite calculation. Two independent reviewers thus checked the problem statements against the original dissertation. No human verification or Lean formalization is claimed.
