from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt


def divs(n):
    return [d for d in range(1, isqrt(n) + 1) if n % d == 0 for d in (
        (d,) if d * d == n else (d, n // d)
    )]


def factors(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = 1
    return out


def mobius(n):
    f = factors(n)
    return 0 if max(f.values(), default=1) > 1 else (-1) ** len(f)


def supported(n, q):
    b = 1
    for p in factors(q):
        while n % p == 0:
            b *= p
            n //= p
    return b


def lam(n):
    v = 1
    for p, e in factors(n).items():
        a, b = 0, 1
        for i in range(e):
            a, b = b, (p % 7 - 3) * b - a
        v *= b
    return v


def rcoeff(n, q, salt):
    d = supported(n, q)
    return ((d * salt + 7) % 11 - 5) * lam(n // d)


hc = 0
for q, A, th, nu in product((30, 42, 105, 330), (18, 24, 35, 44, 100, 143),
                              range(1, 25), range(1, 32)):
    B = supported(th, q)
    th0 = th // B
    out = 0
    for a in divs(gcd(A, th0)):
        aj = th0 // a
        c = sum(rcoeff(nu * aj // j**2, q, 3) for j in divs(gcd(nu, aj)))
        assert c == lam(aj) * rcoeff(nu, q, 3)
        out += mobius(a) * rcoeff(A * B // a, q, 1) * c
    assert out == rcoeff(A * th, q, 1) * rcoeff(nu, q, 3)
    hc += 1

nc = 0
for r, s, p, k in ((7, 11, 13, 10), (11, 13, 17, 42), (17, 19, 23, 6)):
    for t in (29, 31, 37, 41):
        L = r * s * p * t
        assert gcd(L, k) == 1
        for h, ell, dk in product(range(-20, 21), range(-26, 27), divs(k)):
            if not h or not ell or gcd(h, r*s) != 1 or not mobius(dk):
                continue
            assert abs(ell) < p*t
            q = L*dk
            th = h*p*t+ell*r*s
            assert th != 0 and gcd(th,r*s) == 1
            B = supported(abs(th),q)
            assert (B%p == 0) == (ell%p == 0)
            assert (B%t == 0) == (ell%t == 0)
            assert not (B%p == 0 and B%t == 0)
            P = p if B%p == 0 else t if B%t == 0 else 1
            assert supported(B,P*k) == B
            for A in (k, k*k, 1):
                assert gcd(A,L) == 1
                for a in divs(gcd(A,abs(th)//B)):
                    m = A*B//a
                    assert gcd(q,m) <= dk*P
                    assert F(q*q,gcd(q,m)*m) >= F(L*L,A*B*P)
            if P > 1:
                other = p*t//P
                n = th//B
                m = (B//P)*n - (ell//P)*r*s
                assert m == h*other and m and abs(m)%other == 0
            nc += 1

# Relative exponents below have denominator 128e6. The native mixed
# exponent has denominator 256e6, hence numerator relative+381952.
found = []
for T, V, H, marks in (
    (443100,214300,-1,(0,1)),
    (443100,285500,6000,(0,1)),
    (333700,0,-1,(0,1)),
    (405400,0,6000,(0,1)),
    (443100,0,6000,(1,)),
    (443100,320000,-1,(1,)),
):
    result = []
    for P in marks:
        mx = -10**9
        z = -10**9
        for a,b,c,pi,eta,s in product(*[(x-5,x+5) for x in
                                         (146161,147033,147325,499179,60769,147650)]):
            f = a+b+c-pi-eta+s
            h = s if H == -1 else H
            end = T-P*s
            knot = h+P*s
            assert end >= 0
            for g in (f-1000,f):
                assert not V or V <= g+2*s
                for v in (0,V or g+2*s):
                    z = max(z,v+T-g-5*s)
                    for x in (0,end,knot):
                        if not 0 <= x <= end:
                            continue
                        u = T-x
                        b = v-g-2*s
                        C = min(x-P*s,h+max(0,x-2*s))
                        E = (64*(5*s-1000000+b+C+max(0,v+x-4*s))
                             + 32*max(0,1000000+u+P*s-8*s)
                             + 14*max(0,1000000-b-x-5*s+P*s))
                        mx = max(mx,E)
        result.append((P,mx,z))
    found.append(result)
assert found == [
    [(0,-491584,-108016),(1,-7455140,-108016)],
    [(0,-443264,-36816),(1,-6447720,-36816)],
    [(0,-578496,-109235),(1,-7516090,-109235)],
    [(0,-466816,-37535),(1,-5805070,-37535)],
    [(1,-4598670,165)],
    [(1,-578140,-2316)],
]
assert [max(e for p,e,z in row)+381952 for row in found] == [
    -109632,-61312,-196544,-84864,-4216718,-196188
]
print(hc, nc, found)
