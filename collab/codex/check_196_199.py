"""Exact checks for joint conductors, sieve centers, completed moduli and Ramanujan sums."""

from fractions import Fraction
from functools import cache
from math import gcd, prod

from check_172_175 import factor, mobius, ramanujan
from check_176_178 import phi
from check_179_181 import divisors
from check_192_195 import characters, field, inducing_table, units


def check_relation_masks():
    projections = twists = crt_checks = 0
    for q in (7, 8, 9, 12, 15, 18, 20, 24, 30, 35, 45):
        modulus, gen = field(q)
        group, chars = units(q), characters(q, modulus, gen)
        xi = max(chars, key=lambda t: inducing_table(t, q)[0])
        kernels = {d: [z for z in group if (z-1) % d == 0] for d in divisors(q)}
        phase = [pow(gen, j*((modulus-1)//q), modulus) for j in range(q)]
        for i, chi in enumerate(chars):
            for eta in chars:
                for u, v in ((1, 1), (1, -1), (2, -3)):
                    omega = {h: pow(chi[h], u, modulus)*pow(eta[h], v, modulus)
                             * pow(xi[h], -1, modulus) % modulus for h in group}
                    conductor = inducing_table(omega, q)[0]
                    for d, kernel in kernels.items():
                        mask = sum(omega[z] for z in kernel) % modulus
                        assert mask == len(kernel)*int(d % conductor == 0)
                        projections += 1
                    twists += conductor == 1 and any(x != 1 for x in xi.values())
                # Check both the additive phase and the reciprocal phase in the tensor product.
                for c in divisors(q):
                    r = q//c
                    if min(c, r) == 1 or gcd(c, r) != 1:
                        continue
                    a, j = (30 if i % 2 else 2), i
                    full = sum(chi[h]*eta[h]*phase[(-a*h+j*pow(h,-1,q)) % q] for h in group)
                    local = []
                    for t, other in ((c,r), (r,c)):
                        embedding = other*pow(other, -1, t)
                        value = 0
                        for x in units(t):
                            h = (1+(x-1)*embedding) % q
                            phase_index = embedding*(-a*x+j*pow(x,-1,t)) % q
                            value += chi[h]*eta[h]*phase[phase_index]
                        local.append(value)
                    assert (full-prod(local)) % modulus == 0
                    crt_checks += 1
    assert twists and crt_checks
    return projections, twists, crt_checks


def check_unit_averages():
    averages = local_zeros = local_nonzeros = 0
    for q in (4, 7, 8, 9, 12, 16, 18, 20, 24, 25, 27, 30, 32, 45):
        modulus, gen = field(q)
        phase = [pow(gen, j*((modulus-1)//q), modulus) for j in range(q)]
        for a in range(0, 2*q+1, 2):
            for d in divisors(q):
                c = q//d
                for h in units(d):
                    lifts = [x for x in units(q) if x % d == h]
                    assert len(lifts)*phi(d) == phi(q)
                    original = sum(phase[-a*x % q] for x in lifts)
                    detected = 0
                    for j in divisors(c):
                        v = c//j
                        if gcd(j, d) != 1 or a % v:
                            continue
                        k = (-h*pow(d, -1, j)) % j
                        detected += mobius(j)*v*phase[-a*(h+d*k) % q]
                    assert (original-detected) % modulus == 0
                    averages += 1
            roots = factor(q)
            if len(roots) == 1:
                p, nu = next(iter(roots.items()))
                for chi in characters(q, modulus, gen):
                    f = inducing_table(chi, q)[0]
                    j = factor(f).get(p, 0)
                    if j:
                        nonzero = a % (p**(nu-j)) == 0 and a % (p**(nu-j+1)) != 0
                    else:
                        nonzero = a % (p**(nu-1)) == 0
                    gauss = sum(z*phase[-a*x % q] for x, z in chi.items()) % modulus
                    assert bool(gauss) == nonzero
                    local_zeros += not nonzero
                    local_nonzeros += nonzero
    return averages, local_zeros, local_nonzeros


def check_jacobi():
    products = 0
    for p in (5, 7, 11, 13, 17, 19):
        modulus, gen = field(p)
        units_p = units(p)
        chars = [t for t in characters(p, modulus, gen) if any(x != 1 for x in t.values())]
        phase = [pow(gen, j*((modulus-1)//p), modulus) for j in range(p)]
        for chi in chars:
            for eta in chars:
                omega = {x: chi[x]*eta[x] % modulus for x in units_p}
                if all(z == 1 for z in omega.values()):
                    continue
                gauss_left = sum(pow(chi[x], -1, modulus)*phase[x] for x in units_p)
                gauss_right = sum(pow(eta[x], -1, modulus)*phase[x] for x in units_p)
                jacobi = sum(pow(chi[x]*eta[(1-x) % p], -1, modulus) for x in units_p if x != 1)
                for a in (2, 4):
                    mixed = sum(z*phase[-a*x % p] for x, z in omega.items())
                    assert (gauss_left*gauss_right*mixed - p*pow(omega[a],-1,modulus)*jacobi) % modulus == 0
                    products += 1
    return products


@cache
def bump(ratio):
    if 1 < ratio < 2:
        return (ratio-1)**2 * (2-ratio)**2
    return Fraction(0)


def check_divisor_kernel():
    shifts = cross_cancellations = 0
    for size, scale in ((36, 8), (50, 13), (96, 25)):
        limit = max(2*scale, size//scale+1)
        normal = sum(bump(Fraction(d, scale)) for d in range(1, limit+1))
        assert normal > 0
        diagonal = sum(Fraction(phi(q), d)*bump(Fraction(d, scale))
                       for d in range(1, 2*scale+1) for q in divisors(d))
        assert diagonal == normal
        for z in range(-size, size+1):
            pieces = [Fraction(0), Fraction(0)]
            original = Fraction(0)
            for d in range(1, limit+1):
                weight = bump(Fraction(d,scale)) - bump(Fraction(abs(z),d*scale))
                if z % d == 0:
                    original += weight
                for q in divisors(d):
                    pieces[q*scale > size] += weight*ramanujan(q,z)/d
            assert sum(pieces) == original == normal*int(z == 0)
            cross_cancellations += z != 0 and bool(pieces[0])
            shifts += 1
    assert cross_cancellations
    return shifts, cross_cancellations


def check_sieve_centers():
    convolutions = factorizations = cross_terms = 0
    for y in (3, 5, 7):
        for bound in (35, 63, 95):
            smooth_sum = rough_sum = Fraction(0)
            for b in range(1, bound+1):
                if all(p <= y for p in factor(b)):
                    smooth_sum += sum(Fraction(mobius(n), b*n) for n in range(1,bound//b+1))
                if all(p > y for p in factor(b)):
                    rough_sum += Fraction(mobius(b), b)
                conv = sum(mobius(b//d) for d in divisors(b) if all(p <= y for p in factor(d)))
                assert conv == mobius(b)*int(all(p > y for p in factor(b)))
                convolutions += 1
            assert rough_sum == smooth_sum

            small = [j for j in range(1, 106) if mobius(j) and all(p <= y for p in factor(j))
                     and len(factor(j)) <= 2]
            rough = [d for d in range(1,bound+1) if mobius(d) and all(p > y for p in factor(d))]
            a = 11
            for banned in (2, 6, 30, 154):
                full = separated = Fraction(0)
                for j in small:
                    for d in rough:
                        if gcd(a*j*d, banned) != 1:
                            continue
                        term = Fraction(mobius(j)*mobius(d), phi(a*j*d))
                        full += term
                        if d % a:
                            separated += term
                        else:
                            cross_terms += 1
                expected = (Fraction(int(gcd(a,banned) == 1), phi(a))
                            * sum(Fraction(mobius(j), phi(j)) for j in small if gcd(j,banned) == 1)
                            * sum(Fraction(mobius(d), phi(d)) for d in rough if gcd(d,a*banned) == 1))
                assert separated == expected
                actual_cross = sum(Fraction(mobius(j)*mobius(d), phi(a*j*d))
                                   for j in small for d in rough if d % a == 0 and gcd(a*j*d,banned) == 1)
                assert full-expected == actual_cross
                factorizations += 1
    assert cross_terms
    return convolutions, factorizations, cross_terms


def check_shifted_coefficients():
    by_modulus = moments = 0
    left = {n: (n % 7)-3 for n in range(14, 71) if n % 2}
    right = {m: (m % 5)-2 for m in range(16, 83) if m % 2}
    correlations = [0]*(max(left)+max(right)+1)
    envelope = [0]*len(correlations)
    for n, f in left.items():
        for m, g in right.items():
            correlations[n+m] += f*g
            envelope[n+m] += abs(f*g)
    for shift in (42, 68, 72, 90, 110):
        for q in range(1, 97):
            completed = sum(r*ramanujan(q, b-shift) for b, r in enumerate(correlations))
            reflected = sum(d*mobius(q//d)*sum(correlations[shift % d::d]) for d in divisors(q))
            assert reflected == completed
            bound = max(envelope)*sum(d*(1+(len(correlations)-1)//d) for d in divisors(q))
            assert abs(completed) <= bound
            by_modulus += 1
    for x in (50, 72, 125):
        for z in (Fraction(1,8), Fraction(2)):
            weights = {n: len(divisors(n))*z**len(factor(n)) for n in range(1, x+1)}
            for p in (2, 3, 5, 7, 11):
                measured = sum(value*factor(n).get(p,0) for n, value in weights.items())
                exact = relaxed = Fraction(0)
                exponent, prime_power = 1, p
                while prime_power <= x:
                    local = exponent*(exponent+1)*z
                    exact += local*sum(weights[m] for m in range(1,x//prime_power+1) if m % p)
                    relaxed += local*sum(weights[m] for m in range(1,x//prime_power+1))
                    exponent += 1
                    prime_power *= p
                assert exact == measured <= relaxed
                moments += 1
    return by_modulus, moments


if __name__ == "__main__":
    print("Power projections, nontrivial references attained, CRT matrix entries:", *check_relation_masks())
    print("Unit averages, vanishing and nonvanishing local factors:", *check_unit_averages())
    print("Oriented full-conductor Jacobi identities:", check_jacobi())
    print("Divisor identities, nonzero cancellations between modulus ranges:", *check_divisor_kernel())
    print("Smooth convolution identities, separate centers, shared-prime terms:", *check_sieve_centers())
    print("Complete shifted Ramanujan coefficients, reflected divisor moments:", *check_shifted_coefficients())
