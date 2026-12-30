# Exact finite arithmetic checks

Run with ordinary Python 3 (do not use -O, which suppresses assertions):

    python3 -B verify_prime_chromatic.py
    python3 -B independent_checks.py

No external dependency. The ordinary three-color exclusion is justified by the geometric translated-triangle lemma in the paper. The character normalization uses affine relabeling and sign complementation, not an assumption of additive ordinary colorings. Expected counts: 166 normalized sign masks for p=13 and 13057 for p=19, every mask giving at least one zero in its Legendre transform. Exact explicit F4 witnesses then give proper four-colorings of the entire localization; the cubic Gauss sum reduction has cube a nonzero scalar. The independent checker exhausts the entire smaller-half sets without affine normalization: 1365 at p=13 and 87381 at p=19, with no passing set. It also checks the analytic family construction at the 23 eligible primes below 1500 as a sanity test, not a proof of the general family. The three F3 witnesses at primes 31, 37, 43 pass the exact Legendre criterion. The all-prime threshold and infinite family are analytic proofs; they do not depend on enumerating primes. SHA256SUMS.txt binds the script and this README.
