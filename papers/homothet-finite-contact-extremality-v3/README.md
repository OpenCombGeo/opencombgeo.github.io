# Contact extremality in totally separable packings of strictly convex homothets

Alexander Tolmachev · 1 January 2027 · v3 (first published 30 December 2026)

[PDF](../../preprints/homothet-finite-contact-extremality-v3.pdf) · [Read online](../../reading/homothet-finite-contact-extremality-v3/index.html) · [Overview and history](../../notes/homothet-finite-contact-extremality/index.html) · [Verification ZIP](../../verification/homothet-finite-contact-extremality.zip)

For a smooth centrally symmetric strictly convex planar body, seven copies suffice to distinguish two possible contact profiles. If seven positive homothets in a totally separable packing cannot make nine contacts, allowing different scales never improves on translates. Otherwise the gain is at most one contact and occurs for a set of packing sizes of natural density one. Disks belong to the second class.

## Editions

[First edition](../../preprints/homothet-finite-contact-extremality.pdf), 30 December 2026: geometric rigidity and finite planar classifications. [Second edition](../../preprints/homothet-finite-contact-extremality-v2.pdf), 31 December 2026: square-root order of the planar deficit. The third edition gives the exact maximum for every packing size under the smoothness and symmetry assumptions above.

## Reproduce the article

Use Python 3.12 with lxml, Pandoc 3.1.11.1 and Tectonic 0.17.0. Set `TECTONIC_BUNDLE` to the absolute path of the local TeX bundle and `XDG_CACHE_HOME` to a writable populated Tectonic cache root. The PDF and PNG of the figure are supplied. Optional regeneration with `python3 -B make_figure.py` requires NumPy and Matplotlib.

From this directory in a checkout of the collection, run the following in a POSIX shell. The commands work on a fresh copy. The reader uses the collection’s relative links and styling.

    set -eu
    work=$(mktemp -d)
    cp -R . "$work/source"
    cd "$work/source"
    sh compile.sh
    python3 -B build_reader.py
    python3 -B make_verification.py
    sha256sum paper.tex paper.pdf index.html verification.zip

## Verification

The exact all-size argument is analytic. The [finite certificate](../../verification/homothet-finite-contact-extremality.zip) for the separate ten-body classification is unchanged across all three editions. Its SHA-256 digest is `0939dcb9bb35fe96160a4fe6b74de3698402a321771caf286c2ba72d808225cd`. Run the checks in [the verification instructions](VERIFICATION-README.md) from `code/` or the extracted ZIP.
