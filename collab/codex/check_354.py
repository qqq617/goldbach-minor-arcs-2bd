"""Finite checks for 354. The spectral moment (T) is not being assumed."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import gcd, tau, fsum
import cmath

from check_344 import divisors
from check_353 import mob


@lru_cache(None)
def units(n):
    return [u for u in range(n) if gcd(n, u) == 1]


def phi(n):
    return len(units(n))


def incidence():
    ans = Counter()
    for c in [*range(1, 13), 16, 18, 24, 25, 27, 36, 60, 72]:
        data = [(D, d, b, mob(d)*mob(b)*phi(c)//phi(c//D),
                 c//D//gcd(c//D, d*b)) for D in divisors(c)
                for b, d in product(divisors(c//D), repeat=2) if mob(d)*mob(b)]
        ns = range(c) if c <= 16 else sorted(set(divisors(c)+[2, 3, 4, 5, 7, 14, 0]))
        for i, k in product(ns, repeat=2):
            true = Counter((a*i % c, pow(a, -1, c)*k % c) for a in units(c))
            rest = [x for x in data if i % (x[0]*x[2]) == k % (x[0]*x[1]) == 0]
            for u, v in product(ns, repeat=2):
                calc = 0
                for D, d, b, w, level in rest:
                    if u % (D*d) or v % (D*b):
                        continue
                    if (u//(D*d)*(v//(D*b))-i//(D*b)*(k//(D*d))) % level == 0:
                        calc += w
                assert calc == true[u % c, v % c], (c, i, k, u, v, calc)
                ans["systems"] += 1
                ans["multiple"] += calc > 1
                ans["det alone fails"] += calc == 0 and (u*v-i*k) % c == 0
    return ans


def finite_kernel():
    """Two nested complete sums. The ith scale may share factors with g."""
    ans = Counter()
    err = 0
    for g, C, D, I0 in product((2, 3, 4, 5, 6, 7, 9), (1, 4, 9, 12),
                               (1, 3, 5), (1, 2, 3, 5)):
        c = C*D
        if gcd(g, c) > 1:
            continue
        for d, b in [(1, 1), (C, C), (C, 1), (1, C)]:
            a = C*(1+g)
            lam = 2*g-1
            L = gcd(C, b*d)
            Delta = D*b*d//L
            Cstar = C//L
            a0 = gcd(a, Cstar)
            a1 = a//a0
            c0 = Cstar//a0
            m1 = -lam*lam*c*pow(Delta*a1, -1, g) % g-g
            rt = lam*C*pow(d*a, -1, g) % g
            nt = lam*lam*c*pow(a, -1, g) % g
            lt = -lam*lam*c*d*pow(b, -1, g) % g
            modulus = g**3*I0
            cm = m1*c0
            J = [(j, pow(j, -1, modulus)) for j in range(rt, modulus, g)
                 if gcd(j, modulus) == 1]
            local = [(j, (cm*iv) % (modulus//g)+q*(modulus//g)) for j, iv in J
                     for q in range(g)]
            assert all((j*s-cm) % (modulus//g) == 0 and (s+lam*C//b) % g == 0
                       for j, s in local)
            roots = [cmath.exp(tau*1j*i/modulus) for i in range(modulus)]
            for n, l in [(nt, lt), (nt-g, lt+g), (nt+1, lt), (nt, lt-1)]:
                counts = Counter((l*j+n*s-lam*D*d*(j*s-cm)) % modulus
                                 for j, s in local)
                if n % g == nt and l % g == lt:
                    dual = Counter((l*j+n*cm*iv) % modulus for j, iv in J)
                    assert counts == Counter({x: g*y for x, y in dual.items()})
                    ans["exact nonzero classes"] += 1
                else:
                    # Whole g-cycles when the n class is false. In the other
                    # case repeated shifts by modulus/g permute the j values.
                    step = (n-nt if n % g != nt else l-lt)*(modulus//g)
                    assert all(counts[(x+step) % modulus] == cnt for x, cnt in counts.items())
                    z = sum((fsum(roots[x].real*cnt for x, cnt in counts.items()),
                             1j*fsum(roots[x].imag*cnt for x, cnt in counts.items())))
                    err = max(err, abs(z)/len(local))
                    ans["vanishing classes"] += 1
                ans["complete terms"] += len(local)
                ans["g divides modulus variable"] += I0 % g == 0
    assert err < 1e-14
    return ans


if __name__ == "__main__":
    for test in (incidence, finite_kernel):
        counts = test()
        print(dict(counts), flush=True)
        assert min(counts.values()) > 0
