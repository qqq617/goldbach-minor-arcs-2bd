#!/usr/bin/env python3
"""Exact low-phase tagging, divisor lock and bad-label accounting."""
from collections import Counter
from itertools import product
from math import gcd


def residue(x,n):
    r=x % n
    return r-n if 2*r>n else r


def run():
    longs=[17,19,23,29,31,37,41,43]
    shorts=[2,3,5,7,11,13]
    labels=[(v*p,w*q) for v,p,w,q in product(longs,shorts,longs,shorts)
            if len({v,p,w,q})==4 and min(v*p,w*q)>26]
    checked=locks=0
    for J,R,T in [(5,4,1),(8,12,2),(10,17,4),(12,24,5)]:
        count=Counter()
        records=set()
        by_divisor=set()
        for s,t in labels:
            L=s*pow(s,-1,t)
            assert L%s==0 and L%t==1 and gcd(s,t)==1
            for j in range(-J,J+1):
                if j==0: continue
                r=residue(j*pow(s,-1,t),t)
                assert r!=0 and sr_nonzero(s,r,j)
                for eta in [-11,1,27]:
                    assert (j*L*eta-r*eta*s)%(s*t)==0
                    checked+=1
                if abs(r)<=R:
                    assert (s*r-j)%t==0
                    count[s,t]+=1
                    records.add((s,t,j,r))
                    locks+=1
            for j,r in product(range(-J,J+1),range(-R,R+1)):
                if j*r==0: continue
                if (s*r-j)%t==0 and -t<2*r<=t:
                    by_divisor.add((s,t,j,r))
        assert records==by_divisor
        bad={st for st,k in count.items() if k>T}
        assert len(bad)*(T+1)<=len(records)
        assert all(k<=T for st,k in count.items() if st not in bad)
    return checked,locks


def sr_nonzero(s,r,j):
    assert abs(j)<s
    return s*r!=j


def corners():
    data=[]
    for y,p,e,d,j in product([266975,267177],[498325,498527],[61649,61851],
                               [211499,215501],[0,1965]):
        q=p+e
        sigma=q-d-j
        h=y+sigma+q-10**6
        data.append((2*h-sigma,sigma-h,sigma-(sigma-h),sigma-20000))
    assert max(x[0] for x in data)==3989
    assert min(min(x[1:]) for x in data)>100000
    assert 3989-10000==-6011
    assert 3989-10000+2*100==-5811
    return len(data)


if __name__=='__main__':
    print(f"{run()} exact phase triples and divisor locks / {corners()} corner budgets")
