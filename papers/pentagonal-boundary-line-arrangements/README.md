# Pentagonal boundary faces in line arrangements

Alexander Tolmachev, 31 December 2026.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

The article disproves Conjecture 3 of Alves Radtke, Keszegh and Lauff for every k ≥ 16, using rational straight lines. Exactly k−4 red lines cut a blue k-gon and every inside boundary face is pentagonal. This does not refute the global existence of a bichromatic triangle or quadrilateral, nor does it determine the first counterexample or optimal threshold.

## Checking the argument

- Section 2 gives the directional-gap criterion and the geometric placement of rational blue supporting lines.
- Section 3 supplies the twelve red line equations, a boundary chain table, and the complete integer verification algorithm.
- Section 4 describes and illustrates the local inductive operation preserving pentagonal boundary faces and adding one side and one red line.

The independent verification package is available at [verification/pentagonal-boundary-line-arrangements.zip](https://opencombgeo.github.io/verification/pentagonal-boundary-line-arrangements.zip). Its four members include the verifier, expected output, documentation and checksum manifest. It reproduces the finite starting certificate and can also check an explicit integer 16-gon, independent of the existence argument. The geometric proof and infinite extension are analytic; the integer checks do not formalize them in a theorem prover.

## Reproduction

From this article directory in a public checkout, extract the standalone [verification package](../../verification/pentagonal-boundary-line-arrangements.zip) to a temporary directory, then check its checksums and compare the replay with the supplied expected output:

    archive="$(pwd)/../../verification/pentagonal-boundary-line-arrangements.zip"
    tmp="$(mktemp -d)"
    (
        set -e
        unzip -q "$archive" -d "$tmp"
        cd "$tmp"
        sha256sum -c SHA256SUMS.txt
        python3 verify.py --polygon
        python3 verify.py --polygon > replay.txt
        cmp replay.txt verification-output.txt
    )

Alternatively download the linked ZIP and set archive to its absolute local path before executing the extraction and checks. The verifier uses only Python's standard library. See VERIFICATION-README.md inside the extracted ZIP for details and scope. The illustration is schematic, not a numerical certificate.

With Python, Matplotlib, and a populated Tectonic bundle and cache, regenerate the illustration and PDF:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Set TECTONIC_BUNDLE to an absolute path of a populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. Pandoc, Python and lxml generate the native MathML reader; retain paper.aux from compilation for the cross-references. Byte identity of the compiled PDF and illustrations depends on matching tools, fonts and cache.

## Online edition

[PDF](../../preprints/pentagonal-boundary-line-arrangements.pdf) · [HTML](../../reading/pentagonal-boundary-line-arrangements/index.html) · [Notes](../../notes/pentagonal-boundary-line-arrangements/index.html) · [Verification package](../../verification/pentagonal-boundary-line-arrangements.zip)
