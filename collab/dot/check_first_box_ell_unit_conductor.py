#!/usr/bin/env python3
"""Exact orbit/CRT and parameter checks for the genuine unit conductor split."""
from fractions import Fraction as F
from itertools import product
from math import gcd

def inv(a,m): return pow(a,-1,m) if m>1 else 0
def divs(n): return [i for i in range(1,n+1) if n%i==0]
def U(n): return [i for i in range(n) if gcd(i,n)==1]
def mobius(n):
    p=2
    ans=1
    while p*p<=n:
        if n%p==0:
            n//=p
            ans=-ans
            if n%p==0: return 0
        p+=1
    return -ans if n>1 else ans

def ram(n,b): return sum(d*mobius(n//d) for d in divs(gcd(n,b)))

def exponent():
    box=[(".28995",".29005"),(".29989",".300185"),(".5624",".5625")]
    corners=list(product(*(list(map(F,I)) for I in box)))
    expr=(
        lambda z,s,q:z+7*s/2+q-2,
        lambda z,s,q:z+s/2+q-1-F(".0027"),
        lambda z,s,q:z+s/2+q-1+(-z+2*s+q-1)/2,
        lambda z,s,q:s-q+F(".10"),
    )
    out=[max(f(*c) for c in corners) for f in expr]
    assert out==list(map(F,("-.0968025","-.0000575","-.0609475","-.162215")))
    print("exact exponents:",*[float(x) for x in out])

def finite():
    gauss=principal=lifts=norm=0
    for p,e in product((2,3,5,7),range(1,4)):
        n=p**e
        for x in U(n):
            assert ram(n,x)==(-1 if e==1 else 0)
            principal+=1
            for a in range(1,e):
                mod=p**a
                orbit=n//mod
                for v in U(mod):
                    hs={(x*(v+mod*k)-x*v)%n for k in range(orbit)}
                    assert hs=={mod*k for k in range(orbit)}
                    gauss+=1
    for d,p in product((5,7,11), (4,6,8,9,10,12,15,18,20,24,30,36,42,49)):
        if gcd(d,p)>1: continue
        j=d*p
        for m in divs(p):
            f=p//m
            if not (mobius(m) and gcd(m,f)==1): continue
            q=j//m
            assert len(U(j))==len(U(m))*len(U(q))
            for C in (-29,-13,-1,0,1,13,29):
                # Average of Ramanujan weights on any unit x: exact mu(m)
                # in the first index, leaving c_m(C).
                assert all(ram(m,x)==mobius(m) for x in U(m))
                assert sum(ram(d,x)*ram(d,C) for x in U(d))==-len(U(d))*ram(d,C)
                assert ram(d,C)==d*(C%d==0)-1
                principal+=1
            for t in divs(m):
                assert sum(len(U(tp)) for tp in divs(t))==t
                scalar=F(t,len(U(m)))
                assert scalar**2*len(U(m))*q/t==F(q*t,len(U(m)))
                norm+=1
                for tp in divs(t):
                    b=m//tp; c=q*tp
                    assert b*c==j
                    ys=[]
                    A=next(a for a in (3,17,19) if gcd(a,j)==1)
                    for x,k0 in product(U(q),U(tp)):
                        Y0=A*inv(m*x,q)%q
                        Y=(tp*Y0-q*k0)%c
                        assert Y%q==tp*Y0%q and Y%tp==(-q*k0)%tp
                        assert gcd(Y,c)==1
                        ys.append(Y)
                        lifts+=1
                    assert sorted(ys)==U(c)
    print("finite checks:",dict(gauss_fibers=gauss,principal=principal,
                                 CRT_lifts=lifts,normalizations=norm))
if __name__=="__main__":
    exponent()
    finite()
