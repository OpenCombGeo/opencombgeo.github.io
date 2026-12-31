# Contact extremality in totally separable packings of strictly convex homothets

[PDF](../../preprints/homothet-finite-contact-extremality-v2.pdf) · [Read online](../../reading/homothet-finite-contact-extremality-v2/index.html) · [Overview and history](../../notes/homothet-finite-contact-extremality/index.html) · [Verification ZIP](../../verification/homothet-finite-contact-extremality.zip) · [First edition](../../preprints/homothet-finite-contact-extremality.pdf)

When can totally separable positive homothets attain the classical binary-digit contact bound, and what are the exact fixed-body planar contact numbers through ten members? What is the contact deficit for arbitrary planar cardinalities?

Equality at powers of two forces the full sign cube; for powers 2^k with k≥3 and the dense sizes in the theorem, equality forces equal scales and conjugate affine cube positions. Translates attain F(n) exactly for n≤3·2^(d−1), with an unequal-homothet forbidden interval above this threshold through 2^(d+1). For unequal planar homothets equality is impossible for n≥8. The maxima at seven and ten are 8 or 9 and 13 or 14, respectively, characterized exactly for each fixed body by six and eight prescribed support points. At eight and nine the maxima are universally 10 and 12. For arbitrary planar packings, writing D=2n−2−e, we prove n−1≤(9/2)D²+3D. For smooth bodies n−1≤D(D+1)/2, and for one smooth centrally symmetric prototype n−1≤(9/26)D²+2D. Thus the maximum is 2n−Θ(√n); the sharp leading coefficient remains open.

## Reproduce the article

Run the following commands in this source directory, in a working copy. Use Tectonic with its TeX bundle in a writable `XDG_CACHE_HOME`, Python 3, Pandoc and lxml. The figure is supplied; to regenerate it, run `python3 -B make_figure.py` with Matplotlib and NumPy installed.

```sh
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
cp ../homothet-finite-contact-extremality/card.json ./card.json
sh compile.sh
python3 -B build_reader.py
```

The build produces `paper.pdf` and the MathML reader `index.html`. The reader uses the collection’s relative links.

## Verification

Run `unzip ../../verification/homothet-finite-contact-extremality.zip -d verification` and follow the [verification instructions](VERIFICATION-README.md) from the extracted directory.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
