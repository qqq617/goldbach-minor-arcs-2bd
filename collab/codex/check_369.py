"""Rational checks of the remaining six-prime region, including its zero set."""
from collections import Counter
from fractions import Fraction as F
from random import Random
from check_296 import run_lean


def samples():
    ans = Counter()
    rng = Random(369)
    unit = 10**8
    for i in range(25000):
        delta = (0, 1, 170, 500, 5000, 25000)[i % 6]
        x = rng.randrange(14550000, 14920000)
        y, z, t, u = sorted(x+rng.randint(0, delta) for _ in range(4))
        p = unit//2-rng.randint(0, delta)
        e = unit//16-rng.randint(0, delta)
        j = rng.randint(0, delta)
        w, r, q = unit-(x+y+z+t+u), e-j, p+e
        if w > 27118000 or w < 24950000 or t+u+w > q+21000:
            continue
        if w < 26500000 and 13*w+10*p-5*e < 799650000:
            continue
        s, n = x+2*r, x+y+w
        if q < 54950000 or n < 52000000 or 3*n < q+100790000 or s <= 26922800:
            continue
        f = n-q+r
        h = 2*q+f-unit
        E = F(2*q+f+3*s-2*unit, 2)
        loss = E+max(0, F(11*s-17*h, 34))
        defect = z+t+u-3*x+unit//2-p+8*(unit//16-e)+7*j
        assert -2*E == defect >= 0
        assert loss == max(E, F(31*s, 17)-unit//2)
        assert F(31*s, 17)-unit//2 <= -17000
        if defect >= 2000:
            assert loss <= -1000
            ans["outside"] += 1
        else:
            assert (u-x < 2000 and p > 49998000 and e > 6249750 and 7*j < 2000
                    and r > 6249714 and 14575800 < x < 14909300 and w > 25453700)
            assert F(2*s, 7) < s-h < F(6*s, 17)
            ans["thin"] += 1
        if defect == 0:
            assert x == y == z == t == u and j == 0 and q == 56250000
            ans["zero"] += 1
        if loss < 0 and E+max(0, F(5*s-7*h, 14)) >= 0:
            ans["crossing"] += 1
    return ans


if __name__ == "__main__":
    result = samples()
    print(dict(result), flush=True)
    assert min(result.values()) > 0
    run_lean(369, "TwoRight", "CommonDenominator", "SignedRight",
             "SingleLevelRange", "ThinSix")
