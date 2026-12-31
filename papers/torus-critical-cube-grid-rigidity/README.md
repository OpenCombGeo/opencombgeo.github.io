# Critical grid rigidity for cube coverings of tori

[PDF](../../preprints/torus-critical-cube-grid-rigidity.pdf) · [Read online](../../reading/torus-critical-cube-grid-rigidity/index.html) · [Overview and history](../../notes/torus-critical-cube-grid-rigidity/index.html)

At the critical side length just below a reciprocal integer, must every optimal axis-parallel cube covering of a torus use equally spaced coordinate grids?

Yes. For n≥1, m≥2, Q=1+m+⋯+m^n and S=1+m+⋯+m^(n−1), every covering by Q closed or half-open cubes of side S/Q uses a full Q-grid once in each coordinate, up to translation. Direct quantization retains the published cyclic construction. The optimal number and endpoint were already implicit in two earlier theorems; the new scope is all-optimal continuous rigidity in all dimensions.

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
