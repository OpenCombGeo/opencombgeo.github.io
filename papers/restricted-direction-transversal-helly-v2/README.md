# A discrete Helly theorem for planar translates with restricted transversal directions

[PDF](../../preprints/restricted-direction-transversal-helly-v2.pdf) · [Read online](../../reading/restricted-direction-transversal-helly-v2/index.html) · [Overview and history](../../notes/restricted-direction-transversal-helly/index.html) · [Verification ZIP](../../verification/restricted-direction-transversal-helly-v2.zip) · [First edition](../../preprints/restricted-direction-transversal-helly.pdf)

What is the exact universal Helly number for line transversals to disjoint planar convex translates when the permissible directions form an arbitrary set?

Exactly seven. Every seven or fewer members admitting a common transversal of some permitted direction implies that the entire family admits one; seven is necessary already for disjoint closed squares. The first edition's analytic upper bound eight is retained. The final eight-member obstruction is excluded by an angular sweep, the monotonicity of the extreme projection indices, the structure of geometric permutations, and an exact finite enumeration. This settles Halman's 2008 conjecture.

## Reproduce the article

Run the following commands in this source directory, in a working copy. Use Tectonic with its TeX bundle in a writable `XDG_CACHE_HOME`, Python 3, Pandoc and lxml. The figure is supplied; to regenerate it, run `python3 -B make_figure.py` with Matplotlib and NumPy installed.

```sh
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
cp ../restricted-direction-transversal-helly/card.json ./card.json
sh compile.sh
python3 -B build_reader.py
```

The build produces `paper.pdf` and the MathML reader `index.html`. The reader uses the collection’s relative links.

## Verification

Run `unzip ../../verification/restricted-direction-transversal-helly-v2.zip -d verification` and follow the [verification instructions](VERIFICATION-README.md) from the extracted directory.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
