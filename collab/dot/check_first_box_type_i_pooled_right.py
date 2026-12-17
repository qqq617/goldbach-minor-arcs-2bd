#!/usr/bin/env python3
"""Dominant right Q: exact spectator root lifts and rational margins."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd

def divisors(n):
    return [a for a in range(1,n+1) if n%a==0]
def inv(a,n):
    return pow(a,-1,n) if n>1 else 0
def mob(n):
    value=1
    for p in range(2,n+1):
        if n%p==0:
            n//=p
            if n%p==0: return 0
            value=-value
    return value
def monic_div(a,b,strict):
    r=list(a)
    q=[0]*max(0,len(a)-len(b)+1)
    for j in range(len(a)-1,len(b)-2,-1):
        v=r[j]
        q[j-len(b)+1]=v
        for k,z in enumerate(b): r[j-len(b)+1+k]-=v*z
    if strict:
        assert not any(r)
        return q
    return r[:len(b)-1]
@lru_cache(None)
def cyclo(n):
    p=[-1]+[0]*(n-1)+[1]
    for d in divisors(n)[:-1]:
        p=monic_div(p,cyclo(d),True)
    return tuple(p)
def eq(left,right,n):
    if all(left[i]==right[i] for i in left.keys()|right.keys()): return True
    return not any(monic_div([left[i]-right[i] for i in range(n)],cyclo(n),False))
def finite():
    zero=good=crt=gates=0
    profiles=((5,7,9),(7,11,15),(5,11,21),(7,9,25),(7,11,45))
    for u,Q,B in profiles:
        U=u*B
        for h in range(-2*B,2*B+1):
            if h%u==0: continue
            w=gcd(h,B)
            B1=B//w
            U1=u*B1
            X=2 if gcd(2,U)==1 else 1
            A=X*inv(Q,U)%U
            opened={}
            for a in range(U):
                if gcd(a,U)==1:
                    t=A*h*inv(a,U)%U
                    opened.setdefault(t,Counter())[a]+=1
            for t1 in range(U1):
                t=w*t1
                if gcd(t1,U1)!=1: continue
                lhs=opened.get(t,Counter())
                rhs=Counter()
                if gcd(w,B1)==1:
                    rhs[w*(A*inv(w,U1)*(h//w)*inv(t1,U1)%U1)]=mob(w)
                assert eq(lhs,rhs,U)
                if gcd(w,B1)>1 or mob(w)==0: zero+=1
                else: good+=1
        for w in divisors(B):
            B1=B//w
            U1=u*B1
            if gcd(w,B1)>1 or mob(w)==0: continue
            assert F(sum(gcd(x,B)==1 for x in range(B)),
                     B*sum(gcd(x,B1)==1 for x in range(B1)))<=F(1,B1)
            for h1 in range(-Q,Q+1):
                if gcd(h1,U1)!=1: continue
                d=gcd(h1,Q)
                Q1=Q//d
                for gamma in range(Q1):
                    e=gcd(gamma,Q1)
                    Q2=Q1//e
                    lam=inv(u*B*(gamma//e),Q2)
                    X=1
                    Xp=X*inv(w*d*e*e,U1)%U1
                    for s in range(1,Q2+3):
                        if gcd(s,U1)!=1: continue
                        h2=h1//d
                        t1=d*e*s
                        a=(t1-gamma*u*B*h1)%Q==0
                        b=(h2-lam*s)%Q2==0
                        assert a==b
                        gates+=1
                        if a:
                            assert gcd(s,Q2)==1
                            v=inv(Q,U1)*X*inv(w,U1)*h1*inv(t1,U1)%U1
                            vv=inv(Q2,U1)*Xp*h2*inv(s,U1)%U1
                            assert v==vv
                            crt+=1
    return zero,good,crt,gates
def divisor_lift():
    n=0
    for q,h1,h2 in product(range(1,75),[i for i in range(-10,11) if i],range(1,15)):
        assert sum(mob(a) for a in divisors(q) if h1*h2%a==0)==int(gcd(q,h1*h2)==1)
        n+=1
    return n

def corners():
    names=("diagonal","offdiag first","offdiag second","offdiag third",
           "offdiag fourth","wrap first","wrap second","same U/Q","cross U/Q")
    out={n:F(-2) for n in names}
    M=F(".110")
    for q,n,p,t in product(map(F,(".5624",".5625")),map(F,(".28995",".29005")),
                           map(F,(".262265",".26306")),(0,1)):
        sigma,f,h=q-p,n-p,2*q+n-p-1
        w=t*f
        base=h-(sigma+f)/2-2*w
        rs=(0,n+w-p-sigma+M,n+2*h+2*w-p-2*sigma+2*M,
            sigma+h+2*w-n-p,3*h+3*w-n-p+M,
            n+h+w-p-2*sigma+M,n+3*h+w-p-2*sigma+M,
            n/2-p,h+n/2-p-sigma+M)
        for name,b in zip(names,rs):
            out[name]=max(out[name],base+b/2)
    assert max(out.values())<0
    return out
if __name__=="__main__":
    print("Cyclotomic zero/surviving lifts, joint gates and phase instances:",finite())
    print("Exact spectator h-gate records:",divisor_lift())
    print("Exact enclosing corners:",{k:float(v) for k,v in corners().items()})
