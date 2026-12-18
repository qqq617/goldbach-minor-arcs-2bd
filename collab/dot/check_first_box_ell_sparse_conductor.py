#!/usr/bin/env python3
"""Exact CRT, progression, normalization and corner checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm

def inv(a,m): return pow(a,-1,m) if m>1 else 0
def divs(m): return [d for d in range(1,m+1) if m%d==0]
def squarefull(n):
    p=2
    out=1
    while p*p<=n:
        e=0
        while n%p==0:
            n//=p
            e+=1
        if e>=2: out*=p**e
        p+=1
    return out
def u(m): return [x for x in range(m) if gcd(x,m)==1]

def corner():
    C=list(product(*[list(map(F,R)) for R in [
                      (".28995",".29005"),(".29989",".300185"),(".5624",".5625")]]))
    def ex(z,s,q):
        P=q-s
        G=z+s-q
        K=z+s+q-1
        return (
            K-s/2-F(".0108")/4,
            F(".0108")+G+(s+F(".0108"))/2-P,
            z+q-1+F(".2948")/2,
            K-s/2+(F(".267")+G-s)/2,
            P-(s-F(".0054")),
            F(".0054")-(q-s),
            s-q+F(".10"),
        )
    out=[max(ex(*c)[i] for c in C) for i in range(7)]
    expected=list(map(F,("-.0000575","-.0680875","-.000050","-.0000825",
                         "-.03188","-.256815","-.162215")))
    assert out==expected,(out,expected)
    print("exact corners:",*[float(x) for x in out])

def finite():
    crt=phases=progression=norm=0
    for d,p in product((5,7), (8,9,12,15,18,20,21,24,27,30,36,45,49,50,63)):
        if gcd(d,p)>1: continue
        j=d*p
        for m in divs(p):
            f=p//m
            if gcd(m,f)!=1 or squarefull(m)!=1: continue
            q=j//m
            assert gcd(q,m)==1
            assert len(u(q))*len(u(m))==len(u(j))
            D=squarefull(f)
            assert squarefull(f//D)==1 and gcd(D,f//D)==1
            assert squarefull(p)==D
            for g,h in product([-9,-5,-2,-1,1,2,5,9], range(-8,9)):
                if gcd(g,p)>1: continue
                alpha=h-d*inv(g,p)
                for v in u(j)[::max(1,j//31)]:
                    A=alpha*v%j
                    B=m*(alpha*inv(m,q)*(v%q))+q*(alpha*inv(q,m)*(v%m))
                    assert (A-B)%j==0
                    x=v*inv(m,q)%q
                    assert x%d == v*inv(m,d)%d
                    assert x%f == v*inv(m,f)%f
                    crt+=1
                assert (alpha*inv(m,d)-h*inv(m,d))%d==0
                assert (alpha*g-(g*h-d))%f==0
                phases+=1
            for delta in divs(p):
                lam=lcm(m,delta)
                sf=f//D
                Mc=D*sf//gcd(sf,lam)
                assert lam*Mc>=f
                assert delta%gcd(sf,lam)==0
                for h0 in range(m):
                    base=[h for h in range(lam) if h%delta==0 and h%m==h0]
                    assert len(base)==(h0%gcd(m,delta)==0)
                    for h in range(-lam,lam+1):
                        assert (h%delta==0 and h%m==h0)==(bool(base) and h%lam==base[0])
                    progression+=1
                for t in divs(m):
                    # True coefficient norm at q: no extra phi(m) factor.
                    assert sum(len(u(tp)) for tp in divs(t))==t
                    k=F(t,len(u(m)))**2*F(q,len(u(q)))/t
                    assert k==F(q*t,len(u(q))*len(u(m))**2)
                    assert F(d*q*m*m,j*j)==F(m,p)
                    norm+=1
    print("finite checks:",dict(CRT=crt, phases=phases, progression=progression,
                                 normalizations=norm))
if __name__=="__main__":
    corner()
    finite()
