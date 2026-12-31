# Sharp generic max-filter separation in split orbit spaces

[PDF](../../preprints/max-filter-generic-split-orbit-spaces.pdf) · [Read online](../../reading/max-filter-generic-split-orbit-spaces/index.html) · [Overview and history](../../notes/max-filter-generic-split-orbit-spaces/index.html)

When are the general upper bounds for generic max-filter orbit separation and spherical quotient distance landmarks sharp?

For a compact semialgebraic orthogonal action with an invariant splitting satisfying the stated stabilizer and tangent-span conditions, the exact generic thresholds are 2c on the linear quotient and 2c−1 on the spherical quotient, where c is the ambient dimension minus group dimension. Every smaller number has a nonempty open set of failures. In particular, a round lens space of dimension 2n−1 with cyclic deck group of order greater than two and n≥2 has sharp generic landmark threshold 4n−1. The result also applies to the stated mixed-weight circle actions. No minimum-template or below-threshold generic-failure claim.

## Reproduce the article

Run the following commands in this source directory, in a working copy. Use Tectonic with its TeX bundle in a writable `XDG_CACHE_HOME`, Python 3, Pandoc and lxml. The figure is supplied; to regenerate it, run `python3 -B make_figure.py` with Matplotlib and NumPy installed.

```sh
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
sh compile.sh
python3 -B build_reader.py
```

The build produces `paper.pdf` and the MathML reader `index.html`. The reader uses the collection’s relative links.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
