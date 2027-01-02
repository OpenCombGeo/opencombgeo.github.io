# Exact integer checks for subdivided graph metrics

Alexander Tolmachev · 2 January 2027 · v2

From this directory, with Python 3 and assertions enabled:

    sha256sum -c SHA256SUMS.txt
    python3 -I -B subdivision-odd-length-exact-certificate.py > replay.txt
    python3 -I -B three-edge-checks.py >> replay.txt
    cmp replay.txt verification.txt

The first program reconstructs the mixed matrices for all 19 normalized endpoint patterns at each of lengths five and seven. It tests the witnesses from Section 4, with quadratic form equal to −2 in all 38 cases.

The second program checks the possible changes of the distance profile on a subdivided edge, the nine-cycle calculation in Section 5, the signed distance sum for the complete graph on five vertices and the cut representation for the complete graph on four vertices, both at length three (Sections 6 and 7).

No third-party packages are needed. The reference transcript verification.txt contains the consecutive standard outputs. These finite checks supplement the proof; they do not test arbitrary graphs.
