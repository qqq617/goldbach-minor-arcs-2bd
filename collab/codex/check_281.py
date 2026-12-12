"""Centre, residue and scale checks in note 281."""
from itertools import product
from fractions import Fraction as Q
from math import gcd, lcm
from check_254 import mobius
from check_256 import divisors
from check_277 import at


def centre():
    count = nontrivial = signs = 0
    A, u = 30, 13*17
    for l, e, f in product(range(1, 20), range(1, 13), range(1, 13)):
        if gcd(l*e*f, A*u) != 1:
            continue
        q = l*e
        P = l*lcm(e, f)
        truth = sum(((i*u-A) % q == 0 and gcd(i, l*f) == 1)
                    for i in range(P))
        split = Q(0)
        for t in divisors(f):
            if gcd(t, q) != 1:
                continue
            split += Q(mobius(t)*P, t*q)
            nontrivial += t > 1
            for h in (-2, 1, 3):
                left = Q(A*h*pow(u*t, -1, q), q)
                right = Q(A*h, u*t*q) - Q(A*h*pow(l*e, -1, u*t), u*t)
                assert (left-right).denominator == 1
                signs += 1
        assert truth == split
        count += 1
    assert nontrivial
    return count, nontrivial, signs


def projection():
    projected = checked = allphases = 0
    A = 30
    ss, hs = (11, 13, 17, 19, 23), (-3, -1, 1, 2)
    for f, delta, t, e1, e2 in product(range(1, 9), (1, 2), (1, 3), (1, 7), (1, 11)):
        if gcd(e1, e2) > 1:
            continue
        u, d = 29*31, 37
        c, b, mod = u*e2, d*e1, delta*f*t
        vals = {}
        table = [0j]*mod
        for s in ss:
            if gcd(s, c) > 1:
                continue
            assert ((u-d*s) % mod == 0) == (s % mod == u*pow(d, -1, mod) % mod)
            for h in hs:
                val = at(c, A*f*h*pow(b*s, -1, c))
                vals[s, h] = val
                table[s % mod] += val
        chosen = abs(table[u*pow(d, -1, mod) % mod])**2
        allclasses = sum(abs(z)**2 for z in table)
        assert chosen <= allclasses + 1e-9
        projected += chosen < allclasses-1e-9
        expansion = 0j
        for (s, h), (r, j) in product(vals, repeat=2):
            if (s-r) % mod != 0:
                continue
            term = at(c, A*f*(h*r-j*s)*pow(b*s*r, -1, c))
            assert abs(term-vals[s, h]*vals[r, j].conjugate()) < 1e-9
            expansion += term
            allphases += 1
        assert abs(expansion-allclasses) < 1e-8
        checked += 1
    return checked, projected, allphases


def boxes():
    count = 0
    worst = [Q(-1)]*4
    for x, y, z, w in product((199, 201), (283, 316), (479, 481), (59, 61)):
        s, d, p, e = (Q(j, 1000) for j in (x, y, z, w))
        n = s+d
        m = 1-n
        f, h, b = n-p, p+2*e-m, d+e
        assert Q(1, 1000) <= f <= Q(38, 1000)
        assert Q(79, 1000) <= h <= Q(120, 1000)
        for g in (0, f):
            diag = 2*g+h-s
            off = Q(7, 64)*(1+f-g)+g+h+s/2-b
            assert off <= -1+Q(7, 64)+d+e+5*s/2
            worst = list(map(max, worst, [diag, off, e+(n+e)/2-m, Q(7, 32)*(h+s)-h]))
            count += 1
    assert worst[0] <= -Q(3, 1000) and worst[1] == -Q(89, 8000)
    assert worst[2] <= -Q(133, 1000) and worst[3] < -Q(17, 1000)
    return count, *(str(x) for x in worst)


if __name__ == "__main__":
    print("mixed periods", centre())
    print("summing all classes", projection())
    print("endpoints", boxes())
