"""Finite checks for the reciprocal phases and character projections in 247–250."""

from collections import Counter
from functools import cache
from math import gcd, log, sqrt

from check_243_246 import (
    A, L, PRIME_B, PRIME_P, central, factor, left_column, phase, progression, right_columns,
)


@cache
def roots(modulus):
    return tuple(phase(k/modulus) for k in range(modulus))


def close(left, right):
    assert abs(left-right) < 2e-9*(1+abs(left)+abs(right)), (left, right)


class Characters:
    """Characters of an odd prime power, indexed by a discrete logarithm."""

    def __init__(self, prime, modulus):
        self.modulus = modulus
        self.order = modulus - modulus//prime
        divisors = factor(self.order)
        generator = next(g for g in range(2, modulus) if gcd(g, modulus) == 1
                         and all(pow(g, self.order//r, modulus) != 1 for r in divisors))
        self.indices = {pow(generator, j, modulus): j for j in range(self.order)}
        assert len(self.indices) == self.order
        self.values = roots(self.order)

    def value(self, character, number):
        index = self.indices.get(number % self.modulus)
        return 0j if index is None else self.values[(index*character) % self.order]


def column_pair(p, b, parents):
    g0, d0, n = progression(p, b)
    left, right = {}, {}
    candidates = left_column(p)
    for k in range(n):
        d, g = d0-b*k, g0+p*k
        if d in candidates:
            left[k] = candidates[d]
        if g in parents:
            right[k] = parents[g]*log(b)/L
    return g0, d0, n, left, right


def legendre(x, p):
    residue = pow(x % p, (p-1)//2, p)
    return -1 if residue == p-1 else residue


def check_rows(rows):
    prime = next(r for r in (3, 5, 7) if A % r)
    max_length = max(row[2] for row in rows.values())
    q = prime*prime
    while q//prime < max_length:
        q *= prime
    phi = q-q//prime
    for j in range(1-max_length, max_length):
        assert q*(j % q == 0)-(q//prime)*(j % (q//prime) == 0) == phi*(j == 0)

    mixed_rows, reciprocity, products = [], Counter(), 0
    for (p, b), (g0, d0, n, left, right) in rows.items():
        sign = (-1)**(((p-1)//2)*((b-1)//2))
        assert legendre(p, b)*legendre(b, p) == sign
        reciprocity[sign] += 1
        for i in left:
            for j in right:
                d, g = d0-b*i, g0+p*j
                assert p*d+b*g-A == p*b*(j-i)
                assert gcd(d*g, q) == 1 and abs(j-i) < q//prime
                products += 1
        if left and any(w > 0 for w in right.values()) and any(w < 0 for w in right.values()):
            mixed_rows.append((p, b))
    assert len(reciprocity) == 2 and (239, 197) in mixed_rows
    selected = [(239, 197)] + [pair for pair in mixed_rows if pair != (239, 197)][:3]
    checked = 0
    circle = roots(q)
    for p, b in selected:
        g0, d0, n, left, right = rows[p, b]
        ib, ip = pow(b, -1, q), pow(p, -1, q)
        total = 0j
        for v in range(q):
            if v % prime == 0:
                continue
            d_sum = sum(w*circle[v*ib*(d0-b*k) % q] for k, w in left.items())
            g_sum = sum(w*circle[v*ip*(g0+p*k) % q] for k, w in right.items())
            value = circle[-v*A*ib*ip % q]*d_sum*g_sum
            transform = (sum(w*circle[-v*k % q] for k, w in left.items())
                         * sum(w*circle[v*k % q] for k, w in right.items()))
            close(value, transform)
            total += value
            checked += 1
        close(total/phi, sum(w*right.get(k, 0) for k, w in left.items()))
    return q, products, checked, selected


def check_original_grid(rows):
    q = 64
    circle = roots(q)
    new_centers = 0
    for g0, d0, n, left, right in rows.values():
        nearest = {(2*n*v+q)//(2*q) for v in range(1, q, 2)}
        assert len(nearest) == q//2
        for h in nearest:
            old = any(min((h*t-n*u) % (n*t), (n*u-h*t) % (n*t)) <= 2*t
                      for t in range(1, 6) for u in range(t) if gcd(u, t) == 1)
            new_centers += int(not old)
        for column in (left, right):
            bins = Counter()
            for k, weight in column.items():
                bins[k % q] += weight
            power = sum(abs(sum(w*circle[v*k % q] for k, w in bins.items()))**2
                        for v in range(q))
            close(power, q*sum(w*w for w in bins.values()))
    assert new_centers
    return new_centers


def check_reciprocal_projections(parents, q):
    circle = roots(q)
    totals = Counter()
    direct = Counter()
    comparisons = 0
    for p in (173, 179, 239):
        for b in (173, 179, 197):
            if p == b:
                continue
            g0, d0, _ = progression(p, b)
            ib, ip = pow(b, -1, q), pow(p, -1, q)
            for quadratic in (False, True):
                def character(x, t):
                    return legendre(x, t) if quadratic else int(x % t != 0)
                ds = [(d, w*character(d, b)) for d, w in left_column(p).items()]
                gs = [(g, w*log(b)/L*character(g, p))
                      for g, w in parents.items() if central(b*g)]
                sampling = character(A, b)*character(A, p)/((b-1)*(p-1))
                reciprocal_sign = -1 if quadratic and p % 4 == b % 4 == 3 else 1
                for v in (1, 2, 4, q-1):
                    value = (sampling*character(p, b)*character(b, p)
                             * sum(w*circle[v*ib*(d-d0) % q] for d, w in ds)
                             * sum(w*circle[v*ip*(g-g0) % q] for g, w in gs))
                    separated = (sampling*reciprocal_sign*circle[-v*A*ip*ib % q]
                                 * sum(w*circle[v*ib*d % q] for d, w in ds)
                                 * sum(w*circle[v*ip*g % q] for g, w in gs))
                    close(value, separated)
                    direct[quadratic, v] += value
                    totals[quadratic, v] += separated
                    comparisons += 1
    for key in totals:
        close(direct[key], totals[key])
    return comparisons


def check_local_characters(rows, selected):
    comparisons, entries, nonzero_matches, genuine_complements = 0, 0, 0, 0
    for prime, q in ((3, 9), (3, 27), (3, 81)):
        assert gcd(A, q) == 1
        group = Characters(prime, q)
        phi, circle = group.order, roots(q)
        units = list(group.indices)
        gauss = [sum(group.value(j, w)*circle[w] for w in units) for j in range(phi)]
        for j in range(phi):
            close(abs(gauss[j]), sqrt(q) if j % prime else 0)
        powers = (-2, -1, 1, 2)
        edges = {(j, k) for j in range(phi) for k in range(phi)
                 if any((i*j-h*k) % phi == 0 for i in powers for h in powers)}
        degrees = Counter(j for j, k in edges)
        max_degree = max(degrees.values())
        assert {(k, j) for j, k in edges} == edges
        assert max_degree <= len(powers)*sum(gcd(abs(i), phi) for i in powers)
        for p, b in selected:
            g0, d0, n, left, right = rows[p, b]
            ds = [(d0-b*k, w) for k, w in left.items()]
            gs = [(g0+p*k, w) for k, w in right.items()]
            assert all(gcd(x, q) == 1 for x, _ in ds+gs)
            dsums = [sum(w*group.value(j, d) for d, w in ds) for j in range(phi)]
            gsums = [sum(w*group.value(j, g) for g, w in gs) for j in range(phi)]
            ib, ip = pow(b, -1, q), pow(p, -1, q)
            fourier = sum(circle[-v*A*ib*ip % q]
                          * sum(w*circle[v*ib*d % q] for d, w in ds)
                          * sum(w*circle[v*ip*g % q] for g, w in gs) for v in units)/phi
            expansion, matched, short_powers = 0j, 0j, 0j
            for j in range(phi):
                eligible = 0
                for k in range(phi):
                    t = (j+k) % phi
                    kernel = gauss[-j]*gauss[-k]*gauss[t]*group.value(-t, -A)/phi**3
                    active = bool((j % prime)*(k % prime)*(t % prime))
                    close(abs(kernel), q**1.5/phi**3 if active else 0)
                    eligible += active
                    value = kernel*group.value(j, p)*group.value(k, b)*dsums[j]*gsums[k]
                    expansion += value
                    if j == k:
                        matched += value
                    if (j, k) in edges:
                        short_powers += value
                    entries += 1
                assert eligible == (phi-2*(phi//prime) if j % prime else 0)
            close(expansion, fourier)
            bound = (q**1.5/phi**3 * sqrt(sum(abs(z)**2 for z in dsums))
                     * sqrt(sum(abs(z)**2 for z in gsums)))
            assert abs(matched) <= bound + 1e-10
            assert abs(short_powers) <= max_degree*bound + 1e-10
            nonzero_matches += abs(matched) > 1e-9
            genuine_complements += abs(expansion-short_powers) > 1e-9
            comparisons += 1
    assert nonzero_matches and genuine_complements
    return comparisons, entries


def check_sampled_projection(parents):
    p, b, prime, q = 239, 197, 3, 9
    local = Characters(prime, q)
    phi = local.order
    circle = roots(q)
    gauss = [sum(local.value(-j, u)*circle[u] for u in local.indices) for j in range(phi)]
    comparisons = 0
    for sampler, target, integers, samples in (
        (b, p, left_column(p), PRIME_P),
        (p, b, {g: w*log(b)/L for g, w in parents.items() if central(b*g)}, PRIME_B),
    ):
        group = Characters(sampler, sampler)
        projected = {}
        for j in range(phi):
            if j % prime == 0:
                continue
            family = {0, group.order//2, j}
            coefficients = {
                i: group.value(-i, A)*sum(w*group.value(i, x)*local.value(j, x)
                                         for x, w in integers.items())
                for i in family
            }
            def sampled(x):
                return sum(c*group.value(i, x) for i, c in coefficients.items())
            projected[j] = sampled(target)/group.order
            complete = sum(abs(sampled(x))**2 for x in group.indices)
            close(complete, group.order*sum(abs(c)**2 for c in coefficients.values()))
            multiplicities = Counter(x % sampler for x in samples if x != sampler)
            subset = sum(m*abs(sampled(x))**2 for x, m in multiplicities.items())
            assert subset <= max(multiplicities.values())*complete + 1e-8
            comparisons += 1
        energy = 0.
        inv = pow(sampler, -1, q)
        for v in local.indices:
            value = sum(gauss[j]*local.value(j, v*inv)*c for j, c in projected.items())/phi
            energy += abs(value)**2
        close(energy/phi, q/phi**2*sum(abs(c)**2 for c in projected.values()))
    return comparisons


if __name__ == "__main__":
    parents, _ = right_columns()
    rows = {(p, b): column_pair(p, b, parents) for p in PRIME_P for b in PRIME_B if p != b}
    q, products, frequencies, selected = check_rows(rows)
    print("Prime pairs, common modulus, pairs of positions, primitive phase checks:",
          len(rows), q, products, frequencies)
    print("Principal and quadratic products on the common grid:", check_reciprocal_projections(parents, q))
    print("New nearest frequency centers outside the model's old windows:", check_original_grid(rows))
    print("Complete character sums and checked matrix entries:", *check_local_characters(rows, selected))
    print("Sampled character families tested on both sides:", check_sampled_projection(parents))
