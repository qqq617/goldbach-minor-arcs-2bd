#!/usr/bin/env python3
"""Exact finite convolution/bucket checks and original exponent corners."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product

def logs(p):
    for g in range(2,p):
        seq=[pow(g,k,p) for k in range(p-1)]
        if len(set(seq))==p-1:return {x:k for k,x in enumerate(seq)}
    raise ValueError(p)
def main():
    n_eig=n_haar=n_gram=n_bucket=n_off=0
    dd=(3,5,7,11,13,17,19,23)
    for p in dd:
        lg=logs(p)
        U=range(1,p)
        for gamma,nu in product(U,range(0,p)):
            exp=[gamma*nu*z%p for z in U]
            assert (sorted(exp)==list(U)) if nu else all(e==0 for e in exp)
            n_haar+=1
            for j in range(1,p-1):
                lhs=Counter(((gamma*nu*z)%p,-j*lg[z]%(p-1)) for z in U)
                if nu:
                    rhs=Counter((r,(j*(lg[gamma*nu%p]-lg[r]))%(p-1)) for r in U)
                    assert lhs==rhs
                else:
                    C=Counter(h for _,h in lhs)
                    assert len(set(C.values()))==1
                n_eig+=1
        for x,y in product(U,repeat=2):
            exp=[(x-y)*z%p for z in U]
            assert sorted(exp)==list(U) if x!=y else all(e==0 for e in exp)
            n_gram+=1
    a0=(29,31,37,41)
    a1=(43,47,53,59,61)
    A={p*q:((p+q)%7-3) for p,q in product(a0,a1)}
    assert len(A)==len(a0)*len(a1)
    raw=0
    for d in dd:
        a=defaultdict(int)
        for m,v in A.items():
            assert m%d
            a[m%d]+=v
        E=sum(v*v for v in a.values())
        assert E==sum(v*w for (m,v),(n,w) in product(A.items(),repeat=2) if (m-n)%d==0)
        raw+=E
        n_bucket+=1
    budget=len(dd)*sum(v*v for v in A.values())
    for (m,v),(n,w) in product(A.items(),repeat=2):
        if m==n:continue
        ds=[d for d in dd if (m-n)%d==0]
        assert all(abs(m-n)%d==0 for d in ds)
        budget+=abs(v*w)*len(ds)
        n_off+=len(ds)
    assert raw<=budget
    ts=((".29989",".300185"),(".28995",".29005"),(".5624",".5625"),(".2899",".2903"))
    u0=v0=main0=haar=-1
    for s,n,q,B in product(*(tuple(map(F,x)) for x in ts)):
        F0=n+s-q
        assert F0>=F(".02734")
        for k in (s/2,n+q+s-1):
            L=s-k
            assert 2*L>n
            u0=max(u0,(F(".5872")-B-k)/2-(n+F0)/4)
            v0=max(v0,(F(".4372")-B+s)/2-k-(n+F0)/4)
            main0=max(main0,s-B+L/2-(n+F0)/4)
            haar=max(haar,s-B+(L-n)/2)
    assert u0==F('-.005645') and v0==F('-.0056725')
    assert main0==F('.005935') and haar==F('-.05964375')
    print('eig,haar,gram,bucket,off',n_eig,n_haar,n_gram,n_bucket,n_off)
    print('powers',u0,v0,main0,haar)
if __name__=='__main__': main()
