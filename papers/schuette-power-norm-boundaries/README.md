# Sharp Schütte asymptotics in power norms and stability near the fourth exponent

This archive contains one OpenCombGeo research note, its LaTeX source and PDF, native MathML reader, publication card, figure source, and reader-derived site integration sidecars.

The note concerns the minimum largest-to-smallest distance ratio on exactly two more points than the dimension. It establishes the sharp leading coefficient uniformly for the power exponents from two through four, and attains the classical lower bound exactly in dimensions obtained by deleting two columns from a Hadamard matrix. The converse concerns only even-dimensional configurations with at most two values in each coordinate. A separate positive-inertia stability estimate, applied near the fourth exponent, gives the sharp order of the least dimension supporting a fixed excess over a simplex, using the existing Chalmers–Ziegler construction for the matching upper order. The exact coefficient of the dimension cost is not determined.

No new Euclidean Schütte theorem, result for exponents below two, arbitrary all-dimensional exact distance ratio, unrestricted equality characterization, or large-exponent dimension-cost result is claimed. The proof credits the classical affine-dependence method, Swanepoel's quartic bound and even-power inertia count, the corrected cosine sign inequality used by Ge, Xu and Zhou, and the classical Hadamard constructions. The multiplicative density and padding of Hadamard orders already appear in Eriksson's work for the separate range below two. The upper dimension-cost order near four follows from the existing construction of Chalmers and Ziegler and its simple zero.

## Build and verification

The proofs are analytic. The figure illustrates the two-column deletion from the Sylvester Hadamard matrix of order eight, not a computational certificate. To regenerate it and the manuscript, use Python 3 (NumPy and Matplotlib) and LaTeX:

```sh
python3 code/make_figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
```

The included journal style and figure PDF are sufficient to compile the supplied manuscript directly. To regenerate the native MathML reader, citation and reader-derived site integration sidecars, use Pandoc, Python 3 and lxml after the LaTeX build:

```sh
python3 build_reader.py
python3 build_integration.py /path/to/public/site/tools
```

The latter requires the existing public OpenCombGeo tools directory, including math_markup.py and collect_note_public_excerpts.py. The integration JSON files contain the literal card math spans and exact reader-derived Notes excerpts. They can be additively merged into the corresponding site registries; they do not themselves perform a site update. Author QA used an isolated one-card fixture with the actual public renderer. See release-manifest.json for the scope, review status, measured checks and installation locations. The SHA256SUMS.txt checks the exact supplied payload; fresh LaTeX PDF bytes may depend on the compiler configuration.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
