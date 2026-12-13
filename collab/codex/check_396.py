"""Recheck the four allocations and the five-prime selection in 395–396."""
from fractions import Fraction as F
from random import Random

from check_296 import run_lean

ONE = 10**6


def right(b, c, p, e, seen, rng):
    q = p+e
    assert b <= 354600 and c >= 374600 and 2*c-b+q <= 999500
    f0 = p-c+250
    assert 54200 <= f0 <= 125650 and 3*f0 < p
    assert p-c+300+200 <= 139380
    lo = p-c+200
    hi = p//2
    # Include the exact tie, either neighbour and both possible decisions.
    ds = {lo, hi, rng.randint(lo, hi)}
    for cut in (q+150-c, q+150-b, p+150-b):
        ds.update([cut-1, cut, cut+1])
    for d in ds:
        if not lo <= d <= hi:
            continue
        for inner in (0, 1):
            if (inner and c+d > q+150) or (not inner and c+d < q+150):
                continue
            s = d+inner*e
            assert s <= 250550 and c+s >= q+150
            for z, B in enumerate((b, c)):
                if (z and b+s > q+150) or (not z and b+s < q+150):
                    continue
                assert B+q <= 975050 and B+s >= q+150
                assert 2*B+s <= 999650 and 2*B+q+2*s <= 1812700
                raw = B+q+4*s
                old = raw+F(7*ONE, 96)+F(4, 3)*max(0, 250000-s)
                seen[inner*2+z] += 1
                if old > 1999800:
                    seen[-1] += 1
                    h = B+s+q-ONE
                    assert z and s > 230000 and 3*(B+s-q) <= s <= 2*h
                    assert raw+2*max(0, 250000-s)+max(0, F(11*s, 17)-h) <= 1999900


def check_all():
    rng = Random(395396)
    seen = [0]*5
    branch = [0]*5
    improved = 0
    right(340000, 385000, 500000, 62500, seen, rng)
    right(312500, 374700, 500000, 62500, seen, rng)
    for _ in range(2500):
        b0 = rng.randint(349000, 354600)
        c0 = rng.randint(374600, 378000)
        right(b0, c0, 500000, 62500, seen, rng)
    for i in range(52000):
        k = [265000, 274750, rng.randint(265000, 274750)][i % 3]
        q = [529000, 562500, rng.randint(529000, 562500)][(i//3) % 3]
        p = rng.randint(q-62500, 500000)
        excess = ONE-k-4*139380
        end = sorted([0, excess]+[rng.randint(0, excess) for _ in range(3)])
        x = sorted(139380+y-z for z, y in zip(end, end[1:]))
        if x[-1] > k:
            continue
        a, b, c, d = x
        B, C = a+c, b+d
        assert 2*B <= ONE-k <= 2*C
        if B >= 354600:
            assert B <= 374600
            branch[0] += 1
        elif C <= 374600:
            assert C >= 354600
            branch[1] += 1
        elif 2*C-B+q <= 999500:
            right(B, C, p, q-p, seen, rng)
            branch[2] += 1
        else:
            v = B+k
            f, h = v-q, v+q-ONE
            assert 569690 <= v and 3*v <= ONE+q+k+500
            if 2*h <= k+400:
                branch[3] += 1
                assert q+500 <= v <= 604000 and 150000 <= c <= 231000
                assert 1078000 <= v+q <= 990000+c and v-c >= 345000
                assert v+q+2*c <= 1639800 and 32*(5*v-q)+103*c <= 32*3279500
            else:
                branch[4] += 1
                assert 2*v <= ONE+k and 7*(k-h) > k
                for t in (0, 100, rng.randint(0, 100)):
                    r = k+t
                    J = max(0, 3*(f+t)-F(25*k, 32))/4
                    cost = F(v+q+3*r, 2)-ONE+J
                    assert r < 2*h
                    improved += cost+max(0, F(11*r, 17)-h)/2 >= 0
                    assert cost+max(0, F(5*r, 8)-h)/2 < -100
    assert min(seen) and min(branch) and improved, (seen, branch, improved)
    print("D and De, each with B and C, last count uses 389", seen)
    print("Five cases and previously nonnegative spectral bounds", branch, improved)


if __name__ == "__main__":
    check_all()
    run_lean(396, "QuotientTransfer", "RightProduct", "TwoProducts",
             "FiveMiddle", "WideFive")
