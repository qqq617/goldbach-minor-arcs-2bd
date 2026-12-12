"""Discrete Fourier phases, repeated factors and sorted scales for note 318."""
from collections import Counter
from itertools import combinations_with_replacement, product
from math import gcd
from check_296 import run_lean
from check_317 import check_317


def check_318():
    counts = Counter()
    s_pairs = [(35, 77), (35, 143), (55, 55), (65, 77), (143, 221)]
    for a in (2, 3, 5, 7, 11, 13):
        for s, t in s_pairs:
            if gcd(s*t, a) != 1 or (s-t) % a:
                continue
            for g in range(1, 13):
                if gcd(g, a) != 1 or (s-t) % g:
                    continue
                assert (s-t) % (a*g) == 0
                for c in range(2, 50):
                    if gcd(c, a*s*t) != 1:
                        continue
                    s_inv = pow(s, -1, a)
                    for d in range(c*a):
                        if gcd(d, c) != 1 or (d*s-c) % a:
                            continue
                        y = pow(a, -1, c)*d % c
                        assert (d*t-c) % a == 0
                        assert (d-a*y-c*s_inv) % (a*c) == 0
                        for i, j in ((2, -3), (-5, 1), (0, 4), (3, 0)):
                            phase = a*(pow(d*s, -1, c)*i-pow(d*t, -1, c)*j)
                            merged = (i*t-j*s)*pow(y*s*t, -1, c)
                            assert (phase-merged) % c == 0
                            counts['completion phases'] += 1
                            if gcd(s, t) != 1 and s != t:
                                counts['shared prime phases'] += 1
                            if s == t:
                                counts['equal product phases'] += 1
    for s, t in s_pairs:
        for H in [2, 4, 8, 16, 32, 64, 100]:
            freq = Counter(h*t-k*s for h, k in product(range(-H, H+1), repeat=2) if h and k)
            assert freq[0] == 2*(H*gcd(s, t)//max(s, t))
            assert max(freq.values()) <= 1+2*H*gcd(s, t)//max(s, t)
            counts['frequency pairs'] += sum(freq.values())
    # Scale 10^5. Include equal scales and all ordered grid points in (2).
    for x, y, z, t, u in combinations_with_replacement(range(13360, 16201, 80), 5):
        if y+z+t+u > 56270:
            continue
        w = 100000-x-y-z-t-u
        q0 = max(55040, 99980-x-w, (96*(200000-30-6*x)-700000+191)//192)
        if q0 > 56250:
            continue
        for q in {q0, min(q0+1, 56250), (q0+56250)//2, 56250}:
            assert 96*(2*q+6*x)+700000 >= 96*199970
            sig, nu = x+y, w+x+y
            f, h = nu-q, nu+q-100000
            assert 26720 <= sig <= 28135 and nu <= 59920
            assert 840 <= f <= 3662 and 13340 <= h <= 16170
            assert h-f >= 10080 and sig-h <= x+20
            assert 2*nu+3*sig <= 200000
            assert 2*f+h-sig <= -3216
            assert 64*(f-sig)+32*h+700000 <= -4030*64
            counts['sorted scales'] += 1
            counts['balanced scales'] += 2*nu+3*sig == 200000
    assert min(counts.values()) > 0
    print(dict(counts), flush=True)


if __name__ == "__main__":
    check_317()
    check_318()
    run_lean(318, "SemiprimeSwitch", "ProgressionLevel", "PairedColumn", "UpperSix")
