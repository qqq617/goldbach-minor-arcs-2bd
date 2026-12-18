#!/usr/bin/env python3
"""Finite checks of the enlarged projection, exact phase and dual selector."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt
from random import Random


def test_phase():
    rng = Random(517134)
    n = crossed = 0
    for _ in range(28000):
        p, r, pp, rr = rng.sample((7, 11, 13, 17, 19, 23, 29), 4)
        q, qp = p*r, pp*rr
        e, V, a, g = (rng.randrange(1, 19) for _ in range(4))
        w, A = rng.randrange(50, 400), rng.randrange(1, 2700)
        v = w+a*e*V*g
        Q4 = q*qp
        if gcd(A*e*V, Q4) != 1 or gcd(v,V*r*rr) != 1 or gcd(w,p*pp) != 1:
            continue
        y0 = A*pow(v,-1,V) % V if V > 1 else 0
        h,hp = rng.randrange(-25,26),rng.randrange(-25,26)
        if gcd(h,q) != 1 or gcd(hp,qp) != 1:
            continue
        eta = h*pow(q,-1,e) % e if e > 1 else 0
        etap = hp*pow(qp,-1,e) % e if e > 1 else 0
        assert (eta == etap) == ((h*qp-hp*q) % e == 0)
        if eta != etap:
            continue
        J = (h*qp-hp*q)//e
        assert J != 0 and gcd(J,Q4) == 1

        def local(t, p, r):
            br = A*pow(V*v,-1,r)-y0*pow(V,-1,r)
            bp = A*pow(V*w,-1,p)-y0*pow(V,-1,p)
            return -F(t*pow(e*p,-1,r)*br,r)-F(t*pow(e*r,-1,p)*bp,p)

        orig = local(h,p,r)-local(hp,pp,rr)-F(J*y0,V*Q4)
        ret = -F(A*J*pow(v*p*pp,-1,V*r*rr),V*r*rr)
        ret -= F(A*J*pow(V*r*rr*w,-1,p*pp),p*pp)
        assert (orig-ret).denominator == 1
        n += 1
        crossed += int(gcd(v,p*pp) > 1 or gcd(w,r*rr) > 1)
    assert crossed > 0
    return n, crossed


def prime(n):
    return n > 1 and all(n % t for t in range(2,isqrt(n)+1))


def root_of_order(Q):
    Fp = Q+1
    while not prime(Fp):
        Fp += Q
    primes = [d for d in range(2,Q+1) if Q % d == 0 and prime(d)]
    for g in range(2,Fp):
        z = pow(g,(Fp-1)//Q,Fp)
        if all(pow(z,Q//p,Fp) != 1 for p in primes):
            return Fp,z
    raise AssertionError(Q)


def test_complete():
    rng = Random(984)
    seen = [0,0]
    for V, p, r, pp, rr in ((2,3,5,7,11),(4,3,5,7,11),(3,2,5,7,11)):
        L1, L2 = V*r*rr, p*pp
        Q = L1*L2
        Fr, root = root_of_order(Q)
        powers = [pow(root,i,Fr) for i in range(Q)]
        vs = [(v,pow(v*L2,-1,L1)) for v in range(Q) if gcd(v,L1)==1]
        ws = [(w,pow(w*L1,-1,L2)) for w in range(L2) if gcd(w,L2)==1]
        us = [(v,pow(v,-1,Q)) for v in range(Q) if gcd(v,Q)==1]
        ae = next(n for n in range(8,30) if gcd(n,L2)==1)
        inv_aeV = pow(ae*V,-1,L2)
        for _ in range(12):
            k = rng.randrange(-2*Q,2*Q)
            A_J = rng.randrange(-Q,Q)
            matched = -k*ae*pow(r*rr,-1,L2) % L2
            ell = matched if _ % 2 == 0 else (matched+1) % L2
            lhs = 0
            for v, iv in vs:
                for w, iw in ws:
                    g = (v-w)*inv_aeV % L2
                    lhs += powers[(k*v+ell*g*L1-A_J*iv*L2-A_J*iw*L1)%Q]
            gate = (k*ae+ell*r*rr)%L2 == 0
            rhs = L2*sum(powers[(k*v-A_J*iv)%Q] for v,iv in us) if gate else 0
            assert (lhs-rhs) % Fr == 0
            seen[int(gate)] += 1
    return tuple(seen)


def test_corners():
    R=lambda x: F(x,1000000)
    vals=[]
    for ints in product((149950,150050),(259950,260050),(199815,200060),
                        (499950,500000),(62450,62500)):
        x,y,d,pi,eta=map(R,ints)
        a=R(18000)
        n=x+y
        c=n+d
        q=pi+eta
        f,h,z=c-q,c+q-1,pi-d
        # k_width/(D^3) > 1, k_width/Q4 < 1, J>D, T<D^2.
        assert z+d-n > 0 and z<n and h<d and (1-n-z)<2*d
        vals.append((q-1, n+2*q-2, eta-d,
                     f+eta+2*h-n-4*d,
                     f+eta+2*h+3*z/2-2*n-d,
                     a+eta+2*h+3*z/2-2*n-d,
                     a+eta+2*h+z/2-n-d,
                     a+eta+2*h+3*z/2-2*n+2*d))
    out=tuple(max(col) for col in zip(*vals))
    expected=tuple(F(x,2000000) for x in
                   (-875000,-929800,-274630,-1509230,-229740,-288815,-68740,911300))
    assert out==expected
    return len(vals),tuple(float(z) for z in out)


if __name__=="__main__":
    print("paired eta phase and crossed-nonunit cells:",test_phase())
    print("complete selector absent/present:",test_complete())
    print("closed frame:",test_corners())
