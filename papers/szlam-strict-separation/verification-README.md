# Exact finite certificate for the Szlam-number separation

This archive contains the complete Python certificate of the finite cyclic graph on 18 residues used in the paper. It has no third-party dependencies, numerical arithmetic, solver, randomness, or stored external inputs.

## Reproduction
Use Python 3 (standard library only). In this directory run:

    python3 -B verify_szlam.py

Do not use the interpreter's -O option: it disables assertions, and the verifier explicitly rejects such invocation.

Expected output:
    independent triples: 36; independent four-sets: 0
    seven-translate covers tested (two representatives, zero shift): 24752; none
    six-triple partitions: 24; compatible ordered followers total: 48
    each follower is identical or shifted by -1; an eight-translate cover exists
    PASS

The checker enumerates all independent triples and four-sets. The 36 triples form two translation orbits, and translating a cover to contain shift zero gives 24,752 exact candidate translation sets of size seven to test. It enumerates partitions by the least uncovered residue and checks every compatible labeled follower, up to applying the same permutation to both partitions. There is no restriction on the real translating vectors in the analytic part of the proof; their reduction to the finite certificate is proved in the manuscript.

Verify the supplied SHA256SUMS.txt before execution. The code used here is identical to the separate source included with the paper.
