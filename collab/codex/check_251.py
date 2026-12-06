"""Check the Liouville signs and Jacobi kernel in note 251 on finite data."""

from math import fsum, gcd, log

from check_243_246 import (
    A, L, LEFT_TAGS, MARKERS, PRIME_B, PRIME_P, central, central_interval,
    factor, left_column, right_columns,
)
from check_247_250 import Characters, close, column_pair, roots


def liouville(n):
    return (-1)**sum(factor(n).values())


def check_integer_weights():
    parents, _ = right_columns()
    left, right = {}, {}
    for p in PRIME_P:
        if A % p:
            for d, weight in left_column(p).items():
                n = p*d
                assert n not in left and gcd(n, A) == 1
                left[n] = p, d, weight
    for b in PRIME_B:
        if A % b:
            for g, weight in parents.items():
                m = b*g
                if central(m):
                    assert m not in right and gcd(m, A) == 1
                    right[m] = b, g, weight*log(b)/L

    weighted = []
    positive = negative = slices = 0
    for m, (b, g, signed) in right.items():
        n = A-m
        if n not in left:
            continue
        p, d, left_weight = left[n]
        assert p != b and liouville(n) == -1
        marker, = [e for e in MARKERS if g % e == 0]
        assert liouville(m) == MARKERS[marker] == (1 if signed > 0 else -1)
        positive += int(signed > 0)
        negative += int(signed < 0)
        weight = left_weight*abs(signed)
        weighted.append(weight*liouville(n)*liouville(m))
        close(-weighted[-1], left_weight*signed)

        a, = [tag for tag in LEFT_TAGS if d % tag == 0]
        for h in factor(g//marker):
            if not 35 < h <= 83:
                continue
            u = g//(marker*h)
            step_left, step_right = a*p, b*marker*h
            assert step_left*(d//a) + step_right*u == A
            assert gcd(step_left, step_right) == 1 and step_left*step_right > A
            lo, hi = central_interval(step_left)
            first = lo + (A*pow(step_left, -1, step_right)-lo) % step_right
            assert first == d//a and first <= hi < first+step_right
            slices += 1

    rows = []
    for p in PRIME_P:
        for b in PRIME_B:
            if p == b or gcd(p*b, A) != 1:
                continue
            _, _, _, f, g = column_pair(p, b, parents)
            rows.append(fsum(w*g.get(k, 0.) for k, w in f.items()))
    close(fsum(rows), -fsum(weighted))
    assert (positive, negative) == (13, 8) and slices >= len(weighted)
    return positive, negative, slices


def check_jacobi_kernel():
    entries = sums = witnesses = 0
    for prime, q in ((3, 9), (5, 25), (3, 27), (7, 49), (3, 81)):
        group = Characters(prime, q)
        phi, circle = group.order, roots(q)
        gauss = [sum(group.value(i, z)*circle[z] for z in group.indices) for i in range(phi)]
        jacobi = {}
        for i in range(phi):
            for j in range(phi):
                product_character = (i+j) % phi
                if i % prime and j % prime and product_character % prime:
                    jacobi[i, j] = sum(group.value(-i, z)*group.value(-j, 1-z)
                                       for z in range(q))
                else:
                    close(gauss[-i]*gauss[-j]*gauss[product_character], 0)
        for target in (2, 8, 10, 14):
            if gcd(q, target) != 1:
                continue
            kernel = {}
            for (i, j), value in jacobi.items():
                t = (i+j) % phi
                kernel[i, j] = gauss[-i]*gauss[-j]*gauss[t]*group.value(-t, -target)/phi**3
                close(kernel[i, j], (q/phi**3)*group.value(-t, target)*value)
                entries += 1
            x = target*pow(2, -1, q) % q
            other = next(y for y in group.indices if (x+y-target) % (q//prime))
            for y in (x, (x+q//prime) % q, other):
                terms = {(i, j): c*group.value(i, x)*group.value(j, y)
                         for (i, j), c in kernel.items()}
                z = x+y-target
                expected = (q*int(z % q == 0)-(q//prime)*int(z % (q//prime) == 0))/phi
                close(sum(terms.values()), expected)
                sums += 1
                if y == x:
                    without_diagonal = sum(c for (i, j), c in terms.items() if i != j)
                    assert abs(without_diagonal-1) <= phi*q**1.5/phi**3 + 1e-10
                    witnesses += 1
    return entries, sums, witnesses


if __name__ == "__main__":
    print("Positive hits, negative hits and verified one-candidate prime slices:",
          *check_integer_weights())
    print("Jacobi kernel identities, complete sums and diagonal witnesses:", *check_jacobi_kernel())
