# An effective polylogarithmic diameter bound for abelian Cayley graphs with short relations

[PDF](../../preprints/petrunin-abelian-polylog-diameter.pdf) · [Read online](../../reading/petrunin-abelian-polylog-diameter/index.html) · [Overview and history](../../notes/petrunin-abelian-polylog-diameter/index.html)

Does Petrunin's polylogarithmic diameter conjecture hold for finite abelian groups with short relations, independently of the number of generators?

If filling the loops of length at most k kills first real homology, the Cayley diameter of a finite abelian group of order N is at most (k/2) floor(log₂ N)^(3/2), independently of the generator count. The same bound in terms of abelianization order controls the image Cayley graph of any finite group satisfying this hypothesis. For compact geodesic spaces with vanishing first real homology, finite abelian isometry groups give a quotient diameter ratio at most 2+3 floor(log₂ N)^(3/2), without curvature assumptions. The result also yields a polylogarithmic bound for fixed-class nilpotent groups. The conjectured logarithmic exponent and unrestricted nonabelian conjecture remain open.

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
