"""Phase checks for the genuine proper-dual q-arc global angular square."""
from fractions import Fraction as F
from math import gcd, lcm
from itertools import product


def check():
    checks = dict(crt=0, common_d_M=0, nonzero_units=0, diagonal_support=0,
                  signed_shift=0)
    for M, d, m, D in product(range(2, 26), range(2, 17), range(1, 12), range(-12, 13)):
        if gcd(m, d * M) != 1:
            continue
        for alpha0, sign in ((1, 1), (d - 1, -1), (-d + 1, -1)):
            # Both choices give the same finite frequency. Include negative V signs in alpha0.
            eta = (D * pow(m, -1, d * M)) % (d * M)
            if sign < 0:
                eta -= d * M
            for n in (-2, -1, 0, 1, 2):
                y = M * n - eta
                assert (D + y * m) % M == 0
                U = (D + y * m) // M
                assert (n - U * pow(m, -1, d)) % d == 0
                left = F(alpha0 * eta, d * M) + F(alpha0 * y, d * M)
                right = F(alpha0 * n, d)
                assert left == right
                assert (right - F(alpha0 * U * pow(m, -1, d), d)).denominator == 1
                checks["crt"] += 1
                checks["common_d_M"] += (gcd(d, M) > 1)
                checks["signed_shift"] += (y < 0 and alpha0 < 0)

    P = (23, 29, 31, 37, 41)
    for p, q, M, j, k in product(P, P, (161, 169, 173, 179, 184, 197, 203, 211),
                                  (-2, -1, 1, 2), (-2, -1, 1, 2)):
        m = lcm(p, q)
        if gcd(m, M) != 1:
            continue
        D = (m // p) * j - (m // q) * k
        for y in range(-3, 4):
            if (D + y * m) % M:
                continue
            U = (D + y * m) // M
            if p == q:
                assert abs(D + y * m) < M
                assert j == k and y == U == 0
                checks["diagonal_support"] += 1
            else:
                assert U != 0 and gcd(U, m) == 1
                checks["nonzero_units"] += 1
    maximum = F("0.1443") / 2 - F(21958, 3900000)
    worst = maximum - F("0.1340") / 2 - F("0.018990") / 2
    assert worst == F(-77807, 7800000)
    assert worst < F("-0.0054")
    return checks, worst


if __name__ == "__main__":
    print(check())
