#!/usr/bin/env python3
"""Exact finite audits for the second (g-AP) conductor cutoff."""
from fractions import Fraction as Fr
from functools import lru_cache
from itertools import product
from math import gcd, isqrt


@lru_cache(None)
def div(n):
    return tuple(i for i in range(1,n+1) if n%i==0)


@lru_cache(None)
def phi(n):
    return sum(gcd(i,n)==1 for i in range(n))


@lru_cache(None)
def mu(n):
    t=n; sign=1
    for p in range(2,isqrt(n)+1):
        if t%p: continue
        t//=p; sign=-sign
        if t%p==0: return 0
    if t>1: sign=-sign
    return sign


def primitive_kernel(q,u,d):
    assert gcd(u,q)==gcd(d,q)==1
    return sum(mu(q//a)*phi(a) for a in div(q) if (d-u)%a==0)


def ap_check():
    orth=recon=prime_cap=0
    for g in range(1,181):
        U=[d for d in range(g) if gcd(d,g)==1]
        cuts={0,1,2,5,isqrt(g),g//2,g}
        for u in U[::max(1,len(U)//5)]:
            rows={q:{d:primitive_kernel(q,u,d) for d in U} for q in div(g)}
            counts={q:rows[q][u] for q in div(g)}
            assert all(0<=counts[q]<=phi(q) for q in counts)
            assert sum(counts.values())==phi(g)
            for cut in cuts:
                m=sum(counts[q] for q in counts if q<=cut)
                low={d:Fr(sum(rows[q][d] for q in rows if q<=cut),phi(g)) for d in U}
                high={d:Fr(sum(rows[q][d] for q in rows if q>cut),phi(g)) for d in U}
                assert sum(x*x for x in low.values())==Fr(m,phi(g))
                orth+=1
                for d in U:
                    assert low[d]+high[d]==int(d==u)
                    recon+=1
                # Integer residue count is an upper bound on the true prime norm.
                N=10*g+13
                dtrue=[d for d in range(N,2*N) if is_prime(d) and gcd(d,g)==1]
                assert sum(low[d%g]**2 for d in dtrue)<=(N//g+1)*Fr(m,phi(g))
                prime_cap+=1
    return orth,recon,prime_cap


@lru_cache(None)
def is_prime(n):
    return n>=2 and all(n%p for p in range(2,isqrt(n)+1))


def injection():
    count=off=0
    for u,p,v in [(101,17,67),(127,19,71),(149,23,83)]:
        c=u*p*v
        for A in [2,4,41,83]:
            if gcd(A,c)>1: continue
            reached=set()
            for g,d in product(range(1,16),range(u-20,u+19)):
                if not is_prime(d) or gcd(d,c)>1:continue
                assert d>g and gcd(g,c)==1 and 15*(u+19)<c
                X=(A*g*pow(d,-1,c))%c
                assert X not in reached
                reached.add(X); count+=1
                off+=int((u-d)%g!=0)
    assert off>count//2
    return count,off


def endpoints():
    vals=[]
    for y,p,e,d,j in product([266975,267177],[498325,498527],[61649,61851],
                               [211499,215501],[0,1965]):
        q=p+e; l=d+j; s=q-l; h=y+s+q-1000000; f=y-l
        vals.append((2*h-s,3*s+h-2*(y+s),f-s,e-j-f))
    assert max(x[0] for x in vals)==3989
    assert max(x[1] for x in vals)==-8839
    assert max(x[2] for x in vals)<-280000
    assert min(x[3] for x in vals)>0
    assert 3989-10000==-6011
    return len(vals)


if __name__=='__main__':
    print(f"{ap_check()} exact AP norms, kernels and prime cap checks "
          f"/ {injection()} true sample fibers (total, off-AP) / {endpoints()} corners")
