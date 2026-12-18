#!/usr/bin/env python3
"""Exact joint lift, true overlap, aliases and exponent checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd
def inv(a,n): return pow(a,-1,n) if n>1 else 0
def ds(n): return [i for i in range(1,n+1) if n%i==0]
def U(n): return [i for i in range(n) if gcd(i,n)==1]
def fac(n):
    p=2
    while p*p<=n:
        e=0
        while n%p==0:
            n//=p
            e+=1
        if e: yield p,e
        p+=1
    if n>1: yield n,1

def corners():
    b=[(".28995",".29005"),(".29989",".300185"),(".5624",".5625")]
    co=list(product(*(list(map(F,i)) for i in b)))
    def ep(z,s,q):
        k=z+s+q-1; g=z+s-q; gam=s+k-2*z; t=k-s/2
        return [t-F(".0027"), t+gam/2, t+(g-s)/2,t+(g+gam)/2,z+7*s/2+q-2]
    out=[max(ep(*e)[i] for e in co) for i in range(5)]
    assert out==list(map(F,("-.0000575","-.0609475","-.1335825","-.047080","-.0968025")))
    print("exact corners:",*[float(t) for t in out])

def check():
    lifts=nonunit_lifts=overlap=phase=aliases=norm=0
    for d,p in product((5,7,11),(4,8,12,18,20,24,27,32,36,43,45,54,60,72,108,120,144)):
        if gcd(d,p)>1: continue
        j=d*p
        for a in ds(p):
            a0=1
            for prime,k in fac(p):
                if a%prime**k==0: a0*=prime**k
            a1=a//a0; f0=p//a; j0=d*f0
            assert gcd(a0,a1*f0)==1
            for m in ds(f0):
                if not all(k==1 for _,k in fac(m)) or gcd(m,f0//m)>1: continue
                q=j0//m
                assert gcd(a0*m,q)==1 and gcd(a0,m)==1
                assert len(U(j0))==len(U(q))*len(U(m))
                A=next(u for u in (3,13,17,19) if gcd(u,j)==1)
                R=next(u for u in (13,17,19) if gcd(u,j)==1)
                lam=a*m
                for t0,t1 in product(ds(a0),ds(m)):
                    c1=a1*t1*q
                    assert j%c1==0 and gcd(a0,c1)==1
                    assert gcd(t1,q)==1
                    scalar=F(a1*t0*t1,len(U(m)))
                    assert scalar**2*len(U(m))*q/(a1*t0*t1)==F(q*a1*t0*t1,len(U(m)))
                    assert q*a1*t0*t1<=j
                    norm+=1
                    bins={}
                    for x,k in product(U(q),range(a1*t1)):
                        y0=A*inv(a0*m*x,q)%q
                        y1=(t1*y0+q*k)%c1
                        assert gcd(y1,q)==1
                        e=gcd(y1,c1)
                        assert (a1*t1)%e==0 and gcd(e,q)==1
                        y2=y1//e
                        if e>1: nonunit_lifts+=1
                        if gcd(m,a1)>1: overlap+=1
                        bins.setdefault(e,[]).append(y2)
                        for braw in (-3*a1*t1,-a1*t1,0,2*a1*t1):
                            assert (-y1*braw*inv(R,c1)-a1*t1*(-y0*(braw//a1)*inv(R,q)))%c1==0
                            phase+=1
                    assert sum(map(len,bins.values()))==len(U(q))*a1*t1
                    for e,ys in bins.items():
                        c2=c1//e
                        assert sorted(ys)==U(c2)
                        for t0p in ds(t0):
                            c=c2*t0p; b=j//c
                            assert c*b==j and lam%b==0
                            got=[]
                            for y2,k0 in product(ys,U(t0p)):
                                Y=(t0p*y2-c2*k0)%c
                                assert gcd(Y,c)==1
                                assert Y%c2==t0p*y2%c2 and Y%t0p==(-c2*k0)%t0p
                                got.append(Y)
                                lifts+=1
                            assert sorted(got)==U(c)
            for delta in ds(p):
                D=j//delta
                if D<8: continue
                M=min(8,D//4)
                seen=set()
                for nu,s in product(range(-M,M+1),range(delta)):
                    v=nu+s*D
                    if gcd(v,p)!=a or v%d==0:continue
                    w=v//a%j0
                    assert gcd(w,j0)==1
                    assert w not in seen
                    assert ((v%(p//delta))!=0)==(a%(p//delta)!=0)
                    seen.add(w)
                    aliases+=1
    assert overlap and nonunit_lifts
    print("finite checks:",dict(lifts=lifts,nominally_nonunit=nonunit_lifts,
       shared_prime=overlap,phases=phase,different_aliases=aliases,normalizations=norm))
if __name__=="__main__":
    corners()
    check()
