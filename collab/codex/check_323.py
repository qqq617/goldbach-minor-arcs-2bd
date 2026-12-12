"""Five primes in note 323. Run with --smt for the additional exact real check."""
from collections import Counter
from random import Random
from sys import argv

from check_296 import run_lean


def finite():
    a = 10**6
    k = Counter()
    rng = Random(323)
    for _ in range(80000):
        q = rng.choice((562500, rng.randint(544390, 562500)))
        v = rng.randint(277400, q+210-267200)
        x = rng.randint(133600, q+210-v-133600)
        p = rng.randint(133600, q+210-v-x)
        y = rng.randint(x, (a-x-p-v)//2)
        z = a-x-y-p-v
        assert x <= y <= z and 570890 <= p+y+z <= 589000
        if 96*(2*q+6*x-1999700)+7*a <= 0:
            k['short'] += 1
        elif y >= 205000:
            n = p+y+z
            f, h = n-q, n+q-a
            assert 218640 <= z <= 250400 and 2*f+h-z <= -5000
            assert 4*n+2*z+f-3*a <= -96000
            k['z'] += 1
        elif q+p+z <= a-1:
            k['aux1'] += 1
        elif y+p+v >= q+1:
            assert p+v+q <= 991610 and y+p+v <= 580611
            k['aux2'] += 1
        else:
            t, c = sorted((p, y))
            m = x+t
            assert q >= 551790 and max(x,t)+c+v <= q+1
            if v+1 > m:
                n = a-c-v
                assert m <= 281350 and 3*m <= 2*(c+v+1)
                assert 8500 <= n-q <= 34000 and n+q-a >= 133590
                k['paired'] += 1
            else:
                n = a-m-c
                assert 572300 <= n <= 599200
                assert 2*n+3*v-2*a <= -2 and 3*n-q-a-v <= -31500
                k['v'] += 1
    assert len(k) == 6
    return dict(k)


def real_checks():
    from z3 import And, Not, Or, Reals, SolverFor, unsat

    x, y, z, p, v, q, eps = Reals('x y z p v q eps')
    a = 10**6
    def high(n, s):
        return And(n >= q+eps, n <= 600100, s <= 205000, n-s+q <= a-eps)

    def prime(n, s):
        f, h = n-q, n+q-a
        return And(f >= 8000, f <= 48000, h >= 120000, h <= 162000,
                   s >= 218000, h*27 >= 10*s, n <= 600000, 2*f+h-s <= -4000,
                   2*n+3*s-2*a <= -2*eps, 4*n+2*s+f-3*a <= -4*eps,
                   64*(n+f-a)+32*(s+h)+7*a <= -64*eps)

    def pair(b, c):
        n = x+b+z
        f, h = n-q, n+q-a
        return And(x+b <= 281350, f >= 1000, f <= 36620, h >= 133300,
                   h <= 161800, h-f >= 100800, x+b-h <= x+200, x+b-h <= b+200,
                   n <= 599200, 3*(x+b) <= 2*(c+v+eps), z >= 267200)

    short = 96*(2*q+6*x-1999700)+7*a <= 0
    good = Or(short, prime(p+y+z, z), high(p+y+z, y), high(y+p+v, y),
              prime(z+v, v), pair(y, p), pair(p, y))
    s = SolverFor('QF_LRA')
    s.add(x >= 133600, x <= y, y <= z, p >= 133600, v >= 277400,
          x+y+z+p+v == a, q >= 529000, q <= 562500, x+p+v <= q+210,
          eps > 0, eps <= 1, Not(good))
    assert s.check() == unsat, s.model()
    print('Uncovered real scales (323): unsat', flush=True)


if __name__ == '__main__':
    print(finite(), flush=True)
    if '--smt' in argv:
        real_checks()
    run_lean(323, 'SplitPair')
