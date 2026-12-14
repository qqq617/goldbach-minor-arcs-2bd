"""CRT sublattices including mixed vertical and affine projective conditions."""
from itertools import product
from collections import Counter
from fractions import Fraction
from math import comb,gcd,prod
from check_567 import line,directions


def divisors(P):
    return [tuple(x for x,b in zip(P,I) if b) for I in product((0,1),repeat=len(P))]


def basis(P,L):
    j=prod(p for p,i in zip(P,L) if p==i)
    r=prod(P)//j
    z=next(x for x in range(r) if all(i==p or (x-j*i)%p==0 for p,i in zip(P,L)))
    return j,z,r


def finite():
    P=(2,3,5,7)
    K=0
    X=0
    rays=list(directions(2,-.25,.5,16))
    for R in divisors(P):
        freq=Counter(tuple(line(p,c,x) for p in R) for c,x,r in rays)
        totals=0
        for L in product(*(range(p+1) for p in R)):
            j,z,d=basis(R,L)
            assert j*d==prod(R)
            assert all((c%j==0 and (x-z*(c//j))%d==0)==
                       (tuple(line(p,c,x) for p in R)==L) for c,x,r in rays)
            for p in (2,3,5,7,11):
                if p in R:
                    continue
                E=[line(p,j,z+d*t) for t in range(p)]+[line(p,0,d)]
                assert sorted(E)==list(range(p+1))
                K+=1
            totals+=freq[L]
        assert totals==len(rays)
        for c,x,r in rays:
            L=tuple(line(p,c,x) for p in R)
            j,z,d=basis(R,L)
            y=c//j
            w=(x-z*y)//d
            assert gcd(y,w)==1 and (c,x)==(j*y,z*y+d*w)
            X+=1
    tables=divisors(P+(11,13,17))
    Y={q:Fraction(prod(q)+1,prod(q)) for q in tables}
    rows=0
    for k in range(8):
        E={g:sum(y for q,y in Y.items() if len(q)<=k and set(g)<=set(q)) for g in tables}
        for b in tables:
            for i in range(k+1):
                if len(b)+i>k:
                    continue
                lhs=sum(E[tuple(sorted(b+d))] for d in tables if len(d)==i and not set(b)&set(d))
                assert lhs<=comb(k-len(b),i)*E[b]
                rows+=1
    print('permutations, primitive lifts, energy counts',K,X,rows)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(569,'ConditioningOnCommonProjectiveLines')
