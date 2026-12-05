"""Exact finite checks for the two Möbius columns and the nonzero Poisson bands."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, prod

from check_172_175 import factor, mobius, ramanujan
from check_176_178 import phi
from check_179_181 import divisors
from check_192_195 import characters, field, inducing_table, units
from check_200_203 import phase_table


def check_mobius_weights():
    marked_checks = repeated = harmonic = 0
    for window in ((2, 3), (3, 5, 7), (7, 11, 13), (17, 19)):
        for n in range(1, 701):
            markers = [p for p in window if n % p == 0]
            reconstructed = 0
            for p in markers:
                cofactor = n // p
                least = min((v for v in window if cofactor % v == 0), default=701)
                if p < least:
                    reconstructed -= mobius(cofactor)
            assert reconstructed == (mobius(n) if markers else 0)
            marked_checks += 1
            repeated += any(n % (p*p) == 0 for p in markers)
    for c, n in product(range(1, 45), range(1, 90)):
        weight = prod(Fraction(p, p-1) for p in factor(n) if c % p)
        assert Fraction(n * phi(c), phi(c*n)) == weight
        harmonic += 1
    return marked_checks, repeated, harmonic


def check_progressions():
    count = 0
    signs = Counter()
    for target in (350, 426, 590, 746, 910, 1214, 1430, 1436, 1598, 2194):
        for a, b, e, d, h in product((3, 5, 7), (5, 7, 11), (3, 5, 15),
                                     range(2, 15), range(2, 13)):
            left, right = a*d, b*e*h
            if gcd(left*right, target) > 1 or gcd(left, right) > 1:
                continue
            lower, upper = (target+2)//3, 2*target//3
            left_rows = {n for n in range(max(2*left, ((lower+left-1)//left)*left),
                                          upper+1, left) if gcd(n, target) == 1}
            right_rows = {m for m in range(max(2*right, ((lower+right-1)//right)*right),
                                           upper+1, right) if gcd(m, target) == 1}
            direct = {n for n in left_rows if target-n in right_rows}
            from_left = {n for n in left_rows if n % right == target % right
                         and target-n >= 2*right}
            from_right = {target-m for m in right_rows if m % left == target % left
                          and target-m >= 2*left}
            assert direct == from_left == from_right
            sign = mobius(d)*mobius(h)*(-1 if e == 15 else 1)
            signs[sign] += len(direct)
            count += 1
    assert all(signs[s] for s in (-1, 0, 1))
    return count, tuple(signs[s] for s in (-1, 0, 1))


def check_reduced_gauss():
    equalities = imprimitive_nonzero = 0
    for c in (1, 4, 8, 9, 12, 15, 16, 18, 20, 25, 27, 30, 45):
        modulus, gen = field(c)
        phase = phase_table(c, modulus, gen)
        expansions = {}
        for q in divisors(c):
            local_phase = phase_table(q, modulus, gen)
            terms = []
            for chi in characters(q, modulus, gen):
                gauss = sum(value*local_phase[z] for z, value in chi.items()) % modulus
                conjugate = sum(pow(value, -1, modulus)*local_phase[-z % q]
                                for z, value in chi.items()) % modulus
                conductor, _ = inducing_table(chi, q)
                quotient = q // conductor
                expected = conductor if gcd(quotient, conductor) == 1 and mobius(quotient) else 0
                assert gauss*conjugate % modulus == expected
                if conductor == 1:
                    assert gauss == mobius(q) % modulus
                imprimitive_nonzero += bool(gauss and 1 < conductor < q)
                terms.append((chi, gauss))
            expansions[q] = terms
        for t, nu in product((-11, -1, 1, 7), range(1, 2*c+2)):
            if gcd(t, c) > 1:
                continue
            common = gcd(c, nu)
            q, j = c//common, nu//common
            for w in units(c):
                expected = phase[t*nu*pow(w, -1, c) % c]
                transformed = sum(gauss*chi[w % q]*pow(chi[t*j % q], -1, modulus)
                                  for chi, gauss in expansions[q])
                assert (transformed - phi(q)*expected) % modulus == 0
                equalities += 1
    assert imprimitive_nonzero
    return equalities, imprimitive_nonzero


def check_frequency_sets():
    separated = one_small = energies = 0
    for a, b in product(range(5, 28), range(7, 35)):
        if gcd(a, b) > 1:
            continue
        assert (a*pow(a, -1, b) + b*pow(b, -1, a)-1) % (a*b) == 0
        for threshold in (3, 5, 8):
            for nu in range(1, (a*b-1)//(threshold**2)+1):
                ga, gb = gcd(nu, a), gcd(nu, b)
                assert nu % (ga*gb) == 0
                events = (a//ga <= threshold, b//gb <= threshold)
                assert not all(events)
                one_small += any(events)
                separated += 1
    for c in range(3, 41):
        values = {n: ramanujan(c, n) for n in range(-c, c+1)}
        for start in range(1, c):
            for stop in range(start+1, c+1):
                frequencies = range(start, stop+1)
                energy = sum(values[i-j] for i in frequencies for j in frequencies)
                assert 0 <= energy <= c*len(frequencies)
                assert abs(sum(values[i] for i in frequencies)) <= stop*len(divisors(c))
                energies += 1
    assert one_small
    return separated, one_small, energies


def check_bounds():
    f = Fraction
    limits = (
        (2*f(".462")+f(".074"), 5*f(".034")+7*f(".462")+8*f(".074")),
        (2*f(".471")+f(".074")-f(".017"), 6*f(".018")+7*f(".471")+8*f(".074")),
        (2*f(".450")+f(".059")+f(".035"), 5*f(".018")+7*f(".450")+8*(f(".059")+f(".035"))),
    )
    assert limits == ((f(".998"), f("3.996")), (f(".999"), f("3.997")), (f(".994"), f("3.992")))
    assert all(x < 1 and y < 4 for x, y in limits)
    assert f(".524")-f(".073") < f(".462") and f(".519")-f(".449")-f(".058") < f(".034")
    assert 19*f(".0267") < f(".5081")
    rho = f(1, 50000)
    count = 0
    for s, delta, fraction in product((f(".5081"), f(".5175"), f(".868")),
                                      (f(0), f(".02"), f(".0267"), f(".04"), f(".12")),
                                      (f(0), f(1, 2), f(1))):
        g = fraction*(s/19-rho)
        z, total = s+delta, 2*s+delta
        first = -(f(3, 20)*total)+z/4+f(17, 20)*g
        second = -total/8+z/8+g
        assert first == (2*delta-s+17*g)/20 and second == g-s/8
        assert (delta-g > rho) or (first <= -17*rho/20 and second < 0)
        count += 1
    return len(limits), count


if __name__ == "__main__":
    print("Least-prime identities, repeated markers, totient weights:", *check_mobius_weights())
    print("Progression comparisons and negative/zero/positive rows:", *check_progressions())
    print("Reduced Gauss equalities and nonzero imprimitive cases:", *check_reduced_gauss())
    print("Disjointness checks, one small denominator, interval energies:", *check_frequency_sets())
    print("Dispersion ranges and frequency exponent checks:", *check_bounds())
