# Reproduce the exact endpoint check

Run python3 -B verify_endpoint.py. Python 3 standard library only. Compare the output with verification.log. The script certifies the exact finite rational parameter restrictions, finite dual coefficients, infinite-degree tail estimates as reduced to finite inequalities in the manuscript, root bracket, linear optimization signs and strict final comparison. Its last line must be:

All exact rational endpoint checks PASS; bound sqrt(1.3386) < 1.156979

Use sha256sum -c SHA256SUMS.txt to check the archive files. The numerical certificate does not formally verify the full analytic proof; the manuscript provides the argument establishing why the finite inequalities suffice. The archive contains this README, verify_endpoint.py, verification.log and their manifest.
