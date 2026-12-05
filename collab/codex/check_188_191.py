"""Finite arithmetic checks for the two sieves, the four factors and the Fourier coefficient."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import comb, gcd, prod

from check_172_175 import factor, mobius, primes_through
from check_179_181 import divisors, truncated_weight


def check_exponents():
    f = Fraction
    a, b, e = f(".074"), f(".450"), f(".059")
    left, right = f(".4445"), f(".0011")
    assert 2*left+a == f(".963") and 5*e+7*left+8*a == f("3.9985")
    assert 2*(b+right)+e == f(".9612") and 5*a+7*(b+right)+8*e == f("3.9997")
    sieve = f(1, 10000)
    assert f(".444")+sieve < left and f(".001")+sieve <= right
    assert a+b+e+2*sieve < 1
    assert 2*f(".444") < 1-a and 3*f(".308") < 1-a
    assert 3*f(".001") < 1-b-e
    assert (1+b+e+f(".240"))/2 < f(".875")


def band_values(n, band, order):
    count = sum(n % p == 0 for p in band)
    rho = int(count == 0)
    upper = sum((-1)**j * comb(count, j) for j in range(min(order, count)+1))
    bad = comb(count, order+1) if count > order else 0
    assert 0 <= upper-rho <= bad
    return rho, upper, bad


def check_joint_sieve():
    bands = ((2, 3, 5), (7, 11, 13))
    a, be = 17, 19*23
    period = prod(p for band in bands for p in band)
    moments = checks = bad_cases = 0
    for shift in (2, 30, 2*7*11*13):
        v0 = shift*pow(a, -1, be) % be
        t0 = (shift-a*v0)//be
        for left_bands, right_bands in ((1, 1), (1, 2), (2, 1), (2, 2)):
            tables, means = [], []
            for i, band in enumerate(bands):
                mod = prod(band)
                values = []
                for j in range(mod):
                    v, t = v0+be*j, t0-a*j
                    vr, vu, vb = band_values(v, band, 2) if i < left_bands else (1, 1, 0)
                    tr, tu, _ = band_values(t, band, 2) if i < right_bands else (1, 1, 0)
                    values.append((vr*tr, vu*tu, vb*tu))
                expected = Fraction(1)
                for p in band:
                    tested = int(i < left_bands) + int(i < right_bands)
                    roots = 1 if tested == 2 and shift % p == 0 else tested
                    expected *= 1-Fraction(roots, p)
                assert expected == Fraction(sum(x[0] for x in values), mod)
                tables.append(values)
                means.append([Fraction(sum(x[k] for x in values), mod) for k in range(3)])
                moments += 1
            observed = Counter()
            for j in range(period):
                x, y = (table[j % len(table)] for table in tables)
                for k, l in ((0, 0), (1, 1), (2, 1), (1, 2)):
                    observed[k, l] += x[k]*y[l]
            for (k, l), total in observed.items():
                assert Fraction(total, period) == means[0][k]*means[1][l]
                checks += 1
            bad_cases += observed[1, 1] > observed[0, 0]
    assert bad_cases > 0
    return moments, checks, bad_cases


@cache
def restricted_mobius(n, bound, roughness):
    return sum(mobius(d) for d in divisors(n) if d <= bound
               and all(p > roughness for p in factor(d)))


def check_interpolation():
    cases = survived = grouped_small = 0
    for bound, cutoff in ((7, 5), (13, 7), (19, 11)):
        for n in range(max(bound**2, cutoff**3)+1, 6501):
            roots = factor(n)
            rho = int(min(roots) > 3)
            composite = int(roots != {n: 1})
            mu_sum = -truncated_weight(n, bound)
            assert rho*composite*(1-mu_sum) == rho*(1-restricted_mobius(n, bound, 3))
            cases += 1
            if not (rho and composite and mu_sum):
                continue
            large = max(roots)
            assert large*bound < n
            block = large
            if large < cutoff:
                block = 1
                for p in sorted(roots, reverse=True):
                    for _ in range(roots[p]):
                        block *= p
                        if block >= cutoff:
                            break
                    if block >= cutoff:
                        break
                grouped_small += 1
            assert n % block == 0 and min(block, n//block) >= cutoff
            survived += 1
    assert survived and grouped_small
    return cases, survived, grouped_small


def check_original_rows():
    signs = {31: 1, 37: 1, 5*7: -1, 5*11: -1}
    rows = composite_rows = surviving_rows = 0
    signs_seen = set()
    for shift, a, b, e in product(range(160000, 160060, 2), (13, 17), (19, 23), signs):
        for t in range(1, (2*shift)//(3*b*e)+1):
            m = b*e*t
            n = shift-m
            if not shift <= 3*n <= 2*shift or n % a or gcd(n, shift) != 1:
                continue
            v = n//a
            v_roots, t_roots = factor(v), factor(t)
            cv = int(v_roots != {v: 1} and min(v_roots) > 2)
            ct = int(t_roots != {t: 1} and min(t_roots) > 2)
            vy = cv * int(min(v_roots) > 3)
            ty = ct * int(min(t_roots) > 3)
            lv, rt = -truncated_weight(v, 13), -truncated_weight(t, 5)
            original = signs[e]*cv*ct
            residual = signs[e]*vy*ty*lv*rt
            discarded = (cv-vy)*ct + vy*(ct-ty) + vy*(1-lv)*ty + vy*lv*ty*(1-rt)
            assert original == residual + signs[e]*discarded
            if residual:
                assert max(v_roots)*13 < v and max(t_roots)*5 < t
                signs_seen.add(signs[e])
                surviving_rows += 1
            composite_rows += cv*ct
            rows += 1
    assert signs_seen == {-1, 1}
    return rows, composite_rows, surviving_rows


def check_fourier_coefficients():
    modulus, length = 12289, 512
    root = pow(11, (modulus-1)//length, modulus)
    assert pow(root, length, modulus) == 1 and pow(root, length//2, modulus) != 1
    powers = [pow(root, i, modulus) for i in range(length)]
    primes = primes_through(169)
    shifts = positive = negative = 0
    for shift in range(160, 255, 2):
        left, right = Counter(), Counter()
        for a, p in product((3, 5, 7), primes):
            if a <= shift//32 and shift <= 3*a*p <= 2*shift:
                left[a*p] += p  # Integer weights keep the Fourier check exact.
        for b, e, t in product((3, 5, 7), (7, 11, 15, 21, 35), primes):
            if b <= shift//28 and e <= shift//8 and 53 <= b*e*t <= 170:
                right[b*e*t] -= mobius(e)*b
        coefficient = sum(value*right[shift-n] for n, value in left.items())
        transform = 0
        for j in range(length):
            f = sum(value*powers[j*n % length] for n, value in left.items())
            g = sum(value*powers[j*m % length] for m, value in right.items())
            transform += f*g*powers[-j*shift % length]
        assert transform*pow(length, -1, modulus) % modulus == coefficient % modulus
        positive += coefficient > 0
        negative += coefficient < 0
        shifts += 1
    assert positive and negative
    return shifts, positive, negative


if __name__ == "__main__":
    check_exponents()
    print("Band densities, joint CRT moments, strict upper sieves:", *check_joint_sieve())
    print("Interpolation identities, nonzero factorizations, greedy splits:", *check_interpolation())
    print("Original rows, rough composite pairs, nonzero weighted residuals:", *check_original_rows())
    print("Exact moving-window Fourier coefficients, positive and negative:", *check_fourier_coefficients())
