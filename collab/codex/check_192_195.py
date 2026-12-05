"""Exact finite checks for Farey cells, conductor projection, and divisor pairing."""

from collections import Counter
from fractions import Fraction
from functools import cache
from math import gcd, isqrt, lcm

from check_172_175 import factor, mobius, ramanujan
from check_176_178 import phi
from check_179_181 import divisors, truncated_weight


@cache
def units(q):
    return tuple(h for h in range(q) if gcd(h, q) == 1)


def neighbor_denominator(q, h, order, sign):
    residue = sign * pow(h, -1, q) if q > 1 else 0
    return order - (order - residue) % q


def check_farey():
    cells = collars = small_arcs = 0
    for size, cutoff in ((100, 4), (201, 6), (451, 9)):
        order = (size + cutoff - 1) // cutoff
        fractions = sorted(Fraction(h, q) for q in range(1, order+1) for h in units(q))
        total = Fraction(0)
        for i, center in enumerate(fractions):
            h, q = center.numerator, center.denominator
            prev = fractions[i-1] if i else fractions[-1]-1
            nxt = fractions[i+1] if i+1 < len(fractions) else fractions[0]+1
            for nbr, sign in ((prev, 1), (nxt, -1)):
                denominator = neighbor_denominator(q, h, order, sign)
                assert denominator == nbr.denominator
                edge = Fraction(h+nbr.numerator, q+nbr.denominator)
                width = abs(edge-center)
                assert width == Fraction(1, q*(q+denominator))
                assert Fraction(1, q*(order+q)) <= width <= Fraction(1, q*order)
                total += width
                if q <= cutoff:
                    outer = Fraction(cutoff, q*size)
                    assert 0 <= outer-width <= Fraction(3, order**2)
                    collars += 1
            cells += 1
        assert total == 1
        narrow = [x for x in fractions if x.denominator <= cutoff]
        for x, y in zip(narrow, narrow[1:] + [narrow[0]+1]):
            assert y-x > Fraction(cutoff, size)*(Fraction(1,x.denominator)+Fraction(1,y.denominator))
            small_arcs += 1
    return cells, collars, small_arcs


@cache
def field(q):
    # Both the additive q-th roots and all character values live in this field.
    order = lcm(q, phi(q))
    candidate = (300 // order + 1)*order + 1
    while factor(candidate) != {candidate: 1}:
        candidate += order
    primitive = next(g for g in range(2, candidate)
                     if all(pow(g, (candidate-1)//p, candidate) != 1
                            for p in factor(candidate-1)))
    return candidate, primitive


@cache
def characters(r, modulus, generator):
    residues = units(r)
    identity = 1 % r
    subgroup = {identity}
    tables = [{identity: 1}]
    roots = [pow(generator, j*((modulus-1)//len(residues)), modulus)
             for j in range(len(residues))]
    for elem in residues:
        if elem in subgroup:
            continue
        powers = [identity]
        last = elem
        while last not in subgroup:
            powers.append(last)
            last = last*elem % r
        extensions = []
        for table in tables:
            for value in roots:
                if pow(value, len(powers), modulus) != table[last]:
                    continue
                extensions.append({x*p % r: table[x]*pow(value, j, modulus) % modulus
                                   for x in subgroup for j, p in enumerate(powers)})
        subgroup = {x*p % r for x in subgroup for p in powers}
        tables = extensions
    assert len(tables) == len(residues) and all(len(t) == len(residues) for t in tables)
    return tables


def inducing_table(chi, q):
    for f in divisors(q):
        table = {u % f: z for u, z in chi.items()}
        if all(table[u % f] == z for u, z in chi.items()):
            return f, table
    raise AssertionError("no inducing character")


MODULI = (1, 4, 7, 8, 9, 10, 12, 15, 16, 18, 20, 24, 25, 27, 30)


def check_projection():
    point_checks = variances = 0
    for q in MODULI:
        modulus, gen = field(q)
        root = pow(gen, (modulus-1)//q, modulus)
        phase = [pow(root, j, modulus) for j in range(q)]
        coeff = [(-1)**j * (3*j*j-5*j+7) for j in range(q)]
        means = [0]*q
        principal = dual_energy = 0
        nonprincipal = {h: 0 for h in units(q)}
        for g in divisors(q):
            r = q//g
            group = units(r)
            norm = pow(len(group), -1, modulus)
            mean = sum(coeff[g*j % q] for j in group)*norm % modulus
            principal += mobius(r)*mean
            for j in group:
                means[g*j % q] = mean
            for chi in characters(r, modulus, gen):
                if all(v == 1 for v in chi.values()):
                    continue
                direct = sum(coeff[g*j % q]*chi[j] for j in group)
                inverse = sum(coeff[g*j % q]*pow(chi[j], -1, modulus) for j in group)
                gauss = sum(pow(chi[j], -1, modulus)*phase[g*j % q] for j in group)
                dual_energy += norm*direct*inverse
                for h in units(q):
                    nonprincipal[h] += direct*gauss*norm*chi[h % r]
        deviations = [sum((c-means[j])*phase[h*j % q] for j, c in enumerate(coeff)) % modulus
                      for h in range(q)]
        assert (sum(deviations[h]*deviations[-h % q] for h in range(q))-q*dual_energy) % modulus == 0
        variances += 1
        for h in units(q):
            full = sum(c*phase[h*j % q] for j, c in enumerate(coeff))
            assert (full-principal-nonprincipal[h]) % modulus == 0
            assert (nonprincipal[h]-deviations[h]) % modulus == 0
            point_checks += 1
    return point_checks, variances


def check_product_conductors():
    gauss_checks = gcd_checks = inverse_pairs = 0
    for q in MODULI[1:]:
        modulus, gen = field(q)
        root = pow(gen, (modulus-1)//q, modulus)
        phase = [pow(root, j, modulus) for j in range(q)]
        group = units(q)
        chars = characters(q, modulus, gen)
        ident = (1,)*len(group)
        for chi in chars:
            if all(chi[h]**2 % modulus == 1 for h in group):
                continue
            matches = sum(tuple(chi[h]*other[h] % modulus for h in group) == ident for other in chars)
            assert matches == 1
            inverse_pairs += matches
        for shift in (2, 30, 2*q):
            for f in divisors(q):
                c, d = q//f, gcd(q//f, shift)
                observed = [gcd(a*c-shift, q) for a in range(f)]
                assert observed == [d*gcd(a*(c//d)-shift//d, f) for a in range(f)]
                assert sum(observed) <= d*f*len(divisors(f))
                gcd_checks += 1
            assert sum(phase[-shift*h % q] for h in group) % modulus == ramanujan(q, shift) % modulus
            order = 2*q + q//3
            cutoff = order-q+q//2
            for sign in (-1, 1):
                numerators = [h for h in group if neighbor_denominator(q, h, order, sign) <= cutoff]
                interval = [x for x in range(order-q+1, cutoff+1) if gcd(x, q) == 1]
                assert set(numerators) == {sign*pow(x, -1, q) % q for x in interval}
                for chi in chars:
                    f, primitive = inducing_table(chi, q)
                    c = q//f
                    gauss = sum(pow(z, -1, modulus)*phase[c*a % q] for a, z in primitive.items())
                    mixed = sum(chi[h]*phase[-shift*h % q] for h in numerators)
                    expanded = 0
                    for a, z in primitive.items():
                        incomplete = sum(phase[sign*(a*c-shift)*pow(x, -1, q) % q] for x in interval)
                        expanded += pow(z, -1, modulus)*incomplete
                    assert gauss % modulus and (gauss*mixed-expanded) % modulus == 0
                    gauss_checks += 1
    assert inverse_pairs > 0
    return gauss_checks, gcd_checks, inverse_pairs


def check_lifts_and_gauss_sums():
    inductions = products = 0
    for q in MODULI:
        modulus, gen = field(q)
        root = pow(gen, (modulus-1)//q, modulus)
        group = units(q)
        full_tables = {tuple(t[h] for h in group) for t in characters(q, modulus, gen)}
        lifts = {}
        for r in divisors(q):
            lifts[r] = []
            for chi in characters(r, modulus, gen):
                f, primitive = inducing_table(chi, r)
                c = r//f
                small = sum(z*pow(root, a*(q//f), modulus) for a, z in primitive.items())
                large = sum(z*pow(root, h*(q//r), modulus) for h, z in chi.items())
                assert (large-mobius(c)*primitive.get(c % f, 0)*small) % modulus == 0
                lifts[r].append(tuple(chi[h % r] for h in group))
                inductions += 1
            assert len(set(lifts[r])) == phi(r)
        for left in lifts.values():
            for right in lifts.values():
                multiplicity = Counter(tuple(a*b % modulus for a, b in zip(x, y))
                                       for x in left for y in right)
                assert set(multiplicity) <= full_tables
                assert max(multiplicity.values()) <= min(len(left), len(right))
                products += sum(multiplicity.values())
    return inductions, products


def check_divisor_pairs():
    marked = repeated = hyperbolas = strict = 0
    window = (7, 11, 13, 17)
    for n in range(35, 4001):
        in_window = [w for w in window if n % w == 0]
        tags = []
        for w in in_window:
            h = n//w
            if w <= min((p for p in window if h % p == 0), default=n+1):
                tags.append(w)
                assert truncated_weight(n, 5) == truncated_weight(h, 5)
                assert (min(factor(n)) > 3) == (min(factor(h)) > 3)
                repeated += h % w == 0
        assert tags == in_window[:1]
        marked += len(tags)
        mu = mobius(n)
        if not mu:
            continue
        ps = factor(n)
        if len(ps) >= 2 and (mu == 1 or max(ps)**2 > n):
            assert truncated_weight(n, isqrt(n)) == 0
            hyperbolas += 1
        for d in {2, 13, isqrt(n), max(ps)}:
            left = -truncated_weight(n, d)
            complement = -truncated_weight(n, (n-1)//d)
            assert 2*int(mu == 1)*left == left-complement
            strict += n % d == 0
    f = Fraction
    assert 2*f(".4645")+f(".074")-f(".005") == f(".998")
    assert 6*f(".025")+7*f(".4645")+8*f(".074") == f("3.9935")
    assert 1-f(".073")-f(".463")+f(".0001") < f(".4645")
    assert marked and repeated and hyperbolas and strict
    return marked, repeated, hyperbolas, strict


if __name__ == "__main__":
    print("Farey cells, collar sides, disjoint small arcs:", *check_farey())
    print("GCD-class Fourier projections, Parseval identities:", *check_projection())
    print("Induced Gauss expansions, gcd sums, nonreal inverse pairs:", *check_product_conductors())
    print("Imprimitive Gauss sums, products of lifted characters:", *check_lifts_and_gauss_sums())
    print("Marked integers, repeated markers, hyperbola zeros, strict endpoints:", *check_divisor_pairs())
