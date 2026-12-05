"""Finite checks for two dilations, phase windows and the joint divisor estimate."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd, prod

from check_172_175 import factor, mobius
from check_176_178 import phi
from check_179_181 import divisors
from check_192_195 import characters, field, units
from check_200_203 import phase_table, prime_power_reflections


def check_integer_lines():
    support_pairs = lines = off_diagonal_hits = 0
    powers = []
    for i, j in product(range(-3, 4), repeat=2):
        h = max(0, -i, -j)
        powers.append((2**(i+h), 2**(j+h), 2**h, i == j == 0))
    for size in (24, 35, 48):
        for a in range(size + size % 2, 2*size + 1, 2):
            left = [n for n in range(1, a) if n % 2 and a <= 3*n <= 2*a and gcd(n, a) == 1]
            right = [m for m in range(1, 2*size) if m % 2 and size <= 3*m <= 4*size]
            for n, m in product(left, right):
                assert a < 2*(n+m) and n+m < 2*a
                support_pairs += 1
                for u, v, c, constant in powers:
                    hit = u*n + v*m == c*a
                    assert hit == (constant and n+m == a)
                    off_diagonal_hits += hit and not constant
                    lines += 1
    return support_pairs, lines, off_diagonal_hits


def check_reflected_forms():
    forms = other_shifts = 0
    left = {n: n % 7 - 2 for n in range(13, 28, 2)}
    right = {m: m % 5 - 2 for m in range(11, 44, 2)}
    triples = [(1, 1, 1), (2, 1, 1), (1, 4, 4), (1, 8, 2), (4, 4, 1),
               (3, 2, 1), (7, 1, 4), (2, 5, 3), (4, 1, 7), (3, 4, 5)]
    for q in (15, 21, 35, 55, 77, 91):
        modulus, gen = field(q)
        phase = phase_table(q, modulus, gen)
        group = units(q)
        primes = tuple(factor(q))
        f = {h: sum(w*phase[h*n % q] for n, w in left.items()) % modulus for h in group}
        g = {h: sum(w*phase[h*m % q] for m, w in right.items()) % modulus for h in group}
        for a in (32, 38, 46):
            reflections = prime_power_reflections(q, a)
            for u, v, c in triples:
                if gcd(u*v*c, q) != 1:
                    continue
                cu = u*pow(c, -1, q) % q
                cv = v*pow(c, -1, q) % q
                completed = 0
                for bits in product((0, 1), repeat=len(primes)):
                    t = prod(reflections[p] for p, bit in zip(primes, bits) if bit) % q
                    completed += (-1)**sum(bits) * sum(
                        f[cu*t*h % q]*g[cv*t*h % q]*phase[-a*h % q] for h in group)
                direct = main = 0
                for n, f_n in left.items():
                    for m, g_m in right.items():
                        b = u*n + v*m
                        sign = prod(int((b-c*a) % p == 0) - int((b+c*a) % p == 0)
                                    for p in primes)
                        direct += sign*f_n*g_m
                        main += int(b == c*a)*f_n*g_m
                        if sign:
                            assert (b*b-(c*a)**2) % q == 0
                assert (completed - q*direct) % modulus == 0
                other_shifts += direct != main
                forms += 1
    assert other_shifts
    return forms, other_shifts


def check_twisted_jacobi():
    terms = removed = 0
    left = {n: n % 5 - 2 for n in range(7, 33, 2)}
    right = {m: m % 7 - 3 for m in range(11, 47, 2)}
    for q in (77, 91):
        modulus, gen = field(q)
        phase = phase_table(q, modulus, gen)
        group, chars = units(q), characters(q, modulus, gen)
        primes = tuple(factor(q))
        embedded = []
        for p in primes:
            other = q//p
            local_unit = other*pow(other, -1, p)
            embedded.append(tuple((1+(x-1)*local_unit) % q for x in units(p)))
        allowed = [chi for chi in chars
                   if all(any(chi[h] not in (1, modulus-1) for h in row) for row in embedded)]

        def source_transform(weights, dilation, chi):
            return sum(pow(chi[h], -1, modulus)*sum(w*phase[h*dilation*n % q]
                       for n, w in weights.items()) for h in group)*pow(phi(q), -1, modulus) % modulus

        for u, v, c in ((1, 1, 1), (2, 1, 1), (1, 8, 4), (3, 4, 5)):
            cu, cv = u*pow(c, -1, q) % q, v*pow(c, -1, q) % q
            alpha = [source_transform(left, cu, chi) for chi in allowed]
            beta = [source_transform(right, cv, chi) for chi in allowed]
            for i, chi in enumerate(allowed):
                for j, eta in enumerate(allowed):
                    if any(chi[row[-1]]*eta[row[-1]] % modulus != modulus-1 for row in embedded):
                        continue
                    if any(all(chi[h]**2 % modulus == eta[h] for h in row) for row in embedded):
                        removed += 1
                        continue
                    a = 4
                    mixed = sum(chi[h]*eta[h]*phase[-a*h % q] for h in group)
                    direct = 2**len(primes)*alpha[i]*beta[j]*mixed*pow(q, -1, modulus)
                    left_mellin = sum(w*chi.get(n % q, 0) for n, w in left.items())
                    right_mellin = sum(w*eta.get(m % q, 0) for m, w in right.items())
                    jacobi = sum(pow(chi[x]*eta[(1-x) % q], -1, modulus)
                                 for x in group if gcd(1-x, q) == 1)
                    spectral = (2**len(primes)*left_mellin*right_mellin*jacobi*chi[cu]*eta[cv]
                                * pow(phi(q)**2*chi[a]*eta[a], -1, modulus))
                    assert (direct-spectral) % modulus == 0
                    terms += 1
    assert terms and removed
    return terms, removed


def check_phase_windows():
    kernels = values = parity_cosets = 0
    for m, t in ((2, 3), (3, 4), (5, 2), (7, 5), (8, 6)):
        coeff = Counter({0: 1})
        for _ in range(t):
            new = Counter()
            for degree, value in coeff.items():
                for v in range(m):
                    new[degree+v] += value
            coeff = new
        fourier = Counter()
        for i, ci in coeff.items():
            for j, cj in coeff.items():
                fourier[i-j] += ci*cj
        mass = Fraction(fourier[0], m**(2*t))
        assert Fraction(1, t*(m-1)+1) <= mass <= Fraction(1, m)
        assert sum(fourier.values()) == m**(2*t)
        assert max(fourier) == t*(m-1) == -min(fourier)
        p, gen = field(64)
        phase = phase_table(64, p, gen)
        for h in range(64):
            direct = sum(phase[h*v % 64] for v in range(m))*sum(phase[-h*v % 64] for v in range(m))
            expansion = sum(value*phase[h*degree % 64] for degree, value in fourier.items())
            assert (pow(direct, t, p)-expansion) % p == 0
            values += 1
        kernels += 1

    for r in (7, 11, 13, 17, 19, 31, 41, 73):
        modulus, gen = field(r)
        chars = characters(r, modulus, gen)
        d = next(n for n in divisors(r-1) if pow(2, n, r) == 1)
        assert 2**d >= r+1
        for sign in (1, modulus-1):
            counts = Counter(chi[2] for chi in chars if chi[r-1] == sign)
            assert len(counts) == d//gcd(2, d) and len(set(counts.values())) == 1
            parity_cosets += 1
    return kernels, values, parity_cosets


@cache
def log_vector(n):
    return Counter(factor(n))


def check_mobius_logs():
    identities = split_checks = 0
    for n in range(2, 821):
        coeff = Counter()
        short = {k: Counter() for k in (3, 7, 26)}
        long = {k: Counter() for k in short}
        for d in divisors(n):
            for p, exponent in log_vector(n//d).items():
                term = mobius(d)*exponent
                coeff[p] += term
                for k in short:
                    (short if d <= k else long)[k][p] += term
        target = {p: int(len(factor(n)) == 1) for p in factor(n)}
        assert all(coeff[p] == value for p, value in target.items())
        for k in short:
            for p in target:
                decomposition = sum(mobius(d)*(log_vector(n)[p]-log_vector(d)[p])
                                    for d in divisors(n) if d <= k)
                assert short[k][p] == decomposition
                assert short[k][p]+long[k][p] == target[p]
            split_checks += 1
        identities += 1
    return identities, split_checks


def check_poisson_sign():
    progression_checks = coprime_checks = excluded = 0
    for a in (90, 120, 154, 210, 360):
        for l1 in range(2, 17):
            for l2 in range(2, 19):
                if gcd(l1*l2, a) != 1 or gcd(l1, l2) != 1:
                    continue
                modulus, gen = field(l2)
                phase = phase_table(l2, modulus, gen)
                original = sum(1+(l1*x % 5) for x in range(1, a//l1 + 1)
                               if a <= 3*l1*x <= 2*a and (a-l1*x) % l2 == 0 and gcd(x, a) == 1)
                restored = 0
                for k in divisors(a):
                    target = a//k
                    weights = {x: 1+(k*l1*x % 5) for x in range(1, target//l1 + 1)
                               if target <= 3*l1*x <= 2*target}
                    value = sum(w for x, w in weights.items() if (target-l1*x) % l2 == 0)
                    residue = target*pow(l1, -1, l2) % l2
                    dual = sum(phase[h*residue % l2]*sum(w*phase[-h*x % l2] for x, w in weights.items())
                               for h in range(l2))
                    assert (dual-l2*value) % modulus == 0
                    restored += mobius(k)*value
                    progression_checks += 1
                    excluded += k > 1 and value > 0
                assert restored == original
                coprime_checks += 1
    assert excluded
    return progression_checks, coprime_checks, excluded


def check_exponents():
    count = 0
    for u in (Fraction(5175, 10000), Fraction(5186, 10000), Fraction(524, 1000)):
        for v in (Fraction(5081, 10000), Fraction(5103, 10000), Fraction(519, 1000)):
            total, largest = u+v, max(u, v)
            g = total-1
            common = 1-total+(total+g)/2
            first = common + Fraction(7, 20)*(g+total) + largest/4
            second = common + Fraction(3, 8)*(g+total) + (g+largest)/8
            assert first == (3+14*total+5*largest)/20
            assert second == (7*total+largest)/8
            assert (max(first, second) < 1) == (14*total+5*largest < 17 and 7*total+largest < 8)
            count += 1
    u, v = Fraction(5186, 10000), Fraction(5103, 10000)
    assert 14*(u+v)+5*u == Fraction(169976, 10000)
    assert 7*(u+v)+u == Fraction(77209, 10000)
    u, v = Fraction(524, 1000), Fraction(519, 1000)
    assert 14*(u+v)+5*u == Fraction(17222, 1000) > 17
    return count


if __name__ == "__main__":
    print("Support pairs, dilated lines, nonconstant diagonal hits:", *check_integer_lines())
    print("Two-sided reflected forms, nonempty alias differences:", *check_reflected_forms())
    print("Twisted primitive Jacobi terms, locally excluded terms:", *check_twisted_jacobi())
    print("Positive kernels, exact phase values, local parity cosets:", *check_phase_windows())
    print("von Mangoldt identities and cutoff checks:", *check_mobius_logs())
    print("Poisson phases, coprime sums, nontrivial divisor terms:", *check_poisson_sign())
    print("Two-exponent calculations:", check_exponents())
