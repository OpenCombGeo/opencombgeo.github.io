# Negative type of subdivided graph metrics: a sharp block characterization

Alexander Tolmachev · 2 January 2027 · v2 (first published [29 December 2026](../../preprints/negative-type-cactus-subdivisions.pdf))

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/negative-type-cactus-subdivisions-v2.pdf) · [Read online](../../reading/negative-type-cactus-subdivisions-v2/index.html) · [Overview and history](../../notes/negative-type-cactus-subdivisions/index.html) · [Verification package](../../verification/negative-type-cactus-subdivisions-v2.zip)

Replace each edge of a finite connected simple graph by a path of $L$ unit edges. For $L\geq3$, the vertex metric has negative type exactly when every block of the original graph is an edge or a cycle, with $K_4$ also allowed at $L=3$. The same criterion characterizes isometric embedding into $\ell_1$.

## What changed in v2

The first edition proved the cactus criterion for $L\geq4$. The new proof for $L=3$ uses changes of distance profiles along isometric cycles. It completes Tomar’s block conjecture and shows that two inserted vertices per edge suffice to destroy negative type when the original graph has a $K_{2,3}$ minor. The complete graph on five vertices shows that one inserted vertex need not suffice.

## Reproduction

Run in this edition’s source directory in a local checkout. Use Python 3.12 with lxml 6.1.1, Pandoc 3.1.11.1 and Tectonic 0.17.0. Export absolute paths for OCG_BUNDLE (local Tectonic journal bundle) and XDG_CACHE_HOME (writable cache). The supplied PNG suffices. To redraw it first run python3 -B make_figure.py with Matplotlib 3.10.8, NumPy 2.3.5 and DejaVu Serif.

    sh compile.sh
    python3 -B build_reader.py
    python3 -B build_verification.py
    cmp paper.pdf ../../preprints/negative-type-cactus-subdivisions-v2.pdf
    cmp index.html ../../reading/negative-type-cactus-subdivisions-v2/index.html
    cmp verification.zip ../../verification/negative-type-cactus-subdivisions-v2.zip

Start without a local verification.zip. The builder runs both integer checks and compares their output to verification.txt before creating the archive. See [the verification instructions](VERIFICATION-README.md) to run the programs separately. Exact comparisons require matching software, fonts and bundle. Use the linked reader above for the correct relative asset and navigation paths.
