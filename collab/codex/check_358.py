"""Exact histograms for the two local changes of variables in 358."""
from collections import Counter
from math import gcd
from random import Random

from check_354 import units


def away(n, g):
    while (t := gcd(n, g)) > 1:
        n //= t
    return n


def direct(g, G, P0, P1, A, B, I, m, lift=0):
    h, P = g//G, P0*P1
    M = G**2*I
    L = g*M
    ip = away(I, g)
    data = []
    for R0 in range(A*P % G, L, G):
        R = R0+lift*L
        if gcd(R, ip) > 1:
            continue
        q = gcd(R, M)
        if P*m % q:
            continue
        U = (R-A*P)//G
        aa = [a for a in units(h*P0) if (U-a*I) % (h*P0) == 0]
        if not aa:
            continue
        first = P*m//q*pow(R//q, -1, M//q) % (M//q)
        for S0 in range(first, L, M//q):
            S = S0-2*lift*L
            if (S+B*P) % G:
                continue
            V = (S+B*P)//G
            K = (R*S-P*m)//M
            for a in aa:
                if (K-a*V) % (h*P0) == 0:
                    data.append((R0, S0, K % g))
    return data


def kernel(g, G, P0, P1, A, B, I, m, k, l, n):
    h, P, L = g//G, P0*P1, g*G**2*I
    # g1 supported on G, g2 prime to G
    g2 = away(g, G)
    g1, h1 = g//g2, h//g2
    ans = Counter()
    for a in units(h):
        R = A*P+G*I*a
        assert gcd(R, g1) == 1 and (m+B*R) % G == (n-k*R) % G == 0
        j1 = R*pow(P0, -1, g1) % g1
        j2 = A*P1 % g2
        j0 = j1+(j2-j1)*pow(g1, -1, g2)*g1
        z1 = ((n-k*R)//G)*((m+B*R)//G)*a*pow(g2*A*R, -1, h1)
        z2 = a*(l-k*B*P+(B*n-k*m-k*B*G*I*a)*pow(A, -1, g2))
        z = z1*(L//h1)+z2*pow(g1*G, -1, g2)*(L//g2)
        for j in range(j0 % g, L, g):
            if gcd(j, L) == 1:
                ans[(z+l*P0*j+n*m*P1*pow(j, -1, L)) % L] += G
    return ans


def verify_kernel():
    rng = Random(358)
    ans = Counter()
    for g in (2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 16, 18, 20, 24, 27, 36, 45, 72):
        for G in range(1, g+1):
            if g % G or g*G**2 > 3500:
                continue
            for P0 in (1, 2, 3, 4, 8, 9, 25):
                if gcd(P0, G) > 1 or away(P0, g) > 1:
                    continue
                for I in (1, 2, 3, 4, 5, 6, 8, 9, 12, g):
                    L = g*G**2*I
                    if L > 5000:
                        continue
                    A, B, k, P1 = (rng.choice(units(g))+g*rng.randint(-2, 2)
                                   for _ in range(4))
                    P1 = abs(P1)
                    P = P0*P1
                    m = -A*B*P+rng.randint(-4, 4)*G
                    if G == 1 and I in (1, 2):
                        m = I-1
                    a = direct(g, G, P0, P1, A, B, I, m)
                    assert a == direct(g, G, P0, P1, A, B, I, m, lift=1)
                    ans["periods"] += 1
                    ans["ratios"] += len(a)
                    ans["mixed primes"] += G > 1 and away(g, G) > 1
                    ans["large P0"] += P0 > I
                    ans["multiple ratios"] += len(a) > len(set(a))
                    ans["nonunit I"] += gcd(g, I) > 1
                    l0, n0 = -k*B*P, k*A*P

                    def hist(l, n):
                        return Counter((l*r+n*s-k*G**2*I*t) % L for r, s, t in a)
                    for dl, dn in ((-1, 2), (0, 0), (3, -2), (1, 1)):
                        l, n = l0+dl*G, n0+dn*G
                        assert hist(l, n) == kernel(g, G, P0, P1, A, B, I, m, k, l, n)
                        ans["allowed histograms"] += 1
                    if G == 1:
                        for l, n in ((0, 0), (0, 1), (-2, 0)):
                            assert hist(l, n) == kernel(g, G, P0, P1, A, B, I, m, k, l, n)
                            ans["axes"] += 1
                    else:
                        for l, n in ((l0, n0+1), (l0+1, n0)):
                            v = hist(l, n)
                            assert all(v[(r+L//G) % L] == val for r, val in v.items())
                            ans["vanishing histograms"] += 1
    return ans


if __name__ == "__main__":
    counts = verify_kernel()
    print(dict(counts))
    assert min(counts.values()) > 0
