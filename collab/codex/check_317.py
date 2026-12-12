"""Local integer tests for note 317."""
from collections import Counter
from itertools import product
from math import gcd
from check_296 import run_lean


def check_317():
    counts = Counter()
    for s, t in ((35, 143), (55, 91), (65, 77), (77, 221), (143, 221)):
        if gcd(s, t) != 1:
            continue
        for a0 in (1, 3):
            q = a0*s*t
            for v in (1, 2, 3, 5, 7, 17):
                if gcd(q, v) != 1:
                    continue
                seen = {}
                for h, k in product(range(-12, 13), repeat=2):
                    if not h or not k or (h*t-k*s) % v != 0:
                        continue
                    n = (h*t-k*s)//v
                    assert n not in seen
                    seen[n] = h, k
                    assert h % s == v*n*pow(t, -1, s) % s
                    counts['unique differences'] += 1
                for r in range(-s+1, s):
                    if not r:
                        continue
                    d = gcd(r, s)
                    s1 = s//d
                    x = (r//d)*v*pow(t, -1, s1) % s1
                    W = q//s1
                    assert gcd(s1, W) == 1
                    assert pow(x*W, -1, s1) == pow(a0*d*v*(r//d), -1, s1)
                    counts['reduced phases' if d > 1 else 'unit phases'] += 1
    # Each exponent is an integer number of millionths.
    for x in range(133600, 140676, 25):
        for y in range(x, 281351-x, 25):
            sig = x+y
            h = max(133300, y-200)
            assert 1000*x >= 470*sig
            assert 1000*(sig-161800) >= 360*sig
            assert 1000*(sig-h) <= 502*sig
            assert 64*(500000+18310-2*sig)+50*200+7*y <= -1320*64
            assert 7*sig-25*(sig-161800) <= -20000*32
            counts['endpoint exponents'] += 1
    for g, v, d in product(range(0, 37001, 1000), range(0, 161801, 2000),
                           range(0, 161801, 2000)):
        h = max(133300, g+100800, v+d)
        if h > 161800 or g > 36620:
            continue
        u = min(g, v)
        assert 7*d+32*(u-h) <= 25*(g-h)
        assert 7*d+13*(h-2*d-2*v)+19*(d+v-h+u) <= 12*g-6*h
        counts['interpolation blocks'] += 1
    print(dict(counts), flush=True)


if __name__ == "__main__":
    check_317()
    run_lean(317, "SemiprimeSwitch", "ProgressionLevel", "PairedColumn")
