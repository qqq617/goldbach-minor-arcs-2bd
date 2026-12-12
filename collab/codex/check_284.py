"""Note 284. Exact window vertices, CRT phases and a finite signed model."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd

from check_254 import mobius, phi
from check_256 import divisors


def vertices(low, high):
    # Closure of low <= x <= y <= z <= high, .799 <= x+y+z <= .801
    faces = [(1, 0, 0, low), (1, -1, 0, 0), (0, 1, -1, 0),
             (0, 0, 1, high), (1, 1, 1, Q(799, 1000)), (1, 1, 1, Q(801, 1000))]

    def det(a, b, c):
        return (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0])
                + a[2]*(b[0]*c[1]-b[1]*c[0]))

    points = set()
    for active in combinations(faces, 3):
        c = list(zip(*active))
        d = det(*c[:3])
        if d == 0:
            continue
        x, y, z = [Q(det(*[c[3] if i == j else c[i] for i in range(3)]), d)
                   for j in range(3)]
        if low <= x <= y <= z <= high and Q(799, 1000) <= x+y+z <= Q(801, 1000):
            points.add((x, y, z))
    return sorted(points)


def exponents():
    th = Q(7, 64)
    results = []
    for lo, hi in [(Q(4, 15)-Q(1, 1000), Q(4, 15)+Q(1, 1000)),
                   (Q(134, 1000), Q(283, 1000))]:
        pts = vertices(lo, hi)
        assert (Q(267, 1000),)*3 in pts
        costs = []
        for (x, y, z), p, e in product(pts, (479, 481), (59, 61)):
            p, e = Q(p, 1000), Q(e, 1000)
            a, n = 1-x-y-z, x+y
            m, f, h = a+z, n-p, p+2*e-(a+z)
            assert 199 <= 1000*a <= 201 and 516 <= 1000*n <= 534
            assert 35 <= 1000*f <= 55 and 113 <= 1000*h <= 137
            assert x/3 <= x-h <= 3*x/5 and (x+h)*2*th < h and f+h < x
            assert 1000*(2*f+h-x) <= -6
            assert 1000*(e+(n+e)/2-m) <= Q(-215, 2)
            assert 1000*(f+2*h-n-e) <= -246
            same = th+f+h/2-x
            assert same <= Q(-18125, 1000000)
            main = f+h+x/2-y-e
            assert main == -1+e+n+3*x/2
            ps = ((1+f)/2-2*x)/2
            extra = (x/4+(1-2*th)*(f-h))/2
            costs.append((main, main+ps, main+extra, main+extra+ps))
        worst = tuple(map(max, zip(*costs)))
        assert worst == tuple(Q(w, 8000) for w in (-36, -62, -19, -45))
        results.append((len(pts), len(costs), tuple(map(str, worst))))
    return results


def crt():
    total = shared = negative = 0
    for c0, (d, s), e1, e2 in product((11*13, 13*17, 19*23, 23*29),
                                     ((17, 19), (17, 11), (29, 13), (19, 11)),
                                     range(1, 11), range(1, 11)):
        if gcd(c0, d*s) > 1:
            continue
        delta = gcd(e1, e2)
        r1, r2 = e1//delta, e2//delta
        for step in divisors(abs(c0-d*s)):
            if step % delta:
                continue
            f, l = (c0-d*s)//step, step//delta
            i = pow(d*s*r1, -1, c0*r2)
            for A in (30, 42, 70, 210):
                if gcd(e1*e2, A) != 1:
                    continue
                a = A*(1+l*delta*f*r1*i)
                assert a % c0 == 0
                u, mod = a//c0, l*delta*r1*r2
                assert (u*c0-A) % (l*e1) == (u*d*s-A) % (l*e2) == 0
                for t in divisors(gcd(l, A)):
                    assert u % t == 0
                    assert (s-c0*pow(d, -1, delta*abs(f)*t)) % (delta*abs(f)*t) == 0
                for h in (-5, 1, 4):
                    phase = Q(A*h, c0*mod)+Q(A*f*h*i, c0*r2)
                    assert (phase-Q(h*u, mod)).denominator == 1
                    total += 1
                    negative += f < 0
                    shared += gcd(l, A) > 1
    assert shared and negative
    return total, shared, negative


def periods():
    # Enumerate the centred product over a full period, even when l and e share primes.
    A = 30
    count = collision = killed = 0
    for l, e1, e2, u1, u2 in product((1, 7, 11, 13, 17), (1, 7, 11, 49),
                                   (1, 7, 11, 49), (13, 17, 31), (17, 19, 31)):
        q1, q2 = l*e1, l*e2
        j = gcd(q1, q2)
        L = q1*q2//j
        f1, f2 = phi(q1), phi(q2)
        num = 0
        for m in range(L):
            x, y = m*u1, m*u2
            num += (f1*((x-A) % q1 == 0)-(gcd(x, q1) == 1))*(
                f2*((y-A) % q2 == 0)-(gcd(y, q2) == 1))
        want = int(gcd(u1*u2, l) == 1)*(int((u1-u2) % j == 0)-Q(1, phi(j)))
        assert Q(num, f1*f2) == want
        count += 1
        collision += gcd(l, e1*e2) > 1
        killed += gcd(u1*u2, l) > 1
    assert collision and killed
    return count, collision, killed


def signed():
    # Small integers test the bookkeeping only. No asymptotic sizes are imposed.
    rows = pos = neg = zeros = 0
    for A, a, ps, b in product(range(40000, 40028, 2), (3, 5, 7),
                               combinations((7, 11, 13, 17, 19, 23), 3), range(5, 20)):
        s, d, p3 = ps
        m = a*p3
        n = m*s*d
        if n >= A or gcd(A, n*b) != 1:
            continue
        target = sum(mobius(e) for e in divisors(A-n)
                     if 3 <= e <= 15 and (A-n)//e % b == 0)
        error = centre = 0
        for e in range(3, 16):
            if gcd(e, A) > 1:
                continue
            baseline = Q(int(gcd(n, b*e) == 1), phi(b*e))
            truth = int((n-A) % (b*e) == 0)
            error += mobius(e)*(truth-baseline)
            centre += mobius(e)*baseline
            pos += truth and mobius(e) == 1
            neg += truth and mobius(e) == -1
            zeros += truth and mobius(e) == 0
        assert target == centre+error
        rows += 1
    assert pos and neg and zeros
    return rows, pos, neg, zeros


if __name__ == "__main__":
    print("vertices, endpoint combinations and four bounds", exponents())
    print("CRT phases, (l,A)>1 and f<0", crt())
    print("periods, shared primes, killed columns", periods())
    print("finite rows and signed labels +,-,0", signed())
