# Equality in the coincident-point bound for spherical designs

[PDF](../../preprints/spherical-design-coincident-point-radau.pdf) · [Read online](../../reading/spherical-design-coincident-point-radau/index.html) · [Overview and history](../../notes/spherical-design-coincident-point-radau/index.html)

When can a spherical design with several coincident points attain the repeated-point Fisher-type lower bound of Glazyrin and Nozaki?

For fixed even strength and ambient dimension at least three, equality at some positive multiplicity is possible exactly when the weights of the associated Gauss–Radau quadrature are rational. Every sufficiently large multiplicity satisfying an explicit divisibility condition then attains the bound. For strength four in ambient dimension at least three, this is possible exactly when the dimension plus three is a square, with an explicit eventual parity condition. For strength six, equality is impossible at every positive multiplicity in dimensions at least three. No classification of every small admissible multiplicity is claimed.

## Reproduce the article

Run the following commands in this source directory, in a working copy. Use Tectonic with its TeX bundle in a writable `XDG_CACHE_HOME`, Python 3, Pandoc and lxml. The figure is supplied; to regenerate it, run `python3 -B make_figure.py` with Matplotlib and NumPy installed.

```sh
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
sh compile.sh
python3 -B build_reader.py
```

The build produces `paper.pdf` and the MathML reader `index.html`. The reader uses the collection’s relative links.

Run `python3 -B check_arithmetic.py` with SymPy installed to verify the polynomial identities and resultant computations.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
