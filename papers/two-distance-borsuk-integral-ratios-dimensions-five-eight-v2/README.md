# Borsuk's conjecture for two-distance sets: the ratio 1:√2 and dimensions up to thirteen

Alexander Tolmachev · 2 January 2027 · v2 (first published 28 December 2026)

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/) · [Overview and history](../../notes/two-distance-borsuk-integral-ratios-dimensions-five-eight/) · [PDF](../../preprints/two-distance-borsuk-integral-ratios-dimensions-five-eight-v2.pdf) · [Read online](../../reading/two-distance-borsuk-integral-ratios-dimensions-five-eight-v2/) · [BibTeX](citation.bib)

The second edition proves the conjecture for the ratio of one to the square root of two in every dimension and extends the exact values for arbitrary two-distance sets through dimension thirteen. The verification now includes a separate spherical test.

## Verification

Extract the [verification archive](../../verification/two-distance-borsuk-integral-ratios-dimensions-five-eight-v2.zip) and run `sh verify.sh` inside the extracted directory. This uses Python 3, GNU C++17 with signed 128-bit integers, a POSIX shell and standard Unix utilities including sha256sum. The script checks the graph lists, runs the ordinary and spherical anchor searches in ranks one through eight and compares their output to the expected counts. The geometric arguments beyond these searches are in the paper.

## Sources

Compile paper.tex with the bundled journal style and figure-1.pdf. For a cached Tectonic bundle, set TECTONIC_BUNDLE and XDG_CACHE_HOME and run `sh compile.sh`. With paper.aux from the final run, use `python3 build_reader.py` with Pandoc and lxml to generate the HTML reader. The reader uses figure-1.png and the collection’s shared typography assets.

## Previous edition

[First edition, 28 December 2026](../../preprints/two-distance-borsuk-integral-ratios-dimensions-five-eight.pdf) · [Reader](../../reading/two-distance-borsuk-integral-ratios-dimensions-five-eight/) · [Verification](../../verification/two-distance-borsuk-integral-ratios-dimensions-five-eight.zip)
