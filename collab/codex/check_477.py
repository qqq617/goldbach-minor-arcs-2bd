"""Five prime labels on either side of sqrt(A)."""
from fractions import Fraction as Q
from itertools import product,combinations
from math import gcd,isqrt,prod
from check_445 import mark


def exponents():
    # Coordinates have denominator 10^6, with the left side normalized.
    count=pairs=triples=0
    for n,s,(p,e) in product((500000,502000),(166000,227250),
                              ((466500,62500),(500000,29000),(500000,62500))):
        n,s,p,e=[Q(x,10**6) for x in (n,s,p,e)]
        q=p+e
        f=n-p
        h=2*q+f-1
        assert 0<=f<=mark(s,q) and 2*f+h-s<=Q('-.0015')
        assert Q('.058')<=h<=Q('.127')
        assert 2*h-q<=Q('-.27') and 3*q+13*f/4-Q('1.75')-s/2<=Q('-.025')
        count+=1
    for a,b,c,d in product(range(140,201,4),range(140,201,4),
                           range(140,221,3),range(170,241,2)):
        k=1000-a-b-c-d
        if not (a<=b<=c<=d and k>=275 and max(k+d,a+b+c)<=502):
            continue
        idx=(3,4) if k+d>=a+b+c else (0,1,2)
        xs=(a,b,c,d,k)
        n=sum(xs[i] for i in idx)
        s=xs[3 if len(idx)==2 else 2]
        assert 500<=n<=502 and 166<=s<=227
        pairs+=len(idx)==2
        triples+=len(idx)==3
    assert pairs*triples>0
    print('scale vertices',count,'two slots',pairs,'three slots',triples)


def finite():
    exponents()
    # Reconstruct the two exact prefixes including endpoint equality.
    cases=thin=0
    for row in combinations((3,5,7,11,13,17,19,23,29,31,37,41),5):
        n=prod(row)
        A=2*n+2
        if row[0]**4>A:continue
        U=isqrt(isqrt(isqrt(isqrt(A))))
        h=prod(row[-2:])
        u,v=max(h,n//h),min(h,n//h)
        for B in (isqrt(A),isqrt(A)//2,isqrt(A)//3):
            E=max(i for i in range(U+1) if (B*i)**1000<=A**529)
            l={i for i in range(1,U+1) if gcd(i,A)==1}
            exact={i for i in l if A**529<(B*i)**1000 and (B*i)**16<=A**9}
            assert exact=={i for i in l if i>E}
            cases+=1
            if u<=3*B:
                assert A<=4*(3*B)**2 and u*u<=9*A
                thin+=1
    assert 0<thin<cases
    print('prefix pairs',cases,'thin examples',thin)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(477,'FivePrimeMidpoint')
