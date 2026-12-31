# Helly numbers for planar homothets: a characterization of polygons and the effect of scale disparity

[PDF](../../preprints/helly-line-transversals-homothets-scale-disparity.pdf) · [Read online](../../reading/helly-line-transversals-homothets-scale-disparity/index.html) · [Overview and history](../../notes/helly-line-transversals-homothets-scale-disparity/index.html)

Which fixed planar convex bodies admit a finite Helly number for line transversals of disjoint positive homothets with unrestricted scales, and how does the number depend on scale disparity?

The all-scale Helly number is finite if and only if the fixed body is a polygon, answering Grünbaum’s 1964 question without central symmetry even for pairwise disjoint homothets. For a polygon with m distinct unoriented edge normals, 2m+1≤H(K)≤3m, with classical upper bound. With scale ratio at most Γ, the upper bound is 416Γ in general and 280√Γ for disks; the growth order is √Γ for each fixed body with C³ support and positive curvature radius. The upper bounds extend to arbitrary allowed direction sets.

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
