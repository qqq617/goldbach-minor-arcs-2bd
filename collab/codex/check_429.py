"""Exact finite checks for the edge calculation in 429, not an asymptotic test."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations, product
from math import prod


def edge(A,P,M,t):
    V=sum(F(1,p) for p in P)

    @lru_cache(None)
    def rec(n):
        return tuple(p for p in P if n%p==0)

    def prob(row):
        return F(1,prod(row))/V**len(row)

    original,short,extra=Counter(),Counter(),Counter()
    duplicate=0
    raw=F(0)
    for aux in product(P,repeat=t-1):
        Y=A*prod(aux)
        for shared in product(P,repeat=M-t):
            D=prod(shared)
            for u in range(1,Y):
                v=Y-u
                n=D*u
                m=D*Y-n
                a=rec(n)
                b=rec(m)
                if len(a)!=M or len(b)!=M or set(aux).intersection(a+b):
                    continue
                if len(set(shared))!=len(shared):
                    continue
                for f in permutations(a):
                    if f[:M-t]!=shared:
                        continue
                    for g in permutations(b):
                        if g[:M-t]!=shared:
                            continue
                        wt=prob(aux)/(V**(M+t)*n)
                        key=(u,v,aux,shared,f[M-t:],g[M-t:])
                        assert D*v==m
                        if any(u*v%p==0 for p in shared):
                            duplicate+=1
                        else:
                            assert prod(a)==D*prod(rec(u))
                            assert prod(b)==D*prod(rec(v))
                            original[key]+=wt
        for u in range(1,Y):
            v=Y-u
            a=rec(u)
            b=rec(v)
            if len(a)!=t or len(b)!=t:
                continue
            if t==1:
                raw+=F(1,u)/V**2
            for f,g in product(permutations(a),permutations(b)):
                for shared in product(P,repeat=M-t):
                    wt=prob(aux)*prob(shared)/V**(2*t)/u
                    key=(u,v,aux,shared,f,g)
                    collision=(len(set(shared))<len(shared) or
                               set(shared).intersection(aux) or
                               any(u*v%p==0 for p in aux+shared))
                    if collision:
                        extra[key]+=wt
                    else:
                        assert not set(f).intersection(g)
                        short[key]+=wt
    assert original==short
    if t==1:
        assert sum(short.values())+sum(extra.values())==raw
    return len(original),len(extra),duplicate


def finite():
    P=(2,3,5,7,11,13)
    tot=[0]*3
    for A,M,t in [(17,2,1),(19,3,1),(29,3,2),(31,2,2),(37,3,2)]:
        row=edge(A,P,M,t)
        print("A,M,t",A,M,t,"clean, restored, square",*row)
        assert row[0]>0
        tot=[a+b for a,b in zip(tot,row)]
    assert all(tot)
    print("total",*tot)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(429,'ReflectedRecords')
