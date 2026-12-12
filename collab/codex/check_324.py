"""Finite checks for note 324, including the simultaneous thin conditions."""
from collections import Counter
from random import Random
from sys import argv

from check_296 import run_lean


def check_scales():
    counts = Counter()
    rng = Random(324)
    a = 1000000
    for _ in range(95000):
        pts = sorted([0, 198400] + [rng.randint(0, 198400) for _ in range(5)])
        x, y, z, t, u, w = sorted(133600+b-c for c, b in zip(pts, pts[1:]))
        q = rng.choice((562500, rng.randint(529000, 562500)))
        if t+u+w < q+200:
            assert w < 277400
            continue
        if 96*(2*q+6*x-1999700)+7*a <= 0:
            counts['short'] += 1
        elif u+w+q <= 999800:
            assert t <= 200000 and t+u+w <= 599200
            counts['top three'] += 1
        elif u <= 205000:
            if x+w+q <= 999800:
                assert q+8400 <= x+u+w <= 599200
                counts['change one'] += 1
            else:
                n = x+y+w
                f, h = n-q, n+q-a
                assert q >= 550400 and w >= 296600 and x+y <= 281350
                assert 8400 <= f <= 36620 and 133400 <= h <= 161700
                assert 3*(x+y) <= 2*(a-n)
                counts['paired'] += 1
        else:
            n = z+t+w
            assert 500000 <= n <= 527800 and 218650 <= w <= 260600
            assert 3*n-q+3*62500-a-w <= -23900
            f, h = n-q+62500, n+q+62500-a
            assert f <= 61300 and h <= 152800
            if w <= 240000:
                assert 192*(n+62500-a+6500)+288*w+7*a+128*(250000-w) <= 0
                counts['plain'] += 1
            else:
                assert 4*(n+62500-a+14000)+6*w+max(0,a+f-4*w) <= 0
                counts['prime spectrum'] += 1
    assert len(counts) == 6, counts
    return dict(counts)


def thin():
    seen = 0
    for a in range(1, 21):
        for b in range(a, 21):
            for c in range(b, 21):
                for d in range(c, 21):
                    for u in range(d, 21):
                        for w in range(u, 21):
                            n = c*d*w
                            m = a*b*u
                            assert n >= m and d*m <= a*n and w*m <= u*n
                            seen += 1
    return seen


def real_checks():
    from z3 import And, Not, Or, Reals, SolverFor, unsat
    x,y,z,t,u,w,q = Reals('x y z t u w q')
    a = 10**6
    def high(n, s):
        return And(n >= q+200, n <= 600000, s <= 205000, n-s+q <= 999800)
    n = z+t+w
    n1 = x+y+w
    choices = Or(96*(2*q+6*x-1999700)+7*a <= 0,
                 high(t+u+w,t), high(x+u+w,u),
                 And(q >= 550400, n1 <= 599200, 3*(x+y) <= 2*(a-n1),
                     n1-q >= 8400, n1-q <= 36620, x+y <= 281350,
                     n1+q-a >= 133400, n1+q-a <= 161700, w+q+x >= 999800),
                 And(n >= 500000, n <= 527800, w >= 218650, w <= 260600,
                     3*n-q+187500-a-w <= -23900))
    s = SolverFor('QF_LRA')
    s.add(133600 <= x, x <= y, y <= z, z <= t, t <= u, u <= w, x+y+z+t+u+w == a,
          q >= 529000, q <= 562500, t+u+w >= q+200, Not(choices))
    assert s.check() == unsat, s.model()
    print('Uncovered real scales (324): unsat', flush=True)


if __name__ == '__main__':
    print(check_scales(), thin(), flush=True)
    if '--smt' in argv:
        real_checks()
    run_lean(324, 'SixUpperBand')
