"""Finite arithmetic and exact margins for the genuine proper-dual short arc."""
from fractions import Fraction as Q
from itertools import product, permutations
from math import gcd, isqrt


def finite_ap():
    counts = dict(records=0, nontrivial_gcd=0, wrap=0, negative_t=0,
                  readback=0, determinants=0)
    primes = (17, 19, 23, 29, 31, 37, 41, 43)
    for M in range(73, 183):
        for D in (2, 3, 4):
            B = isqrt(M // D)
            for anchor in range(0, M, D):
                opts = []
                for b in range(1, B + 1):
                    A = (anchor * b + M // 2) // M
                    m = anchor * b - A * M
                    if gcd(A, b) == 1:
                        opts.append((abs(m), b, A, m))
                _, b, A, m = min(opts)
                g = gcd(b, M)
                assert m % g == 0
                bg = b // g
                assert gcd(bg, M // g) == 1
                for p in primes:
                    if gcd(p, M) != 1 or p <= b:
                        continue
                    for j in (1, 2, 3, -1, -2, -3):
                        beta = (j * pow(p, -1, M)) % M
                        h = (beta - anchor + M // 2) % M - M // 2
                        if abs(h) >= D:
                            continue
                        num = p * (m + b * h) - b * j
                        assert num % M == 0
                        t = num // M
                        assert t != 0 and M * t + b * j != 0
                        assert (A * p + t) % bg == 0
                        assert ((M // g) * t + bg * j) % p == 0
                        assert (anchor + h) % M == beta
                        counts["records"] += 1
                        counts["nontrivial_gcd"] += (g > 1)
                        counts["wrap"] += (anchor + h != beta)
                        counts["negative_t"] += (t < 0)
                        counts["readback"] += True

    def det(A):
        # Size six and exact rational arithmetic.
        ans = 0
        for pi in permutations(range(6)):
            sign = (-1) ** sum(pi[i] > pi[j] for i in range(6) for j in range(i + 1, 6))
            val = sign
            for i in range(6):
                val *= A[i][pi[i]]
            ans += val
        return ans

    for M, b, m, t, pstar in product((70, 84, 101), (2, 3, 6), (-5, 0, 7), (-3, 1), (31, 38)):
        bg = b // gcd(b, M)
        A, B = [], []
        for X, h in ((0, 1), (1, -2), (2, 0), (3, 4), (4, -3), (5, 2)):
            p = pstar + bg * X
            E = Q(p * (m + b * h) - M * t, b * bg)
            A.append([1, X, X * X, h, X * h, X * X * h])
            B.append([1, X, X * X, h, E, X * E])
        assert det(A) == det(B)
        counts["determinants"] += 1
    return counts


def ledger(s, k, ki, ev):
    ba = (ev - k) / 2
    tm = s + (k - ev) / 2
    n = 2 * k - s - ki
    a = k + (k - ev) / 2
    dd = (2 * s + ki - k) / 3
    f0 = s + k - ev
    f1 = 2 * tm + (ev + tm + 2 * ki - 4 * s) / 7
    f2 = 2 * tm + (3 * ki - s) / 4
    return (n + f0 + ba, n + f0 + dd, n + f1,
            n + (6 * a + 7 * (f1 - ba / 7 + dd)) / 13,
            n + (a + 2 * f2) / 3,
            n + (3 * a + 2 * (f2 + dd)) / 5)


def exact_corners():
    intervals = [
        ("0.299890", "0.300185"), ("0.149945", "0.152735"),
        ("0", "0.0360"), ("0", "0.0085"), ("0.289900", "0.290300"),
    ]
    raw_ev = ledger(Q(0), Q(0), Q(0), Q(1))
    assert raw_ev == tuple(map(Q, ("-1/2", "-1", "-13/14", "-10/13", "-5/6", "-7/10")))
    assert all(Q(-2) - r / 2 <= Q(-3, 2) for r in raw_ev)
    assert all(r < 0 for r in ledger(Q(0), Q(0), Q(1), Q(0)))
    rows = []
    for s, k, dk, h, B in product(*(tuple(map(Q, xs)) for xs in intervals)):
        ev = h + s + B  # b has already been reserved term by term.
        rows.append(tuple((r + h + s - k) / 2 for r in ledger(s, k, k + dk, ev)))
    maxima = tuple(max(r[i] for r in rows) for i in range(6))
    worst = max(maxima) - Q("0.1443") / 2
    assert worst == Q(-21958, 3900000)
    assert worst < Q("-0.0054")
    assert (Q("0.0085") + Q("0.300185") / 2 - Q("0.1340") - Q("0.0360")) / 2 < Q("-0.0054")
    return maxima, worst


if __name__ == "__main__":
    print(finite_ap())
    print(exact_corners())
