"""Exact nonzero determinants and costs after the two primitive restrictions."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import gcd
from check_449 import divisors
from check_451 import units


@lru_cache(None)
def mu(n):
    if n==1:return 1
    return -sum(mu(d) for d in divisors(n) if d<n)


@lru_cache(None)
def splits(c):
    out=[]
    for D in divisors(c):
        cs=c//D
        for b,d in product(divisors(cs),repeat=2):
            w=mu(b)*mu(d)
            if not w:continue
            ratio=len(units(c))//len(units(cs))
            assert ratio<=D and ratio*len(units(cs))==len(units(c))
            g=gcd(cs,b*d)
            out.append((D,b,d,D*g,D*b*d//g,w*ratio))
    return out


def check(q,t,l,m,D,b,d,K,dlt,stats):
    r=gcd(K,q)
    tau=gcd(K//r,t)
    l0=K//(r*tau)
    assert l%l0==m%dlt==0
    B=D*b
    C=D*d
    a=l0*dlt
    assert K==r*tau*l0 and B*C==r*tau*a
    assert q*t*l*m==B*C*(q//r)*(t//tau)*(l//l0)*(m//dlt)
    assert D*b*d%(r*tau)==0
    assert (b*a)*(r*tau)==(D*b*d)*(D*b)
    assert a<=max(B,C)**2
    assert a*r*tau==D*b*C and a*tau<=C*(D*b)**2
    stats['tuples']+=1
    stats['t-factor']+=tau>1
    stats['common']+=gcd(b,d)>1
    stats['triple']+=gcd(q,t,l)>1


def finite():
    stats=Counter()
    for q,t,l in product(range(1,6),range(1,7),range(1,5)):
        c=q*t*l
        for D,b,d,K,dlt,weight in splits(c):
            check(q,t,l,-2*dlt,D,b,d,K,dlt,stats)
        if c>32:continue
        for i,k,u,w in product(range(1,6),range(1,6),range(1,6),range(-4,5)):
            m,rem=divmod(u*w-i*k,c)
            if not m or rem:continue
            full=sum((al*i-u)%c==(al*w-k)%c==0 for al in units(c))
            alt=0
            for D,b,d,K,dlt,weight in splits(c):
                if i%(D*b) or w%(D*b) or u%(D*d) or k%(D*d) or m%dlt:continue
                check(q,t,l,m,D,b,d,K,dlt,stats)
                alt+=weight
            assert full==alt
            stats['determinants']+=1
            stats['nonzero multiplicity']+=full>0
    for key,val in sorted(stats.items()):
        print(key,val)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(452,'SparseDeterminantCosts')
