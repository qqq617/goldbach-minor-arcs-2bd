#!/usr/bin/env python3
"""Exact finite audit of partial prime powers, unit CRT lifts and thresholds."""
from fractions import Fraction as Q
from itertools import product
from math import gcd

def inv(a,m):
    return pow(a,-1,m) if m>1 else 0

def units(m):
    return [x for x in range(m) if gcd(x,m)==1]

def divs(m):
    return [d for d in range(1,m+1) if m%d==0]

def factors(m):
    p=2
    while p*p<=m:
        if m%p==0:
            e=0
            while m%p==0:
                m//=p
                e+=1
            yield p,e
        p+=1
    if m>1: yield m,1

def crt(a,p,b,q):
    return (a+p*((b-a)*inv(p,q)%q))%(p*q)

def vals(a,p,e):
    i=0
    while i<e and a%p==0:
        i+=1
        a//=p
    return i

def E(v,c,x,m): return (v*x+c*inv(x,m))%m

def expo_table():
    low_high=[(".28995",".29005"),(".29989",".300185"),(".5624",".5625")]
    co=list(product(*(list(map(Q,s)) for s in low_high)))
    def ep(z,s,q):
        k=z+s+q-1; g=z+s-q; gam=s+k-2*z; t=k-s/2
        return [t-Q(".0027"),t+gam/2,t+(g-s)/2,t+(g+gam)/2,
                s-q+Q(".10"),z+s-q]
    maxima=[max(ep(*c)[i] for c in co) for i in range(6)]
    assert maxima==list(map(Q,("-.0000575","-.0609475","-.1335825","-.047080",
                               "-.162215",".027835")))
    print("exact corners:",*[float(t) for t in maxima])

def test():
    n_crt=n_reduce=n_stationary=n_lift=n_alias=n_jensen=0
    for d,p in product((5,7),(4,8,9,12,16,18,20,24,25,27,36,45,49,64,72)):
        if gcd(d,p)>1: continue
        j=d*p
        fu=list(factors(p))
        for v in sorted(set(range(-7,8))|{-p,-p//2,p//2,p}):
            a=gcd(v,p)
            a0=1
            for f,e in fu:
                if a%f**e==0: a0*=f**e
            a1=a//a0; J=j//a0; j0=j//a; w=v//a
            assert gcd(a0,J)==1 and all(j0%f==0 for f,_ in factors(a1))
            for B in sorted({-a1,-1,0,1,a1,2*a1}):
                A=next(t for t in (3,5,7,11) if gcd(t,j)==1)
                R=next(t for t in (13,17,19) if gcd(t,j)==1)
                C=-A*B*inv(R,j)%j
                V=v*inv(a0,J)%J
                U=C*inv(a0,J)%J
                for x in units(j)[:7]:
                    xa=x%a0; xJ=x%J
                    ca=E(v*inv(J,a0),C*inv(J,a0),xa,a0)
                    cj=E(V,U,xJ,J)
                    assert (E(v,C,x,j)-J*ca-a0*cj)%j==0
                    n_crt+=1
                    if B%a1==0:
                        z=-A*(B//a1)*inv(a0*R,j0)%j0
                        assert cj==a1*E(w,z,x%j0,j0)
                        n_reduce+=1
                if B%a1:
                    for f,e in factors(J):
                        jb=vals(a1,f,e)
                        bb=vals(B,f,e)
                        if bb>=jb: continue
                        assert bb<jb<e
                        pbase=f**(e-bb)
                        local_scale=inv(J//(f**e),f**e)
                        V1=(V*local_scale//(f**bb))%pbase
                        U1=(U*local_scale//(f**bb))%pbase
                        step=pbase//f
                        assert V1%f==0 and U1%f!=0
                        for x in units(step):
                            y0=E(V1,U1,x,pbase)
                            row={(E(V1,U1,x+h*step,pbase)-y0)%pbase for h in range(f)}
                            assert row=={h*step for h in range(f)}
                            n_stationary+=1
            if not v:  # v=0 is not used by the genuine both-active terms
                continue
            A=next(t for t in (3,5,7,11) if gcd(t,j)==1)
            for t in divs(a0):
                n_jensen+=1
                assert sum(len(units(tp)) for tp in divs(t))==t
                assert j0*a1*t<=j
                for tp in divs(t):
                    b=a0//tp; c=J*tp
                    assert c*b==j
                    seen=[]
                    for x,k1,k0 in product(units(j0),range(a1),units(tp)):
                        y0=A*inv(a0*x,j0)%j0
                        y1=y0+j0*k1
                        Y=crt(tp*y1,J,-J*k0,tp)
                        assert gcd(Y,c)==1
                        assert (Y-tp*y1+J*k0)%c==0
                        seen.append(Y)
                        n_lift+=1
                    assert sorted(seen)==units(c)
        for delta in divs(p):
            D=j//delta
            if D<8: continue
            bound=min(9,D//4)
            for a in divs(p):
                rows=set()
                for sh,nu in product(range(delta),range(-bound,bound+1)):
                    v=nu+sh*D
                    if v%a: continue
                    i=(v//a)%(j//a)
                    assert i not in rows
                    rows.add(i)
                    n_alias+=1
    print("finite checks:",dict(CRT=n_crt, reduced=n_reduce,
           stationary_fibers=n_stationary, lift=n_lift, aliases=n_alias,
           jensen_normalizations=n_jensen))

if __name__=="__main__":
    expo_table()
    test()
