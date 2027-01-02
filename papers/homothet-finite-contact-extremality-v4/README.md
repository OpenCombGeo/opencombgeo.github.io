# Contact extremality in totally separable packings of strictly convex homothets

Alexander Tolmachev · 2 January 2027 · v4 (first published 30 December 2026)

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/homothet-finite-contact-extremality-v4.pdf) · [Read online](../../reading/homothet-finite-contact-extremality-v4/index.html) · [Overview and history](../../notes/homothet-finite-contact-extremality/index.html) · [Verification ZIP](../../verification/homothet-finite-contact-extremality-v4.zip)

How many contacts can unequal scales add to a totally separable packing of copies of a fixed strictly convex planar body? At most one. Exactly five patterns occur. The gain can occur at no size, only at seven copies, only at seven and ten, or only at seven, ten and thirteen. In the fifth pattern, which includes disks, the gain occurs for a set of sizes of natural density one.

## Edition history

- **v4, 2 January 2027.** Removes both smoothness and central symmetry from the all-size planar theorem. The revision classifies five contact profiles, gives the support criterion at thirteen members and realizes every profile with a smooth positively curved body without central symmetry. It adds geometry for clusters of quadrilaterals and exact integer checks for small deficits.
- [v3, 1 January 2027](../../preprints/homothet-finite-contact-extremality-v3.pdf). The third edition established the two exact profiles for smooth centrally symmetric strictly convex planar bodies.
- [v2, 31 December 2026](../../preprints/homothet-finite-contact-extremality-v2.pdf). The second edition established the square-root order of the planar contact deficit.
- [v1, 30 December 2026](../../preprints/homothet-finite-contact-extremality.pdf). The first edition proved rigidity in equality cases of the binary-digit bound and classified planar maxima through ten members.

## Finite checks

Run `python3 -B replay.py` from the extracted verification ZIP or the code directory with Python 3.10 or later and assertions enabled. The [verification instructions](VERIFICATION-README.md) explain the integer sieve, its 36 refined residual rows, the annulus check, the thirteen-member example and the inherited calculations for ten members and centrally symmetric bodies. The geometric exclusions of the surviving cases are in the paper, not in the software.

## Reproduction

Run in this edition’s source directory in a fresh local checkout. Use Python 3.12 with lxml 6.1.1, Matplotlib 3.10.8, NumPy 2.3.5 and DejaVu Sans, Pandoc 3.1.11.1 and Tectonic 0.17.0. Export absolute paths for TECTONIC_BUNDLE (local Tectonic bundle) and XDG_CACHE_HOME (populated writable cache). The supplied figures suffice; to redraw them, run `python3 -B make_figure.py` before compiling.

    set -eu
    sh compile.sh
    python3 -B build_reader.py
    python3 -B make_verification.py
    cmp paper.pdf ../../preprints/homothet-finite-contact-extremality-v4.pdf
    cmp index.html ../../reading/homothet-finite-contact-extremality-v4/index.html
    cmp verification.zip ../../verification/homothet-finite-contact-extremality-v4.zip

Keep paper.aux from compilation for the reader. The archive builder requires a fresh output path. Use the linked reader above for the correct relative asset and navigation paths. Exact comparisons require matching software, fonts and bundle.
