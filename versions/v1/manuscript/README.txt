Connected zero forcing on trees: Mukherjee and Ray's sharp threshold and an extension of Wang's bound
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Compile note.tex with Tectonic 0.17.0 using
    tectonic note.tex
or run pdflatex note.tex twice. The bibliography is inline.

Run python3 check.py with Python 3.10 or newer and assertions enabled.
Section 4 uses exact integer comparisons for 130 reduced products.
The script also checks the local replacements up to m = 6 and compares
2,700 uniform constructions on path stems, with at least two legs at
each stem vertex, for 6 <= p <= 12 and 1 <= n-p <= p.
The general reduction and the obstruction above the cutoff are written
proofs. The linked Lean theorem covers n >= p binom(p,2)+1 for p >= 5.

Section 5 is a counting proof. As an additional example, run
    python3 growth.py
For 5 <= p <= 12, each row lists p, K and the numbers of maximal
polynomials among uniform trees with a leg at every stem vertex,
in order from n = 2p-1 through 3p+K-1. Each stem with at least two
vertices needs at least two vertices bearing two or more legs.
Such data are realized by a path with those vertices at its ends.
The script checks that each j from 1 through K occurs among the
maximal polynomials with the largest size-p coefficient for that j.
