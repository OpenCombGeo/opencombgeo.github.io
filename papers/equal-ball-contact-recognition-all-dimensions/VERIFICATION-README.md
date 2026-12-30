# Exact arithmetic checks for equal-ball contact-graph recognition

Run with Python 3, without external libraries:
```sh
python3 -B d9-independent-replay.py
python3 -B d10-independent-replay.py
python3 -B d11-independent-replay.py
```

- The dimension-nine script uses doubled integer coordinates to verify all required local contacts, the exact rational contradictions of the pair-rigidity computation, and a finite patch and comb for slot counts one and two. The finite construction is only an illustration of the general analytic proof.
- The dimension-ten script constructs the 22 labeled points, enumerates all 484 ordered differences, independently performs rational elimination and reduction modulo the quadratic unit-norm equation, verifies the full affine edge and the alternative reflection, and checks all signed small pair-lattice displacements.
- The dimensions eleven through thirteen script uses rational polynomial interval extrema on brackets for the unique quadratic roots, checks the active-edge and strip conditions, all ordered differences, and the coordinate-index choices needed for the reflection. It also verifies the base cases of the sign-column multiplicity formula for all larger dimensions.

All assertions use integer or rational arithmetic; floating-point decimal diagnostic output is not used as a certificate. See the paper for the general proofs, including all unbounded integer-multiple and dimension estimates.
