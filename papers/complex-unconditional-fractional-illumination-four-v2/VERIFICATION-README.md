# Exact integer verification

Use Python 3.10 or later (standard library only). With verify.py and corners-six.json in the same folder, run:

    python3 -B verify.py

Expected output:

    PASS 32768 156 196 4

The four numbers count labeled graphs, representatives used for graph coverage, checked intervals of hereditary families, and exceptional matching cases. The program checks strict integer score inequalities in the 192 nonexceptional intervals and coverage of all families. The four matching cases are treated analytically. The analytical lemmas, including duality and equality rigidity, are proved in the paper, not checked by the script. Neither the old dimension-four verifier nor any solver or download is required.
