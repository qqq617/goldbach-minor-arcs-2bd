"""Finite audit of the prime centered Fourier law, right-row labels, and exponent normalization."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def equivalent(lhs, rhs):
    # For prime p, deg <= p-1: Q[x]/Phi_p, with Phi_p=1+x+...+x^(p-1).
    return len({u-v for u, v in zip(lhs, rhs)}) == 1


def kl2(p, z, centered=False):
    a = [F(0)] * p
    if centered and not z:
        return a
    for v in range(1, p):
        a[(v + z * pow(v, -1, p)) % p] += 1
    if centered:
        a[0] -= F(1, p-1)
    return a


def fourier_law():
    count = 0
    for p in (3, 5, 7, 11, 13, 19):
        for c, omega in product(range(1, p), range(p)):
            lhs = [F(0)] * p
            for n in range(p):
                for x, a in enumerate(kl2(p, c*n % p, centered=True)):
                    lhs[(x+n*omega) % p] += a
            rhs = [F(0)] * p
            if omega:
                rhs[(-c * pow(omega, -1, p)) % p] += p
                rhs[0] += 1 + F(1, p-1)
            assert equivalent(lhs, rhs)
            count += 1
    return count


def shifted_law():
    count = 0
    def convol_conj(p, lhs, rhs, shift, target):
        for x, a in enumerate(lhs):
            for y, b in enumerate(rhs):
                target[(x-y+shift) % p] += a*b
    for p in (3, 5, 7, 11, 13):
        tables = [kl2(p, z) for z in range(p)]
        for c, delta, omega in product(range(1, p), range(p), range(p)):
            lhs = [F(0)] * p
            rhs = [F(0)] * p
            for n in range(p):
                convol_conj(p, tables[c*(n+delta) % p], tables[c*n % p], omega*n, lhs)
            for x in range(1, p):
                if (x+omega) % p:
                    m = c*pow(x, -1, p)-c*pow((x+omega) % p, -1, p)+delta*x
                    rhs[m % p] += p
            assert equivalent(lhs, rhs)
            count += 1
    return count


def overlap_geometry():
    count = 0
    for p,D in ((41,4), (67,5), (101,7), (151,8), (199,9)):
        assert 2*D*D < p
        for ratio in range(1,p):
            bins = [[] for _ in range(p)]
            for k,kp in product(range(D+1), repeat=2):
                bins[(k-ratio*kp)%p].append((k,kp))
            for points in bins:
                if len(points) > 1:
                    x0,y0 = points[0]
                    x1,y1 = points[1]
                    dx,dy = x1-x0,y1-y0
                    b = gcd(dx,dy)
                    dx,dy = dx//b,dy//b
                    assert (dx-ratio*dy)%p == 0
                    assert all(dx*(y-y0)==dy*(x-x0) for x,y in points)
                    assert (len(points)-1)*max(abs(dx),abs(dy)) <= D
                count += 1
    return count


def crt_fibres():
    count = 0
    for d,s,t in ((11,37,41), (13,43,47), (17,53,59), (19,61,67)):
        V = 4
        for y0,m,k in product(range(d), range(-V,V+1), range(-V,V+1)):
            y1,y2 = y0+d*m,y0+d*k
            x = next(x for x in range(y1 % (d*s),d*s*t,d*s) if x % (d*t) == y2 % (d*t))
            xi = (s*t)**2*y0 % d
            u,v = s*s*y0 % d,s*s*y2 % t
            assert xi * pow((s*t)**2, -1, d)%d == y0
            assert u * pow(s*s, -1, d)%d == y0
            assert (v*pow(s*s, -1, t)-y0)*pow(d, -1, t)%t == k%t
            assert x%d==y0 and x%s==y1%s and x%t==y2%t
            if gcd(x,d*s*t)==1:
                assert pow((s*t)**2*x,-1,d)==pow(xi,-1,d)
                assert pow((d*t)**2*x,-1,s)==pow((d*t)**2*y1,-1,s)
                assert pow((d*s)**2*x,-1,t)==pow(d*d*v,-1,t)
            count += 1
    return count


def corners():
    r = F(".303")
    box = list(product(map(F, (".28995",".29005")),
                       map(F, (".29989",".300185")),
                       map(F, (".5624",".5625"))))
    recs = []
    for z,sig,q in box:
        h = z+sig+q-1
        f = z+sig-q
        v = sig-h
        y = z+2*sig-r
        assert y>sig
        assert 2*v-sig <= F("-.00459")
        base = f+z/2+2*sig
        four  = base+(3*sig-2*sig-y)/4
        one   = base-sig/2-sig/4
        same  = base-sig+(2*sig-y)/2-v
        assert four == f+z/4+7*sig/4+r/4
        assert one == f+z/2+5*sig/4
        assert same == f+h+r/2
        only_n = base+(F(3,4)*sig-y/2)/2
        assert only_n == f+z/4+F(15,8)*sig+r/4
        recs.append((four,one,same,only_n))
    maxima = tuple(max(c) for c in zip(*recs))
    assert maxima == tuple(map(F,(".70142125",".54809125",".33197",".738944375")))
    return tuple(map(float, maxima))


if __name__ == "__main__":
    print(fourier_law(), "centered Fourier coefficients")
    print(shifted_law(), "shifted complete prime correlations")
    print(overlap_geometry(), "slope-intercept fibres")
    print(crt_fibres(), "short CRT fibres")
    print(corners(), "worst normalized exponents")
