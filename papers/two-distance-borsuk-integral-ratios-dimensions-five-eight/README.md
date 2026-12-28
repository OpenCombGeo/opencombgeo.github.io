# Borsuk's conjecture for two-distance sets: integral ratios and dimensions five through eight

## Public checkout and reproduction

- [Compiled PDF](../../preprints/two-distance-borsuk-integral-ratios-dimensions-five-eight.pdf) and [native MathML reader](../../reading/two-distance-borsuk-integral-ratios-dimensions-five-eight/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- [Verification archive](../../verification/two-distance-borsuk-integral-ratios-dimensions-five-eight.zip). Download and extract it into a clean directory, then follow its included README.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For a Euclidean two-distance set of affine dimension d, with distances a<b, a Borsuk counterexample requires an integral Larman–Rogers–Seidel parameter s=b²/(b²−a²) with s²<d+2, without a cardinality hypothesis. The classical compressed-spectral integrality method and the orthogonal short-component geometry are old; the new critical chromatic transfer uses Gallai decomposition, shifted inertia and the simple Perron eigenvalue. An existing relative cardinality bound excludes s=3 at affine rank eight. The exact integer verification at squared distances 1,2 establishes b₂(d)=d+1 for d=5,6,7,8. The lower affine rank case is handled only by the prior b(4)≤6 upper bound; there is no new dimension-four computation. This does not resolve the unrestricted Borsuk conjecture or the two-distance problem in all higher dimensions. No claim is made to a new generic graph enumeration, cardinality classification, DSATUR or Bron–Kerbosch algorithm.

## Exact scientific verification annex

The file `two-distance-verifier-2026-12-28.zip` is the exact independently replayed archive. Its SHA-256 is `7893f4d683e9a210bec8c77e752f24441efae90152f80c6531d9114bce8a0578` (726324 bytes). The two independent proof reviews each performed a full fresh replay. Both exact transcripts matched the supplied deterministic expected transcript, whose SHA-256 is `23c075d53a63219672c2a9bffb643ba56a951939b10f64981475673a9fd78951` (the complete replay log SHA-256 is `5dd65f00a1c1f871f03dca10bfff7880a31aed725a583f04497954617d922e2e`). The annex contains the C++17 source, the public graph6 data, data provenance/license, SHA256SUMS, instructions, replay.sh, expected-summary.txt, and replay.log.

From an extracted manuscript directory, the mathematical replay is independent of the LaTeX environment:

    mkdir verification-replay
    unzip two-distance-verifier-2026-12-28.zip -d verification-replay
    cd verification-replay
    bash replay.sh

The verifier requires a GCC-compatible C++17 compiler with signed 128-bit integer support (tested GCC 14.2), the standard C++ library, Bash, sha256sum, sed, grep, diff and mktemp. It needs no network, solver or Python packages, and no search code or random seed. Assertions must remain enabled. The script checks every input/source hash, compiles into its own temporary directory, verifies every graph6 list by independent canonical nonisomorphism and Burnside count, then performs exact compatible-extension coloring at full affine ranks 5–8. Exact success is `FULL EXACT REPLAY PASS (all 4 ranks)`, after the deterministic result comparison. Expected anchor counts: 156,1044,12346,274668; PD counts: 94,366,1566,6140. Original calibrated run took about three minutes. The exact numerical output is in the annex. Graph6 source data are credited to B. D. McKay, https://users.cecs.anu.edu.au/~bdm/data/graphs.html, under the stated CC BY 4.0 data license.

## Manuscript reproduction and local integration

The outer archive contains the manuscript, style file, source and rendered figures, catalogue card, standalone citation, native-MathML reader, source-exact integration sidecars, and the unchanged scientific verifier annex. The figure is a schematic of the arithmetic sieve, not a certificate. In an extracted directory, independently of the scientific replay, use Python 3, Matplotlib, a LaTeX installation, Pandoc, and lxml:

    python3 make_figure.py
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The reader uses `paper.aux` from the second LaTeX run for equation and statement labels. The integration step invokes the current public renderer locally to generate source-exact sidecars, without publication or deployment. At public integration, the exact verifier annex is the card's `archive` artifact, placed at `verification/two-distance-borsuk-integral-ratios-dimensions-five-eight.zip` (retain its bytes, do not repackage it). The ordinary PDF, manuscript source, native reader and figure go to the agreed card paths. SHA256SUMS.txt and release-manifest.json record the exact outer frozen files.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
