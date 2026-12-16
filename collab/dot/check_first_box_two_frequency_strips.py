"""Check exact collision, masks and exponents; not the analytic large sieve."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import gcd


def cyclic_mul(a, b, c):
    return [sum(a[t]*b[(j-t) % c] for t in range(c)) for j in range(c)]


def plus(a, b):
    return [x+y for x,y in zip(a,b)]


def exp_poly(k, w, c):
    out = [0]*c
    out[k % c] = w
    return out


def check():
    A, u, r, h = 17, 29, 37, 4
    c = u*r
    ss = [31, 37, 41, 43, 47]
    prime_freq = defaultdict(list)
    for m, s, t in product(range(1,h+1), ss, ss):
        if s != t:
            z = Fraction(m*(t-s),s*t)
            assert z.denominator == s*t
            prime_freq[z].append((m,s,t))
    assert len(prime_freq) == h*len(ss)*(len(ss)-1)
    assert max(map(len,prime_freq.values())) == 1

    indexed = [(s,a,a*pow(s,-1,c)%c, ((s+a)%5)-2)
               for s,a in product(ss,range(-h,h+1)) if a and c%s]
    assert len({nu for s,a,nu,w in indexed}) == len(indexed)
    fibers = defaultdict(Counter)
    for a,b in product(indexed,repeat=2):
        nu,mu = a[2],b[2]
        fibers[(nu-mu)%c][nu] += a[3]*b[3]
    # Polynomial coefficients in Z[X]/(X^c-1), avoiding floating point phases.
    # Identity checked for adaptive eta masks (including signs).
    clean = [(n+2, 3*n+1) for n in range(1,18)]
    assert len({(p-q)%c for p,q in clean}) == len(clean)
    M = 0
    incoming = Counter()
    for p,q in clean:
        dis = (p-q)%c
        mask = {(j+p*q)%c: (-1)**j for j in range(9)}
        direct, shear = [0]*c, [0]*c
        for a,b in product(indexed, repeat=2):
            nu,mu = a[2],b[2]
            if (nu-mu)%c in mask:
                e = A*(nu*p-mu*q)
                direct[e%c] += a[3]*b[3]*mask[(nu-mu)%c]
                M += 1
        for eta,w in mask.items():
            for nu,g in fibers[eta].items():
                e = A*(nu*dis+eta*q)
                shear[e%c] += g*w
        assert direct == shear
    # Orthogonality by exact residue test in v.
    parseval = sum(w*w for F in fibers.values() for w in F.values())*c
    exact = 0
    for eta,F in fibers.items():
        for (i,b),(j,d) in product(F.items(), repeat=2):
            exponent = [0]*c
            for v in range(c):
                exponent[(A*(i-j)*v)%c] += b*d
            if i == j:
                exact += exponent[0]
            else:
                g = gcd(A*(i-j), c)
                assert c//g > 1
                assert exponent == [g*b*d if t % g == 0 else 0 for t in range(c)]
    assert exact == parseval
    # Check local labels per fixed integer numerator + class; test slab on both axes.
    for e in (u,r):
        nu_by_e = Counter((a,nu%e) for s,a,nu,w in indexed)
        assert all(a0 for a0,res in nu_by_e)
        assert all(res for a0,res in nu_by_e)
        assert max(nu_by_e.values()) <= 1+(max(ss)-min(ss))//e
        count = Counter((nu-mu)%e for (_,_,nu,_),(_,_,mu,_) in product(indexed,repeat=2))
        assert max(count.values()) <= len(indexed)*2*h*(1+(max(ss)-min(ss))//e)
    for z,s,q in product((289950,290050),(299890,300185),(562400,562500)):
        h0 = z+s+q-1000000
        assert 2*z-s-h0 >= 127080
        assert 70000+Fraction(h0-s,2) <= -3725
        assert h0-83000+Fraction(h0-s,2) <= -3990
        assert Fraction(280000+2*h0-z-s,2) <= Fraction(-4765,2)
        assert 130000+h0-z <= -7215
        assert 140000+h0-s <= -7450
    print("input rational differences:",len(prime_freq),
          "Fourier labels:",len(indexed),"pairs:",len(clean),
          "masked hits:",M,"Parseval mass:",parseval,"and 8 corners")


if __name__ == "__main__":
    check()

