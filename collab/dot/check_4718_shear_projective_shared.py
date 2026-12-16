#!/usr/bin/env python3
"""有限核对：补偿、标槽格，以及 47.18 角点；不验证解析大筛。"""
from itertools import combinations, product
from math import gcd, prod


def kl_counts(p, m, z):
    a = [0] * p
    for t in range(1, p):
        a[(m * t + z * pow(t, -1, p)) % p] += 1
    return a


def ram_counts(p, z):
    a = [0] * p
    for t in range(1, p):
        a[z * t % p] += 1
    return a


def vanishes(v):
    # 元素 Σv[j]ζ_p^j 为零当且仅当向量常数。
    return len(set(v)) == 1


def compensation():
    n = 0
    for p in (3, 5, 7, 11, 13):
        for m, A in product(range(1, p), repeat=2):
            rows = [kl_counts(p, m, -A * z) for z in range(1, p)]
            assert vanishes([sum(v[j] for v in rows) - (j == 0)
                             for j in range(p)])
            for z, row in enumerate(rows, 1):
                # 从物理 x 单位平均作 Fourier 后，乘 (p-1)。
                ram = ram_counts(p, -A * z)
                ramm = ram_counts(p, m)
                corr = [sum(ram[i] * ramm[(j-i) % p]
                            for i in range(p)) for j in range(p)]
                assert vanishes([corr[j] - (j == 0) for j in range(p)])
                direct = [0] * p
                for t in range(1, p):
                    direct[(m * t - A * z * pow(t, -1, p)) % p] += p-1
                    for y in range(1, p):
                        direct[(m * t-A*z*y) % p] -= 1
                assert vanishes([direct[j]-(p-1)*row[j]+(j == 0)
                                 for j in range(p)])
                n += 1
    return n


def condition_lattice():
    n = 0
    for ps in ((3,), (3, 5), (3, 5, 7)):
        b = prod(ps)
        for la in product(*(range(p+1) for p in ps)):
            # 有限 slope 0..p-1；p 自身表示 infinity。
            a = prod(p for p, z in zip(ps, la) if z == p)
            d = b//a
            z = next(v for v in range(d) if all(
                (v-a*k) % p == 0 for p, k in zip(ps, la) if k < p))
            for x, y in product(range(-5, 6), repeat=2):
                membership = all(
                    x % p == 0 if k == p else (y-k*x) % p == 0
                    for p, k in zip(ps, la))
                pullback = x % a == 0 and (y-z*(x//a)) % d == 0
                assert membership == pullback
                if membership and gcd(x, y) == 1:
                    v1 = x//a
                    v2 = (y-z*v1)//d
                    assert gcd(v1, v2) == 1
                    for q in (11, 13):
                        assert a*d % q != 0
                        assert (a*v1-x) % q == (z*v1+d*v2-y) % q == 0
                n += 1
    return n


def exact_ie():
    C = list(product((3, 5), (7, 11), (13, 17)))
    def val(c, j):
        return (sum(c)*j + prod(c)) % 19 - 9
    def mark(c, c2, I):
        return all(c[i] == c2[i] for i in I)
    n = 0
    for j in range(1, 13):
        sums = []
        for k in range(1, 4):
            for I in combinations(range(3), k):
                b = {}
                for c in C:
                    key = tuple(c[i] for i in I)
                    b[key] = b.get(key, 0) + val(c, j)
                lhs = sum(z*z for z in b.values())
                rhs = sum(val(c, j)*val(c2, j) for c, c2 in product(C,repeat=2)
                          if mark(c, c2, I))
                assert lhs == rhs
                sums.append((-1)**(k+1) * lhs)
                n += 1
        assert sum(sums) == sum(val(c,j)*val(c2,j)
                                for c,c2 in product(C,repeat=2)
                                if gcd(prod(c),prod(c2)) > 1)
    return n


def corners():
    rows = []
    for y, pi, eta, d, j in product(
            (266975,267177), (498325,498527), (61649,61851),
            (211499,215501), (0,1965)):
        q = pi+eta
        ell = d+j
        sigma = q-ell
        h = y+sigma+q-10**6
        rho = eta-j
        v = pi-d
        rows.append((sigma+h-2*y, rho, 2*h-sigma, ell, v-y, y-rho))
    assert max(t[0] for t in rows) == -8839
    assert min(t[1] for t in rows) == 59684
    assert max(t[2] for t in rows) == 3989
    assert min(t[3] for t in rows) > 0
    assert min(t[4] for t in rows) == 15647
    assert min(t[5] for t in rows) == 205124
    assert 3989 < 4000 < min(8839,59684)
    return len(rows)


if __name__ == "__main__":
    print("compensation, lattice, signed IE, corners:",
          compensation(), condition_lattice(), exact_ie(), corners())


