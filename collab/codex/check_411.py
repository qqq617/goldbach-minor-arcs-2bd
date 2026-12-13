"""Exact interval integration and autocorrelation checks for 411."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import gcd

from check_296 import run_lean


def hat(x):
    return max(0, 1-abs(1-x))


def check_group(A, r, c, d, labels, S, X, E, a, shift):
    mesh = Q(c, S*X)
    jumps = defaultdict(Q)
    knots = {Q(0)}
    rows = []

    def density(b):
        return sum(Q(S, s)*hat(b*S/s) for s in labels)

    for s in labels:
        knots.update((Q(s, S), Q(2*s, S)))
        for y in range(1, 2*X):
            l, rem = divmod(d*s*y+A*r, c)
            if rem:
                continue
            x = Q(c, X)*hat(Q(y, X))
            pos = Q(s*y, S*X)
            b = (shift*((s-labels[0])//r)) % a
            js = tuple(b+a*j for j in range(E))
            rows.append((s, y, l, x, pos, js))
            for j in js:
                left = pos+j*mesh
                jumps[left] += x/(E*mesh)
                jumps[left+mesh] -= x/(E*mesh)
    knots.update(jumps)
    knots = sorted(knots)
    height = mass = mixed = main = sq = norm = base = Q()
    for l, h in zip(knots, knots[1:]):
        height += jumps[l]
        v, w = density(l), density(h)
        mass += (h-l)*height
        mixed += (h-l)*height*(v+w)/2
        base += (h-l)*(v+w)/2
        main += (h-l)*(v*v+v*w+w*w)/3
        sq += (h-l)*height**2
        v, w = height-v, height-w
        norm += (h-l)*(v*v+v*w+w*w)/3
    assert height+jumps[knots[-1]] == 0
    assert base == len(labels) and mass == sum(row[3] for row in rows)
    assert (mass-base)**2 <= (knots[-1]-knots[0])*norm
    assert norm == sq-2*mixed+main
    lip = sum(Q(S, s)**2 for s in labels)
    point = sum(x*density(pos) for s, y, l, x, pos, js in rows)
    assert abs(mixed-point) <= mass*lip*mesh*(a*E)
    full = pospart = zero = Q()
    nonzero = wrong = 0
    for row1, row2 in product(rows, repeat=2):
        s, y1, l1, x, pos, js = row1
        t, y2, l2, z, pos2, ks = row2
        k, rem = divmod(s*y1-t*y2, c)
        assert rem == 0 and pos-pos2 == k*mesh and l1-l2 == k*d
        assert s*y1*l2-t*y2*l1 == A*r*k
        gamma = Q(sum(j+k in ks for j in js), E*E)
        assert gamma <= Q(1, E)
        delta = k+js[0]-ks[0]
        formula = Q(max(0, E-abs(delta//a)), E*E) if delta % a == 0 else Q()
        assert gamma == formula
        assert (delta - (k+shift*((s-t)//r))) % a == 0
        if gamma != Q(sum(j-k in ks for j in js), E*E):
            wrong += 1
        weight = x*z*gamma/mesh
        full += weight
        if k > 0:
            pospart += weight
            nonzero += int(gamma != 0)
        if k == 0:
            zero += weight
    assert sq == full == 2*pospart+zero
    return len(rows), len(rows)**2, nonzero, wrong


def finite():
    groups = rows = pairs = nonzero = wrong = 0
    for A, (r, c0, d0), (u, v), (a, shift) in product(
            (6, 14, 24), ((1, 2, 3), (2, 3, 1), (3, 1, 2), (4, 3, 1)),
            ((5, 7), (7, 5)), ((1, 0), (2, 0), (3, 1), (5, -2))):
        c, d = v*c0, u*d0
        labels = [s for s in (11, 13, 17, 19, 23, 29, 31)
                  if (s*d0-c0) % r == 0 and gcd(A*c, s) == 1]
        assert labels and gcd(c, d) == 1
        out = check_group(A, r, c, d, labels, 19, 8, 4, a, shift)
        groups += 1
        rows += out[0]
        pairs += out[1]
        nonzero += out[2]
        wrong += out[3]
    assert nonzero and wrong
    print("integral checks:", groups, "hits:", rows, "ordered pairs:", pairs,
          "positive collisions:", nonzero, "wrong with the opposite sign:", wrong)
    bounds = []
    for x, y, z, p, e, b in product((22999, 23001), (22999, 23001), (22999, 23001),
                                    (49999, 50000), (6249, 6250), (0, 600)):
        if x <= y <= z:
            f = 100000-y-z-p-b
            h = 2*(p+e)+f-100000
            bounds.append(2300+60+f+h-x)
    assert max(bounds) <= -133
    print("scale corners:", len(bounds), "maximum:", max(bounds)/100000)


if __name__ == "__main__":
    finite()
    run_lean(411, "ShortHitTranslate")
