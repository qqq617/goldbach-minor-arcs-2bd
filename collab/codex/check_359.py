"""Axes, stationary determinant, and exact scale checks for 357–359."""
from collections import Counter
from math import gcd
from random import Random

from check_296 import run_lean
from check_354 import units, phi, divisors
from check_353 import mob


def zeros():
    ans = Counter()
    for g in range(2, 21):
        for C in range(1, 18):
            c = C*g
            for lam in units(g):
                for R in range(-21, 22):
                    if not R:
                        continue
                    for S in range(-21, 22):
                        if R*S <= 0:
                            continue
                        u, v = R-lam*C, S+lam*C
                        if (u*v-R*S) % c:
                            continue
                        for i in divisors(R*S):
                            k = R*S//i
                            D = gcd(i, u, k, v, c)
                            if (u*v-i*k) % (D*c):
                                continue
                            assert C % D == R % D == S % D == 0
                            assert (R//D-S//D-lam*(C//D)) % g == 0
                            ans["zero determinants"] += 1
                            ans["nontrivial gcd"] += D > 1
                            if D > 1 and C < 7:
                                z = sum((u-j*i) % c == (k-j*v) % c == 0
                                        for j in units(c))
                                assert z <= D
                                ans["ratio checks"] += 1
    return ans


def axis():
    ans = Counter()
    rng = Random(359)
    for g in range(2, 49):
        for I in range(1, 52):
            L = g*I
            j0 = rng.choice(units(g))
            direct = [j for j in range(j0, L, g) if gcd(j, L) == 1]
            assert len(direct) == phi(L)//phi(g)
            for t in (0, 1, -2, 6, I, I*g, rng.randint(-300, 300)):
                H = Counter(t*j % L for j in direct)
                alt = Counter()
                budget = 0
                for d in divisors(I):
                    if gcd(d, g) != 1 or not mob(d):
                        continue
                    a = (j0*pow(d, -1, g) % g)*d
                    for j in range(a, L, g*d):
                        alt[t*j % L] += mob(d)
                    if t % (I//d) == 0:
                        budget += I//d
                    else:
                        ans["complete nontrivial periods"] += 1
                        assert t*g*d % L and (I//d)*(t*g*d) % L == 0
                assert alt == H
                assert budget <= sum(divisors(gcd(t, I)))
                ans["axes"] += 1
            b, d, a, D, lam = (rng.choice(units(g)) for _ in range(5))
            z = [(lam*D*b*a-lam*D*d*d*a*u*u*pow(b, -1, g)) % g
                 for u in units(g)]
            roots = sum((u*u-1) % g == 0 for u in units(g))
            assert z.count(0) == roots
            ans["root classes"] += roots
            ans["double axis phases"] += len(z)
    return ans


def scale():
    rng = Random(359)
    ans = Counter()
    for _ in range(50000):
        g = rng.randint(2, 45)
        h = rng.choice(divisors(g))
        G = g//h
        D, b, d, a, K, H, Q, X, V = [rng.randint(1, 20) for _ in range(9)]
        L = b*d//gcd(b, d)
        delta = D*b*d//L
        U = D*L*a
        P0 = rng.choice(divisors(g*g))
        M, N, J = [rng.randint(1, g*G) for _ in range(3)]
        # Exact Xi^(-2)=Z R as polynomials, before imposing any range.
        assert ((g*G**2*X)**2 * h*U*delta ==
                X**2*(g*G)**3*(D*D*b*d*a))
        assert (g*G)**2+P0*J*V <= h*P0*(g**4+h*J*V)//(h*h)
        assert h*M*g*G == M*g*g
        assert h*N*g*G == N*g*g
        assert (Q*H*V*h*P0)*g*G == Q*H*V*P0*g*g
        assert K*g//gcd(D*K, g)*D >= g
        ans["scales"] += 1
    return ans


if __name__ == "__main__":
    for check in (zeros, axis, scale):
        counts = check()
        print(dict(counts), flush=True)
        assert min(counts.values()) > 0
    run_lean(359, "DeterminantSwap", "LocalRatio")
