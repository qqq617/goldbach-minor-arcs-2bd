#!/usr/bin/env python3
"""Check the finite unit-centering identities in the 47.18 row reduction."""
import cmath
from itertools import product
from math import gcd, pi
from fractions import Fraction as F


def ep(n,q):
    return cmath.exp(2j*pi*(n%q)/q)


def close(z,w):
    assert abs(z-w)<1e-7,(z,w)


def ram(n,q):
    return sum(ep(n*x,q) for x in range(q) if gcd(x,q)==1)


def check_ramanujan():
    n=0
    for p,q in ((5,7),(5,11),(7,11),(7,13)):
        r=p*q
        for d in range(-2*r,2*r+1):
            ans=1-p*(d%p==0)-q*(d%q==0)+r*(d%r==0)
            close(ram(d,r),ans)
            for x in (1,2,3,r-1):
                if gcd(x,r)==1:
                    close(ram(d*x,r),ans)
                    n+=1
    return n


def check_completion():
    n=0
    for p in (5,7,11,13,17,19):
        w=[((4*l+7*l*l)%19)/10 for l in range(p)]
        w[0]=0.0
        R=sum(w)
        W=[sum(v*ep(-k*l,p) for l,v in enumerate(w))
                                for k in range(p)]
        SS={(a,k):sum(ep(a*pow(l,-1,p)+k*l,p) for l in range(1,p))
                            for a,k in product(range(p),repeat=2)}
        for a in range(p):
            mean=ram(a,p)*R/(p-1)
            lhs=sum(w[l]*ep(a*pow(l,-1,p),p) for l in range(1,p))-mean
            if a==0:
                close(lhs,0)
            else:
                rhs=sum(W[k]*(SS[a,k]+SS[0,k]/(p-1)) for k in range(1,p))/p
                close(lhs,rhs)
            n+=1
    return n


def check_projection_and_gram():
    n=0
    for u,r in ((17,35),(19,55),(23,77)):
        A=2
        for l in (1,2,3,4,5,7):
            if gcd(l,u)!=1: continue
            xs=[]
            for g in range(1,5):
                if gcd(g,r)!=1 or gcd(u-l*g,r)!=1: continue
                xs.append(A*g*pow(u-l*g,-1,r)%r)
            assert len(xs)==len(set(xs))
            G=[sum(ep(omega*pow(u,-1,r)*x,r) for x in xs) for omega in range(r)]
            close(sum(abs(z)**2 for z in G),r*len(xs))
            B=[complex(((x+3)**2+3*l)%11, (x+3*l)%7) for x in range(r)]
            Bstar=[v if gcd(x,r)==1 else 0 for x,v in enumerate(B)]
            U=[sum(v*ep(-omega*pow(u,-1,r)*x,r) for x,v in enumerate(Bstar))/r
                   for omega in range(r)]
            close(sum(w*g for w,g in zip(U,G)),sum(B[x] for x in xs))
            close(sum(abs(w)**2 for w in U),sum(abs(v)**2 for v in Bstar)/r)
            n+=1
    return n


def check_reduced_pairs_and_corners():
    n=0
    Qs=[p*q*v*w for p,q in ((5,7),(5,11),(7,13))
        for v,w in ((31,37),(31,41),(37,41),(43,47))]
    for Q1,Q2 in product(Qs,repeat=2):
        g=gcd(Q1,Q2)
        for k1,k2 in product(range(-16,17),repeat=2):
            if gcd(k1,Q1)!=1 or gcd(k2,Q2)!=1: continue
            D=(k1*Q2-k2*Q1)//g
            assert (k1*Q2-k2*Q1)==g*D
            assert (Q2//g-D*pow(k1,-1,Q1//g))%(Q1//g)==0
            assert (k1*(Q2//g)-D)==k2*(Q1//g)
            n+=1
    mx=[-10**9,-10**9]
    ncorner=0
    for y,p,e,d,c in product((266975,267177),(498325,498527),
                            (61649,61851),(211499,215501),(0,1965)):
        q=p+e
        sig=q-d-c
        h=y+sig+q-1000000
        A=4*h-F(y,2)-2*(p-d)
        B=470000+2*h-2*sig-F(y,2)
        assert A==F(7*y,2)+6*p+8*e-2*d-4*c-4000000
        assert B==470000+F(3*y,2)+2*q-2000000
        mx=[max(mx[0],A),max(mx[1],B)]
        ncorner+=1
    assert tuple(mx)==(F(-3817,2),F(-16957,2)),mx
    return n,ncorner,tuple(map(str,mx))


if __name__=="__main__":
    print("scaled unit Ramanujan identities:",check_ramanujan())
    print("exact mean-zero completions:",check_completion())
    print("unit projections and full G Parseval:",check_projection_and_gram())
    print("reduced pairs and exact maxima in millionths:",check_reduced_pairs_and_corners())

