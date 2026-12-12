"""Arithmetic checks for the level restriction in note 316."""
from collections import Counter
from fractions import Fraction
from math import gcd
from check_296 import run_lean
from check_315 import check_315, divisors


def check_classes():
    counts = Counter()
    for a in (3, 5, 7, 11, 13):
        for P in (2, 3, 5, 7, 10, 15, 2*a, 3*a, a*a, 2*a*a):
            for t in range(1, 27):
                c = P*t
                if P % a:
                    u = pow(a, -1, P)
                    v = (a*u-1)//P
                    residues = set()
                    for k in range(c):
                        d = a*k
                        if gcd(d, c) != 1:
                            continue
                        x = pow(d, -1, c)
                        y = (x*d-1)//c
                        aa, bb = a*x-P*y, u*y-v*x
                        cc, dd = P*(a*t-d), u*d-P*t*v
                        assert aa*dd-bb*cc == 1
                        assert cc % (a*P) == 0 and dd % a == t % a
                        assert a*u*aa+a*P*bb == a*x
                        assert v*aa+a*bb == y
                        assert a*u*cc+a*P*dd == a*c
                        assert v*cc+a*dd == d
                        residues.add(d % c)
                    expected = {d for d in range(c) if gcd(c, d) == 1} if t % a else set()
                    assert residues == expected
                    counts["Fricke lifts"] += len(residues)
                    counts["empty Fricke blocks"] += not residues
                else:
                    for d in range(c):
                        if gcd(c, d) != 1:
                            continue
                        x = pow(d, -1, c)
                        y = (x*d-1)//c
                        labels = [b for b in range(1, a) if (t-b*d) % a == 0]
                        assert len(labels) == int(t % a != 0)
                        for b in labels:
                            aa, cc = x-P*b*y, c-P*b*d
                            assert aa*d-y*cc == 1 and cc % (a*P) == 0
                            assert b*d % a == t % a
                            assert (P*b)**2 % (a*P) == 0 and (1+P*b) % a == 1
                        counts["lower triangular classes"] += len(labels)
                        counts["excluded units"] += not labels
    return counts


def check_factors():
    counts = Counter()
    for a in (3, 5, 7, 11):
        for L in range(1, 130):
            if L % a == 0:
                continue
            # Represent a character weight by its argument in the unit group.
            u = pow(a, -1, L)
            v = (a*u-1)//L
            for d in divisors(L):
                left = (-d*v, u, -a, L//d)
                assert left[0]*left[3]-left[1]*left[2] == 1
                assert left[3] % a == L*pow(d, -1, a) % a
                for j in range(1, 4):
                    vals = set()
                    for b in range(1, a):
                        m = (L//d)*b % a
                        vals.add(m)
                        assert (a**j*L*b-d*a**j*m) % (a**(j+1)*d) == 0
                        assert m*pow(L//d, -1, a) % a == b
                        counts["old scalings"] += 1
                    assert len(vals) == a-1
            for c in (0, 1, 2):
                for j in range(1, 7):
                    for e in range(j+2-c):
                        if c+e <= j:
                            assert a**(j-e) % a**c == 0
                        else:
                            assert e >= j-1 and c+e-(j-1) == 2
                        counts["bottom levels"] += 1
    for s in (6, 10, 35, 77):
        for B in range(1, 243):
            m0 = B//gcd(B, s)
            for l in range(1, 75):
                assert (s*l % B == 0) == (l % m0 == 0)
                counts["level divisibilities"] += 1
    for s, j in ((15, 1), (35, 2), (77, 3)):
        ds = divisors(2**j*s)
        for K in (1, 4, 17, 50):
            choices = {d*k for k in range(1, K+1) for d in ds}
            upper = sum(Fraction(1, k) for k in range(1, K+1))*len(ds)
            assert sum(Fraction(1, D) for D in choices) <= upper
            counts["harmonic weights"] += len(choices)
    return counts


if __name__ == "__main__":
    check_315()
    print(dict(check_classes()), flush=True)
    print(dict(check_factors()), flush=True)
    run_lean(316, "SemiprimeSwitch", "ProgressionLevel")
