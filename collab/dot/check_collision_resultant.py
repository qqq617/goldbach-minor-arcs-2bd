"""Exact tests of the cubic/resultant formulas, not of full asymptotics."""

from fractions import Fraction
from itertools import combinations, product
from math import prod
from random import Random


SIGN = (1, -1, -1, 1)


def eval_poly(coeff, x):
    a, b, c = coeff
    return a * x**2 + b * x + c


def coeffs(a, t):
    rest = [[t[j] for j in range(4) if j != i] for i in range(4)]
    return (
        sum(s * x for s, x in zip(SIGN, a)),
        -sum(s * x * sum(z) for s, x, z in zip(SIGN, a, rest)),
        sum(s * x * sum(p * q for p, q in combinations(z, 2))
            for s, x, z in zip(SIGN, a, rest)),
    )


def resultant(p, q):
    a, b, c = p
    d, e, f = q
    return (a * f - c * d)**2 - (a * e - b * d) * (b * f - c * e)


def signed_num(n, d):
    return sum(s * x * prod(d[j] for j in range(4) if j != i)
               for i, (s, x) in enumerate(zip(SIGN, n)))


def main():
    rng = Random(1216)
    cubic = specialization = roots = grid = 0
    ns = [i for i in range(-20, 21) if i]
    for _ in range(2000):
        k = rng.choices(ns, k=4)
        ell = rng.choices(ns, k=4)
        g = rng.choices(ns, k=4)
        u = rng.choice(ns)
        a = [x * y for x, y in zip(k, g)]
        t = [x * y for x, y in zip(ell, g)]
        lhs = signed_num(a, [u - x for x in t]) + prod(g) * signed_num(k, ell)
        assert lhs == u * eval_poly(coeffs(a, t), u)
        cubic += 1

        alpha, beta, gamma = [Fraction(rng.choice(ns), rng.choice(ns)) for _ in range(3)]
        eta = gamma - alpha + beta
        p = coeffs((0, beta, 0, 0), (0, 1, 0, 0))
        q = coeffs((0, beta, gamma, eta), (0, 1, 1, 1))
        assert p == (-beta, 0, 0)
        assert q == (-alpha, 2 * alpha, -alpha)
        assert resultant(p, q) == (alpha * beta)**2 != 0
        specialization += 1

        modulus = rng.choice((3, 5, 7, 11, 17, 23, 31, 59))
        x = rng.randrange(modulus)
        a, b, d, e = [rng.randrange(modulus) for _ in range(4)]
        p = a, b, -(a * x**2 + b * x) % modulus
        q = d, e, -(d * x**2 + e * x) % modulus
        hit = [t for t in range(modulus)
               if eval_poly(p, t) % modulus == 0 == eval_poly(q, t) % modulus]
        assert x in hit
        assert resultant(p, q) % modulus == 0
        if any(p) or any(q):
            assert len(hit) <= 2
        roots += 1

    # This small-grid check exercises the actual pole-to-g substitution;
    # the general exceptional count is formally checked in Lean.
    ell = (1, -2, 3, -4, -5, 6)
    k = (2, 2, 6, 4, -10, -6)
    m = [Fraction(x, y) for x, y in zip(k, ell)]
    assert m[0] - m[1] == m[2] - m[3] == m[4] - m[5]
    for g in product(range(1, 5), repeat=6):
        t = [x * y for x, y in zip(ell, g)]
        mt = [x * y for x, y in zip(m, t)]
        kg = [x * y for x, y in zip(k, g)]
        i = (0, 1, 4, 5)
        assert resultant(coeffs(mt[:4], t[:4]), coeffs([mt[j] for j in i], [t[j] for j in i])) == (
            resultant(coeffs(kg[:4], t[:4]), coeffs([kg[j] for j in i], [t[j] for j in i]))
        )
        grid += 1
    print(f"cubic={cubic}, explicit specializations={specialization}, "
          f"shared modular roots={roots}, actual scaled grids={grid}")


if __name__ == "__main__":
    main()
