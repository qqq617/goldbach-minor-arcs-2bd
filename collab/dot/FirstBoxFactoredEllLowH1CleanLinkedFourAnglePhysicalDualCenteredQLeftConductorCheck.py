"""Finite checks for low inducing q-left conditional Haar."""
from collections import Counter
from fractions import Fraction as F
from math import gcd, tau
from cmath import exp

def mu(n):
    val=1;p=2
    while p*p<=n:
        if n%p==0:
            n//=p; val=-val
            if n%p==0: return 0
        p+=1
    return -val if n>1 else val

def run():
    ctr=Counter()
    for d in range(2,49):
        units=[u for u in range(d) if gcd(u,d)==1]
        divs=[m for m in range(1,d+1) if d%m==0]
        for m in divs:
            for q in units:
                qbar=pow(q,-1,d)
                direct=[a for a in units if (a-qbar)%m==0]
                recovered=Counter()
                blocks=[]
                for h in divs:
                    if gcd(h,m)!=1: continue
                    a0=next(a for a in range(m*h) if a%h==0 and (a-qbar)%m==0)
                    w=d//(m*h)
                    for j in range(w):
                        recovered[a0+m*h*j]+=mu(h)
                    blocks.append((h,a0,w))
                assert {a for a,n in recovered.items() if n}==set(direct)
                assert all(n in (0,1) for n in recovered.values())
                assert len(direct)*sum(gcd(k,m)==1 for k in range(m))==len(units)
                for U in (-d-1,-7,-2,0,1,6,d,d+1):
                    lhs=sum(exp(1j*tau*(U*a/d)) for a in direct)
                    rhs=sum(mu(h)*w*exp(1j*tau*(U*a0/d)) for h,a0,w in blocks if U%w==0)
                    assert abs(lhs-rhs)<1e-8
                    ctr["fiber_phase"]+=1
                ctr["composite_fiber"]+=1
            for ell in divs:
                assert sum(mu(m//s) for s in divs if m%s==0 and s%ell==0)==int(ell==m)
                ctr["conductor_mobius"]+=1
    for w in range(1,35):
        for nu in range(-20,21):
            if nu==0: continue
            for X in (1,3,6,10,21):
                lhs=sum(x!=0 and (nu*x)%w==0 for x in range(-X,X+1))
                assert lhs==2*(X*gcd(w,nu)//w)
                ctr["signed_nonzero_floor"]+=1
    corner=F(".1080")/2+F(5,4)*F(".300185")-F(".289900")-F(".289950")/2
    assert corner==F("-.00564375")<F("-.0054")
    return ctr,corner

if __name__=="__main__":
    print(run())
