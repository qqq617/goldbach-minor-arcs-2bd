"""Finite identities for the signed high frequencies in notes 215–218."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd, lcm

from check_172_175 import mobius
from check_179_181 import divisors
from check_192_195 import field, units
from check_200_203 import phase_table


# (a, d, b, h, e); all marked factors in each tuple are distinct.
CASES = ((2, 3, 5, 1, 7), (2, 1, 3, 1, 35), (2, 1, 7, 1, 15),
         (3, 1, 2, 5, 7), (5, 1, 2, 1, 21))


def check_short_quotients():
    samples = rational_checks = 0
    for a, d, b, h, e in CASES:
        left, base = a*d, b*h
        right = base*e
        assert gcd(left, right) == gcd(base, e) == 1
        for nu in range(-300, 301):
            if not nu:
                continue
            d1, d2 = gcd(nu, left), gcd(nu, right)
            j, m1, m2 = nu//(d1*d2), left//d1, right//d2
            assert gcd(j, m1*m2) == 1
            assert Fraction(nu, left*right) == Fraction(j, m1*m2)
            phase = Fraction(nu*pow(left, -1, right), right)
            reduced = Fraction(j*pow(m1, -1, m2), m2)
            assert (phase-reduced).denominator == 1
            assert min(m1, m2)*(d1*d2)**19 >= min(left, right)*(d1*d2)**18
            samples += 1
            if gcd(nu, e) == 1:
                for m, v in ((1, 1), (-1, 2), (2, 3), (3, 5)):
                    if gcd(m*v, e) != 1:
                        continue
                    assert ((v*nu-m*left*base) % e == 0) == (
                        (v*j-m*(left//d1)*(base//d2)) % e == 0)
                    rational_checks += 1

    a, b, e, d, h = map(Fraction, (".0735", ".4495", ".0585", ".505", ".006"))
    u, v = a+d, b+e+h
    rho, zeta = Fraction(1, 1000), Fraction(1, 10000)
    assert min(u, v)/19-rho < u+v-1 < u+v-1+2*zeta < a+min(d, v)/19-rho
    assert 14*(u+v)+5*max(u, v) > 17 and d > Fraction(".462")
    assert d > Fraction(".5") and v > Fraction(".5")
    return samples, rational_checks


def check_nonunit_marker():
    a, b, e, d, h, p = map(Fraction, (".0735", ".4495", ".0585", ".445", ".0355", ".040"))
    u, v = a+d, b+e+h
    g = u+v-1
    assert g-e == Fraction(".0035") and e-p == Fraction(".0185")
    assert v-p > Fraction(".5") and 14*(u+v)+5*max(u, v) > 17
    assert g+Fraction(2, 10000) < p+min(u, v-p)/19-Fraction(".001")
    checks = 0
    for w, p, column in ((11, 23, 2*3*5*7), (7, 17, 2*3*5*11)):
        e = w*p
        lo, hi = 321, 2035
        for c in units(w):
            count = sum(gcd(j, column) == 1 and (p*j*pow(column, -1, e)) % e == p*c
                        for j in range(lo+1, hi+1))
            expanded = 0
            for z in divisors(column):
                residue = c*column*pow(z, -1, w) % w
                expanded += mobius(z)*((hi//z-residue)//w - (lo//z-residue)//w)
            assert count == expanded and count > 0
            checks += 1
    return checks


def check_hard_projection():
    comparisons = nonunits = endpoint_values = 0
    target = 47
    for a, d, b, h, e in CASES:
        left, base = a*d, b*h
        right, period = e*base, left*e*base
        assert gcd(target, period) == 1
        prime, gen = field(period)
        phase = phase_table(period, prime, gen)
        physical = [(n, n*n-11*n+3) for n in range(target//3+1, 2*target//3+1)]
        upper = min(43, (period-1)//2)
        samples = range(-upper, upper+1)
        fourier = {nu: sum(w*phase[-nu*n % period] for n, w in physical) % prime
                   for nu in samples}
        inverse_period = pow(period, -1, prime)

        @cache
        def clipped(lower):
            freqs = [nu for nu in samples if abs(nu) > lower]
            return tuple(sum(fourier[nu]*phase[nu*n % period] for nu in freqs)
                         * inverse_period % prime for n in range(period))

        # Integer powers give the exact strict lower endpoint even in a tie.
        for limit, common, scale in product((1, 3), (1, 30), (1, 2)):
            direct = Counter()
            n0 = left*target*pow(left, -1, right)
            for nu in samples:
                d1, d2 = gcd(nu, left), gcd(nu, right)
                m1, m2, p = left//d1, right//d2, d1*d2
                if min(m1, m2) <= limit or gcd(nu, d*h) > common:
                    continue
                if abs(nu)**19*scale <= p**19*min(m1, m2):
                    continue
                r = nu*pow(left*base, -1, e) % e
                direct[r] += fourier[nu]*phase[nu*n0 % period]

            for r in range(1, e):
                f = e//gcd(r, e)
                total = 0
                for g1, g2 in product(divisors(left), divisors(base)):
                    d2 = (e//f)*g2
                    smaller = min(left//g1, right//d2)
                    if smaller <= limit or gcd(g1, d)*gcd(g2, h) > common:
                        continue
                    power = (g1*d2)**19*smaller
                    lower = max(n for n in range(upper+1) if n**19*scale <= power)
                    window = clipped(lower)
                    for t1, t2 in product(divisors(left//g1), divisors(base//g2)):
                        u1, u2 = left//(g1*t1), base//(g2*t2)
                        coeff = mobius(t1)*mobius(t2)*u1*u2
                        for n in range(0, period, u1):
                            if (target-n) % u2 == 0:
                                total += coeff*window[n]*phase[r*(target-n)*(period//e) % period]
                                endpoint_values += n in (0, target) and window[n] != 0
                assert (total-direct[r]) % prime == 0
                nonunits += gcd(r, e) > 1 and direct[r] % prime != 0
                comparisons += 1
    assert endpoint_values and nonunits
    return comparisons, nonunits, endpoint_values


def check_interval_spectrum():
    markers = (5, 7, 11, 15, 21, 35)
    period = lcm(*markers)
    prime, gen = field(period)
    phase = phase_table(period, prime, gen)
    weights = Counter()
    for e in markers:
        for r in range(1, e):
            if r not in (1, e-1):
                weights[Fraction(r, e)] += (3*r+2*e) % 13 - 6
    denominators = sorted({point.denominator for point in weights})
    intervals = ((0, 1, 3), (1, 2, 3), (2, 3, 3), (0, 3, 7), (3, 7, 7),
                 (1, 5, 11), (0, 1, 35), (0, 1, 1))
    comparisons = biases = 0
    for start, stop, grid in intervals:
        spectrum = Counter()
        expected_constant = Fraction(0)
        for f in denominators:
            selected = [v for v in range(f) if start*f <= grid*v < stop*f]
            source = {c: weights[Fraction(c, f)] for c in units(f)}
            expected_constant += Fraction(len(selected)*sum(source.values()), f)
            coeff = [sum(phase[-v*n*(period//f) % period] for v in selected)
                     * pow(f, -1, prime) % prime for n in range(f)]
            spectrum[0] += sum(source.values())*coeff[0]
            for q in divisors(f):
                if q == 1:
                    continue
                d = f//q
                for h in units(q):
                    spectrum[h*(period//q)] += sum(
                        w*coeff[d*(h*pow(c, -1, q) % q)] for c, w in source.items())
        assert (spectrum[0]*expected_constant.denominator
                - expected_constant.numerator) % prime == 0
        biases += expected_constant != Fraction(stop-start, grid)*sum(weights.values())
        values = []
        for t in range(period):
            actual = sum(w for point, w in weights.items()
                         if start*point.denominator <= grid*(t*point.numerator % point.denominator)
                         < stop*point.denominator)
            synthesized = sum(w*phase[t*n % period] for n, w in spectrum.items())
            assert (actual-synthesized) % prime == 0
            values.append(actual)
            comparisons += 1
        assert sum(values) == period*expected_constant
        assert (sum(v*v for v in values) - period*sum(
            w*spectrum[-n % period] for n, w in spectrum.items())) % prime == 0
    assert biases
    return comparisons, biases


def check_centered_progressions():
    comparisons = zero_modes = 0
    for e, step, cycles in ((5, 3, 4), (15, 7, 3), (21, 2, 5), (35, 3, 2)):
        period = e*step*cycles
        prime, gen = field(period)
        phase = phase_table(period, prime, gen)
        for origin in range(step):
            ys = range(origin, period, step)
            first = next(y for y in ys if y % e == 0)
            for n in range(period):
                actual = sum((e*int(y % e == 0)-1)*phase[n*y % period] for y in ys)
                expected = (e*cycles*phase[n*first % period] if n % cycles == 0 else 0)
                if n % (e*cycles) == 0:
                    expected -= e*cycles*phase[n*origin % period]
                assert (actual-expected) % prime == 0
                if n == 0:
                    assert actual == expected == 0
                    zero_modes += 1
                comparisons += 1
            for y in ys:
                assert (sum(phase[r*y*(period//e) % period] for r in range(e))
                        - e*int(y % e == 0)) % prime == 0
    return comparisons, zero_modes


if __name__ == "__main__":
    print("Reduced frequencies and rational congruences:", *check_short_quotients())
    print("Populated nonunit marker classes:", check_nonunit_marker())
    print("Hard projections, nonunit values, endpoint appearances:", *check_hard_projection())
    print("Sharp interval synthesis and nonzero grid biases:", *check_interval_spectrum())
    print("Centered progression harmonics and zero modes:", *check_centered_progressions())
