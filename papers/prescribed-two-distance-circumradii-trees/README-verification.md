# Exact reproduction of the tree constructions

Requirements: Python 3.8 or later; standard library only. Run from this directory:

```sh
python3 verify_tree.py
python3 verify_tree.py 3/4 1 2 7/3
```

The first command expands the 49-vertex example from the paper. It independently checks all squared distances and certifies positive semidefiniteness and rank by rational Schur elimination, both for the spherical Gram matrix and for the Gram matrix of differences from one vertex. Their ranks are both 47. Thus the center belongs to the affine span, and the squared radius is exactly two. This check constructs the actual two-distance geometry, rather than evaluating a rounded eigenvalue.

With arguments, the second step runs the proof's prescription for each rational squared radius strictly larger than one half. Its output is a compact tree description: one hub, two critical stars with r² leaves attached through their centers, M ordinary leaves, and, for each printed pair (D, multiplicity), that many stars with r²−D leaves joined to the hub through one leaf. It checks all exact residues, nonnegative multiplicities and the final radius using Python integers and fractions. The graph itself can be enormous, so it is not expanded in this step. Different parameter choices can give much smaller examples; the program does not minimize the vertex count. The special 49-vertex example is not the output of the general parameter choice at q=2.

`exact-output.txt` is the output for arguments `3/4 1 2 7/3`, and `SHA256SUMS.txt` records the source, this readme, and those output bytes. To compare a local run:

```sh
python3 verify_tree.py 3/4 1 2 7/3 > reproduced.txt
cmp exact-output.txt reproduced.txt
sha256sum -c SHA256SUMS.txt
```

The proofs of the universal construction, the separate planar realization, and the degree bounds are analytic; none relies on testing finitely many inputs.

