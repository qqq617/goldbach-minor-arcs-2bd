"""Free quotient and three-group selection. Scales represented in units of 1/10000."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random
from check_296 import run_lean


def group(sizes):
    a = sorted(sizes)
    p = sum(a)
    assert 4786 <= p <= 5000 and p-max(a) >= 1740 and min(a) > 0
    for s in a:
        if 2460 <= s <= 2540:
            return 3, s, 0
    for s in a:
        if s > 2540:
            assert 1740 <= p-s < 2460
            return (1 if p-s < 2000 else 2), p-s, 0
        if 1735 <= s <= 2460:
            return (1 if s < 2000 else 2), s, 0
    assert max(a) < 1735 and len(a) >= 3
    while len(a) > 3:
        s = a[0] + a[1]
        if s > 2460:
            assert len(a) == 4 and 1190 < a[0] <= 1250
            return 4, a[0], 0
        if s >= 1735:
            return (1 if s < 2000 else 2), s, 0
        a = sorted(a[2:]+[s])
    assert len(a) == 3 and 1316 <= a[0] <= a[1] <= a[2] < 1735
    return 5, a[2], a[0]


def check(row, s, r, p, e, w, x, y):
    q = p+e
    assert 5411 <= q <= 5625
    n = {1:x, 2:y, 3:y, 4:x, 5:w}[row]
    b = n + (e if row in (2,3) else r)
    if row == 4:
        s += e
    f, h = b+s-q, b+s+q-10000
    assert f >= 5 and f+h <= s-10 and 2*b+s <= 9990
    assert n+q <= 9619 and 3416 <= b <= 4160 and 1590 <= s <= 2540
    assert 7*(2*b+3*s-10000) <= 32*(h-60)
    assert 2*b+q+2*s <= 18200
    raw = -20000+b+q+4*s
    if row == 3:
        assert 5*f <= 2*s and 25*(h-f) >= 8*s
        assert 160*raw + 70000 + 256*max(0, 2500-s) <= -70*160
    elif row == 2:
        assert 96*raw + 70000 + 128*max(0, 2500-s) <= -40*96
    else:
        assert 64*raw + 70000 + 64*max(0, 2500-s) <= -700*64


def partitions(n, lower=1):
    if lower <= n:
        yield [n]
    for t in range(lower, n//2+1):
        for tail in partitions(n-t, t):
            yield [t, *tail]


def sweep():
    rng = Random(306)
    out = Counter()
    def test(a, label):
        p = sum(a)
        r = group(a)
        out[label] += 1
        out['row'+str(r[0])] += 1
        if r[0] == 3:
            assert r[1] in a
        check(*r, p, rng.choice([5411-p,625]), rng.choice([2370,2490]),
              rng.choice([3895,3994]), rng.choice([3005,3078]))
    for sample in ([1250]*4, [1220,1241,1242,1297], [1666,1667,1667],
                   [2470,2530], [2050,2950], [1740,3260]):
        test(sample, "boundary")
    for p0 in range(48, 51):
        for a in partitions(p0):
            if a[-1]+18 <= p0:
                test([100*t for t in a], "grid")
    for _ in range(40000):
        p = rng.randint(4786, 5000)
        cuts = sorted([0, p, *rng.sample(range(1,p), rng.randint(1,32))])
        a = [b-c for c,b in zip(cuts,cuts[1:])]
        if p-max(a) >= 1740:
            test(a, "random")
    for p, w, x, y in product([4786,5000], [2370,2490], [3895,3994], [3005,3078]):
        for e in [5411-p,625]:
            for row, s in [(1,1735), (1,2000), (2,2000), (2,2460),
                           (3,2460), (3,2540), (4,1190), (4,1250)]:
                check(row, s, 0, p, e, w, x, y)
                out["corners"] += 1
            for r,t,s in [(Q(p,3),)*3, (p-3470,1735,1735),
                          (Q(p-1735,2), Q(p-1735,2),1735)]:
                assert r+t+s == p
                check(5, s, r, p, e, w, x, y)
                out["corners"] += 1
    assert all(out['row'+str(i)] > 0 for i in range(1,6))
    return out


if __name__ == "__main__":
    print(sweep(), flush=True)
    run_lean(306, "FreeQuotient", "ThreeRightGroups")
