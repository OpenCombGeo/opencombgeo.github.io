# Exact verification

These are the fixed certificate and integer data for the nine-homothet theorem. Run with Python 3.10+ and assertions enabled, from this directory:

```sh
sha256sum -c SHA256SUMS
python3 -B certificate.py check
python3 -B verify.py
python3 -B verify-ten.py
```

All dependencies are Python standard library. The saved 682-node certificate covers 50 nine-vertex planar triangulations. An independent search explores 710 nodes and reports three positive controls. The exact integer disk checker confirms all 45 pairwise crossings, finds 20 maximal incidence masks, proves no three cover ten disks, and verifies that four suffice. The proof reduction from planar homothets to the finite lemma is given in the manuscript; the scripts verify the finite certificate, not the entire analytic reduction. No discovery search is necessary and the supplied data should not be overwritten.
