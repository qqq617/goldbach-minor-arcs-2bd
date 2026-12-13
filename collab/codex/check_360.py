"""Exact arithmetic on sample six-prime ranges and continuous Lean checks."""
from collections import Counter
from fractions import Fraction as Q
from random import Random

from check_296 import run_lean


def sample():
    ans = Counter()
    rng = Random(360)
    for _ in range(90000):
        x = rng.randrange(13938, 15001)
        y, z, t, u = sorted(rng.randrange(x, x+rng.choice((5, 150, 600)))
                            for _ in range(4))
        w = 100000-sum((x, y, z, t, u))
        p, e = rng.randrange(49000, 50001), rng.randrange(5870, 6251)
        r = rng.randrange(5626, e+1)
        q, n = p+e, x+y+w
        if q < 54950 or not 24950 <= w <= 27118 or t+u+w > q+21:
            continue
        if n < 52000 or 3*n < q+100790 or 13*w+10*p-5*e < 799650 and w < 26500:
            continue
        s, f = x+2*r, n-q+r
        if f < 3030:
            continue
        h = 2*q+f-100000
        E = Q(2*q+f+3*s-200000, 2)
        cost = E+max(0, Q(5*s-7*h, 14))
        assert cost == max(Q(q+n+3*x+7*r-200000, 2), Q(13*s, 7)-50000)
        assert -2*E == (100000-n-3*x)+(56250-q)+7*(6250-r)
        assert 13*s <= 200070+25*r <= 356320
        assert Q(31*s, 17)-50000 <= -17
        if s*10 <= 269228:
            assert cost <= -Q(1, 2)
            ans["covered"] += 1
            if cost+Q(f, 4) > -10:
                ans["additional"] += 1
        else:
            assert (r > 5997 and e-r < 253 and 144228 < 10*x < 149290
                    and w > 25356)
            ans["residual"] += 1
    return ans


if __name__ == "__main__":
    result = sample()
    print(dict(result), flush=True)
    assert min(result.values()) > 0
    run_lean(360, "TwoRight", "CommonDenominator", "SignedRight", "SingleLevelRange")
