# Diameter graphs of phylogenetic trees and a matching Kneser retract

## Public checkout and reproduction

- [Compiled PDF](../../preprints/robinson-foulds-diameter-matching-retract.pdf) and [native MathML reader](../../reading/robinson-foulds-diameter-matching-retract/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For every integer n >= 10^25 the diameter graph of the Robinson–Foulds metric on labeled unrooted binary phylogenetic trees, and that of the caterpillar subspace, have induced retracts isomorphic to the matching Kneser graph of two-edge matchings of the complete graph K_n. Writing N = n(n-1)/2, the ordinary and fractional strict diameter counts and diameter clique number of each space are respectively N-n+1, N/2 and floor(N/2). The matching graph values and the classical two-tree maximum RF distance are old. The new structural assertion is the simultaneous induced retract obtained by conditioning small endpoint-prefix extensions on one global owner assignment and avoiding all larger split coincidences using the classical local lemma. No optimal cutoff, smaller n, another tree metric, or characterization of optimal colorings is asserted.

The proof is analytic and uses no computational search. The figure illustrates the two endpoint conditions and the unfixed middle permutation; it is not a computational certificate.

## Reproduction and integration

The archive contains the manuscript, style file, source and rendered figures, a catalogue card, standalone citation, native-MathML reader and source-exact integration sidecars. In an extracted folder, use Python 3, Matplotlib, a LaTeX installation, Pandoc and lxml:

    python3 make_figure.py
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The reader uses paper.aux from the second LaTeX run for equation and statement labels. The integration step invokes the current public renderer locally to generate source-exact sidecars, without publication or deployment. SHA256SUMS.txt and release-manifest.json record the exact frozen files.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
