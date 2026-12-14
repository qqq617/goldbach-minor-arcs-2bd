"""Inclusion with prescribed coprime divisors, and a factorial majorant."""
from math import comb,factorial,gcd,prod
from itertools import product
from fractions import Fraction as F
from check_569 import divisors


def finite():
    primes=(2,3,5,7,11,13,17,19)
    fac={prod(P):P for P in divisors(primes) if prod(P)<=144}
    mu={d:(-1)**len(P) for d,P in fac.items()}
    n=r=m=0
    for L in (8,20,40,72,144):
        qs=[q for q in fac if L//2<q<=L]
        f={q:(q*q%19)-7 for q in qs}
        h={q:(q*q%23)+2 for q in qs}
        C=sum(f[q]*h[t] for q,t in product(qs,repeat=2) if gcd(q,t)>1)
        ds=sorted({d for d in fac if any(q%d==0 for q in qs)})
        assert C==-sum(mu[b]*sum(f[q] for q in qs if q%b==0)*sum(h[q] for q in qs if q%b==0)
                       for b in ds if b>1)
        for d,e in product(ds,repeat=2):
            if d*e==1 or gcd(d,e)>1:
                continue
            left=sum(f[q]*h[t] for q,t in product(qs,repeat=2)
                     if q%d==0 and t%e==0 and gcd(q,t)==1)
            rhs=0
            for b in ds:
                if gcd(b,d*e)>1:
                    continue
                u=sum(f[q] for q in qs if q%(b*d)==0 and gcd(q,e)==1)
                v=sum(h[t] for t in qs if t%(b*e)==0 and gcd(t,d)==1)
                rhs+=mu[b]*u*v
                n+=1
            assert left==rhs
            r+=1
            m+=int(bool(left) and d*e>1 and min(d,e)==1)
    for k in range(1,101):
        K=7
        c=10*K+5
        # The common power of Lambda cancels.
        ratio=sum(F(comb(k,r)*5**r*factorial(k-r),factorial(k)*c**r) for r in range(1,k+1))
        assert K*ratio<=F(1,2)
    print('triples, split identities, nonzero one-sided cases, recursions',n,r,m,100)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(570,'SquarefreeProjectiveLargeSieve')
