"""Note 286. Exact level switch and fixed-s principal Eisenstein bookkeeping."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd, prod

from check_254 import prime_factors, units
from check_256 import divisors
from check_285 import vp, power


def switch():
    # The phase histogram includes every term of each Kloosterman sum.
    terms = repeated = 0
    for s, m, n in product((2, 3, 5, 7), (3, 12), (5, 9)):
        old, new = Counter(), Counter()
        for t in range(2, 10):
            for c in range(s*t, 171, s*t):
                for a in units(c):
                    old[c, (m*a+n*pow(a, -1, c)) % c] += Q(t*t+1, c)
                    terms += 1
                    repeated += (c//(s*t)) % s == 0
        for l in range(1, 171//s+1):
            for c in range(s*l, 171, s*l):
                t = c//(s*l)
                if 2 <= t < 10:
                    for d in units(c):
                        new[c, (m*pow(d, -1, c)+n*d) % c] += Q(t*t+1, c)
        assert old == new
    assert repeated
    return terms, repeated


@cache
def local(p, a, u, v, z):
    # Factoring p^(i/2) out of the i-th vector makes all entries rational.
    def tau(d):
        return power(z, 1, d)

    def entry(i, j):
        if i == j:
            return Q(1, p**i)
        h = abs(i-j)
        return Q(p*tau(h)-tau(h-2), (p+1)*p**max(i, j))

    g = [[entry(i, j) for j in range(a+1)]+[Q(tau(v-i))] for i in range(a+1)]
    for j in range(a+1):
        g[j] = [x/g[j][j] for x in g[j]]
        for i in range(a+1):
            if i != j:
                g[i] = [x-g[i][j]*y for x, y in zip(g[i], g[j])]
    norm = Q(p, p+1) if a else 1
    raw = sum(tau(u-i)*row[-1] for i, row in enumerate(g))

    b, c = Q(1, p), Q(z, p+1)
    def row(i, w):
        if i == 0:
            return tau(w)
        if i == 1:
            return tau(w-1)-c*tau(w)
        return tau(w-i)-z*b*tau(w-i+1)+b*b*tau(w-i+2)

    def sq(i):
        if i == 0:
            return Q(1)
        return (1-Q(p)*c*c)*(1-b*b if i > 1 else 1)

    orthogonal = sum(p**i*row(i, u)*row(i, v)/sq(i) for i in range(a+1))
    assert raw == orthogonal
    return raw*norm


def kernel(d, m, n, z, difference):
    def factor(p):
        a, u, v = vp(d, p), vp(m, p), vp(n, p)
        ans = local(p, a, u, v, z)
        if difference and a > 0:
            ans -= local(p, a-1, u, v, z)
        return ans
    return prod(factor(p) for p in prime_factors(d*m*n))


def W(u):
    return u*(u-1)**2*(2-u)**2 if 1 <= u <= 2 else Q(0)


def averages():
    # Work with the principal kernel divided by |C(t)|^2 and synthetic local traces.
    checked = means = shared = zeros = 0
    for s, m, n, z in product((2, 3, 5, 7), (1, 6, 12), (5, 18, 25), (-1, 0, 2)):
        ds = sorted({d for t in range(1, 37) for d in divisors(s*t)})
        B = {d: kernel(d, m, n, z, True) for d in ds}
        direct = {}
        for t in range(1, 37):
            val = kernel(s*t, m, n, z, False)
            direct[t] = Q(val, s*t)
            assert val == sum(B[d] for d in divisors(s*t))
            checked += 1
            shared += t % s == 0
            zeros += val == 0
        for U in (Q(1, 3), Q(9, 4), Q(12), Q(18)):
            lhs = sum(direct[t]*W(t/U) for t in direct)
            rhs = 0
            for d, b in B.items():
                a = d//gcd(d, s)
                rhs += Q(b, s*a)*sum(W(a*j/U)/j for j in range(1, 36//a+1))
            assert lhs == rhs
            means += 1
    assert zeros and shared
    return checked, shared, zeros, means, local.cache_info().misses


def integrals():
    # Exact integrals against du/u for W(u) and W(k/u), for arbitrary k>0.
    coeffs = (0, 4, -12, 13, -6, 1)
    base = sum(Q(b, j)*(2**j-1) for j, b in enumerate(coeffs) if j)
    assert base == Q(1, 30)
    count = 0
    for k in (Q(r, d) for r in range(1, 40) for d in range(1, 15)):
        switched = sum(Q(-b, j)*k**j*(k**(-j)-(k/2)**(-j))
                       for j, b in enumerate(coeffs) if j)
        assert switched == base
        count += 1
    return count


if __name__ == "__main__":
    print("phases and repeated s", switch())
    print("kernels, shared, zero, weighted, local Gram", averages())
    print("rational integrals", integrals())
