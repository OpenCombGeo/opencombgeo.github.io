# Exact diameter partitions of series-parallel graphical zonotopes

This archive contains a single OpenCombGeo research note, native online reading page, publication card, reproducible figure and exact mathematical excerpt sidecars. In the own gauge of every positively weighted bipartite two-terminal series-parallel graphical zonotope, the largest diameter-two clique, strict ordinary Borsuk number and strict fractional Borsuk number coincide. The exact j-fold count is j times this common number. A rank-family recursion computes the common value: start with length 2 on an edge, take symmetric-chain lengths on products for series, and minimum lengths for parallel composition. The theorem also permits a final parallel composition of bipartite children with different terminal parities.

For bipartite networks the common count is the number of rooted integer height functions changing by one in absolute value on every edge. The new result is the exact diameter equality and constructive simultaneous coloring and clique, not the height-count interpretation, its elementary convolution/counting algorithm, Boolean-chain method or circuit cases. The scope is the individual zonotope in its own norm; there is no ambient-space Borsuk or general illumination formula and no equality claimed for unrestricted nonbipartite recursively series-parallel graphs.

## Build and verification

The proofs are analytic. The figure illustrates a nested graph and its height profile, and is not computational evidence. With Python 3 (NumPy and Matplotlib) and LaTeX, run:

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

The classical correspondence between acyclic orientations and graphical-zonotope vertices, balanced orientations and graph heights, symmetric edge polytope facets, cycle-signature or source-sink equivalence, fourientations and symmetric-chain decomposition are explicitly credited. The circuit values, including all positive weights, have prior illumination results by Boltyanski–Martini and Eriksson; earlier OpenCombGeo tropical variation norm work treated equal-weight circuits. Braun–Bruegge already counted the symmetric edge polytope facets for parallel paths of the same parity. The prior OpenCombGeo parallel-path Lipschitz norm has the same numerical parallel-path formula, but is a cube section in edge coordinates, rather than a graphical-zonotope image of a cube. The prior tropical and fractional-product papers already use the basic strict vertex-color transfer. These antecedents are not claimed as new.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
