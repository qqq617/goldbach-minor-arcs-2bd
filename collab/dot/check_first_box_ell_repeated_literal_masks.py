#!/usr/bin/env python3
"""Exact arithmetic checks for literal masks on repeated-right energy."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd
def ds(j): return [k for k in range(1,j+1) if j%k==0]
def mob(n):
    p=2
    s=1
    while p*p<=n:
        if n%p==0:
            n//=p
            s=-s
            if n%p==0:return 0
        p+=1
    return -s if n>1 else s
def inv(a,n): return pow(a,-1,n)

def check():
    shift=conv=orbit=literal=0
    for d,p in ((5,4),(5,9),(7,6),(7,8),(7,12),(11,9)):
        j=d*p
        A=next(a for a in (3,13,17) if gcd(a,j)==1)
        r=next(a for a in (13,17,19) if gcd(a,j)==1)
        U=[(x%5+1 if gcd(x,j)==1 else 0) for x in range(j)]
        for delta in ds(p):
            e=p//delta
            K=(1,d,e,d*e)
            for v in range(j):
                active=(v%d!=0 and v%e!=0)
                assert sum(s for s,k in zip((1,-1,-1,1),K) if v%k==0)==active
                assert sum(mob(k) for k in ds(j) if v%k==0)==(gcd(v,j)==1)
                assert (active and gcd(v,j)==1)==(gcd(v,j)==1 and e>1)
                literal+=1
            H=[h for h in range(-5,6) if h%delta==0]
            Hhist=Counter(hp-h for h,hp in product(H,repeat=2))
            corr=[sum(U[x]*U[(x+a)%j] for x in range(j)) for a in range(j)]
            for k in ds(j):
                q=j//k
                lhs=sum(sum(U[(x+h+ell*q)%j] for h in H
                            for ell in range(k))**2 for x in range(j))
                rhs=k*sum(mult*corr[(a+w*q)%j] for a,mult in Hhist.items()
                                   for w in range(k))
                assert lhs==rhs
                conv+=1
                for h,lam,s in product(range(-6,7),range(-5,6),range(delta)):
                    z_s=s*j//delta
                    hist=Counter(((h-lam)*v-h*z_s)%j for v in range(0,j,k))
                    # The shifted complete geometric series: zero unless q|h-lam.
                    base=(-h*z_s)%j
                    step=k*gcd(h-lam,q)
                    expected=Counter({(base+t)%j:step//k for t in range(0,j,step)})
                    assert hist==expected
                    if (h-lam)%q==0: assert hist==Counter({base:q})
                    shist=Counter((-h*(ss*j//delta))%j for ss in range(delta))
                    assert (len(shist)==1)==(h%delta==0)
                    shift+=1
                for x,h in product(range(j),H):
                    if gcd(x,j)>1: continue
                    z=A*inv(r*x,j)%j
                    for z1 in range(1,j):
                        if gcd(z1,j)>1:continue
                        y=A*inv(r*z1,j)%j
                        D=A*(z-z1)-r*h*z*z1
                        # Uniqueness in ell modulo k, even at q=1.
                        n=sum((x+h+ell*q-y)%j==0 for ell in range(k))
                        assert n==(D%q==0)
                        if D==0 and h==0: assert z==z1 and y==x and n==1
                        orbit+=1
    for C,q in product(range(1,55),range(1,109)):
        # Endpoint-inclusive dyad and exact weights; no count of k repeats.
        a=[F(1,k) for k in range(1,2*C+1) if C<=q*k<=2*C]
        assert sum(a)<=2
    print("literal masks, shifted Fourier fibers, difference identities, level orbits:",
          literal,shift,conv,orbit)
if __name__=="__main__": check()
