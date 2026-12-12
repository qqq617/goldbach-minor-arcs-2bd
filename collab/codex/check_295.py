"""Note 295. Exact checks in cyclotomic rings and a Lean replay of the scale bounds."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import gcd
from pathlib import Path

from major_bridge import verify


@lru_cache(None)
def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


@lru_cache(None)
def mu(n):
    return 1 if n == 1 else -sum(mu(d) for d in divisors(n) if d < n)


def divide(p, f):
    """Monic long division in ascending powers over Z."""
    assert f[-1] == 1
    p = list(p)
    q = [0] * max(0, len(p) - len(f) + 1)
    for i in reversed(range(len(q))):
        q[i] = p[i + len(f) - 1]
        for j, a in enumerate(f):
            p[i + j] -= q[i] * a
    return tuple(q), tuple(p[:len(f)-1])


@lru_cache(None)
def cyclotomic(n):
    p = (-1,) + (0,) * (n - 1) + (1,)
    for d in divisors(n):
        if d == n:
            continue
        p, rem = divide(p, cyclotomic(d))
        assert not any(rem)
    return p


@lru_cache(None)
def phases(c, x, y):
    return tuple((x * a + y * pow(a, -1, c)) % c for a in range(c) if gcd(a, c) == 1)


def exact_reduction():
    counts = [0] * 5
    for C, r, a in product(range(1, 39), (1, 2, 3, 4, 5, 7), range(1, 11)):
        if gcd(C, r) > 1 or gcd(a, r) > 1:
            continue
        for n, m, sign in product(range(1, 6), range(1, 8), (1, -1)):
            # Polynomial at a primitive C-th root. The denominator C sqrt(r)
            # has been multiplied through on both sides.
            p = [0] * C
            ar = a * pow(r, -1, C) % C
            for j in phases(C, ar*n % C, sign*m % C):
                p[j] += 1
            for d in divisors(gcd(gcd(m, a*n), C)):
                da = gcd(d, a)
                d0 = d // da
                assert n % d0 == 0
                k = (m // d) * (n // d0)
                for v in divisors(gcd(gcd(a // da, k), C // d)):
                    cv = C // (d*v)
                    b, j = a // (da*v), k // v
                    assert a*n*m == (d*v)**2 * b*j
                    assert gcd(cv, r) == 1
                    for s in divisors(C):
                        if gcd(s, a) != 1:
                            continue
                        kap = gcd(s, d0)
                        assert gcd(s, d*v) == kap and cv % (s // kap) == 0
                        counts[1] += kap > 1
                        counts[2] += v > 1
                        counts[3] += da > 1
                        counts[4] += r > 1 and s > 1 and kap > 1 and v > 1
                    for i in phases(cv, b * pow(r, -1, cv) % cv, sign*j % cv):
                        p[i*d*v] -= mu(v)*v*d
            assert not any(divide(p, cyclotomic(C))[1]), (C, r, a, n, m, sign)
            counts[0] += 1
    assert min(counts) > 0
    print("Exact Kloosterman reductions, kappa, v, da, joint cases:", counts)


def coordinates():
    def outer(a, b, e, t):
        return -1+3*a+e+t+max(0,Q(1,2)-2*a)+max(0,a+2*(b-t)-1)

    def inner(a, b, e, t):
        return -1+3*a+4*e+t+max(0,Q(1,2)-2*(a+e))+max(0,a+e+2*(b-t)-1)

    vertices = [[Q(z, 1000) for z in row] for row in
                ((199,201), (479,481), (59,61))]
    for f, T, result in [(outer,(0,120),-75), (inner,(120,149),-4)]:
        values = [f(a,b,e,Q(t,1000)) for a,b,e,t in product(*vertices,T)]
        assert max(values) == Q(result,1000)
        print(f.__name__, "maximal squared exponent:", max(values))
    a,x,y,z,b,e = [Q(v,10000) for v in (1990,1408,3220,3382,4810,610)]
    assert a+x+y+z == 1 and Q(".647") <= y+z <= Q(".667")
    assert a+2*x < b and 6*x+2*(b+e) > 2-Q(7,96)
    print("292 test, slack at the new divisor endpoint:", a+x+Q(".149")-b)


def check_lean():
    names = ("CenteredWindows", "InnerDivisor", "TwoCuspProduct")
    src = {name: Path(__file__).with_name(name + ".lean").read_text(encoding="utf-8")
           for name in names}
    members = verify.ordered(src, [names[-1]])
    verify.BUILD.mkdir(parents=True, exist_ok=True)
    cmd, env = verify.environment()
    checked = verify.compile_module("Window295", verify.bundle(src, members), members, src, cmd, env)
    for thm in verify.DECL.findall(src[names[-1]]):
        print(thm, checked[verify.LOCAL + thm])


if __name__ == "__main__":
    exact_reduction()
    coordinates()
    check_lean()
