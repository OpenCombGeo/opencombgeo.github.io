# Minimal diameter partitions and exponential illumination of symmetric cap bodies

This archive contains one OpenCombGeo research note, native online reading page, publication card, reproducible figure and exact mathematical excerpt sidecars. It proves that a finite symmetric cap body, whose closed spherical base cap union has no antipodally invariant connected component, has the minimal ordinary and strict fractional Borsuk numbers d+1 and 2, respectively, in its own gauge. It applies to disjoint closed caps and some tangent clusters. The paper constructs examples with these exact values and exponentially large illumination and fractional illumination in the near-Euclidean range 1 < D <= 2/sqrt(3), with a sharp fractional asymptotic in the open interval.

The own-gauge unit-ball scope is essential. There is no general normed-space Borsuk bound, complete classification of cap bodies, converse to the cluster condition, countably infinite tip claim or exact fractional prefactor at the endpoint. The old illumination lower exponent for cap bodies is not improved or claimed independently new.

## Build and verification

The proofs are analytic. The figure illustrates two pairs of tangent caps forming distinct antipodal components; it is not a computational certificate.

With Python 3 (NumPy and Matplotlib) and LaTeX, run:

```sh
python3 make_figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
```

Generate the native HTML reader with Pandoc, Python 3 and lxml; generate the literal card formula spans and exact reader-derived Notes excerpts with the current public renderer:

```sh
python3 build_reader.py
python3 build_integration.py /path/to/public/site/tools
```

The latter command requires the public OpenCombGeo math_markup.py and collect_note_public_excerpts.py. The integration JSON files are additive sidecars, not an update operation. Author QA used an isolated one-card fixture with the actual public renderer. See release-manifest.json for the scope, review status, measured checks and intended installation paths. SHA256SUMS.txt checks the exact supplied payload; fresh LaTeX output may depend on the compiler configuration.

## Prior results

The classical antipodal obstruction, planar Minkowski partition theorem, fractional Borsuk and fractional illumination definitions, spherical cap-body geometry and illumination characterization are explicitly credited. Naszódi's spiky ball construction and upper distortion rate, Arman--Bondarenko--Prymak--Radchenko's old illumination lower base, the preceding probabilistic alteration method of Arman--Bondarenko--Prymak, recent ordinary 3D cap-body illumination and Hadwiger covering theorems, and earlier public cap-body X-ray and maximum-norm fractional Borsuk results are cited. The new result is the exact finite cap-family criterion for both strict diameter invariants, the simultaneous exponential separation for the same unit ball and sharp interior fractional illumination asymptotics, not new illumination definitions or the old lower exponent.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
