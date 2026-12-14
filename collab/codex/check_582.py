"""Simultaneous multiplication of a rational difference by a short ratio."""
from fractions import Fraction as Q
from collections import Counter,defaultdict
from itertools import product,permutations
from math import gcd
from check_504 import mobius_table


def finite():
    S,H,M,R=353,6,5,5
    assert 2*M*R*H<S
    _,primes=mobius_table(S+80)
    st=[p for p in primes if p>=S][:5]
    assert len(st)==5
    nn=[j for j in range(-H,H+1) if j]
    Z=defaultdict(list)
    common=cnt=0
    for s,t in permutations(st,2):
        for a,b in product(nn,repeat=2):
            k=a*t-b*s
            for m,n in product(range(1,M+1),range(1,R+1)):
                if gcd(m,n)>1:continue
                z=Q(k*m,s*t*n)
                assert z.denominator%(s*t)==0
                if s>t: L,W=-b,-a
                else: L,W=a,b
                d=gcd(a,b)
                e=gcd(d,n)
                common+=int(gcd(k,n)>1)
                assert z.denominator==s*t*n//gcd(k,n)
                assert Q(d*m,n).denominator==n//e
                Z[z].append((min(s,t),max(s,t),L,W,d,e,m,n))
                cnt+=1
    weight=0
    for z,group in Z.items():
        s,t,x,y,d,e,p,q=group[0]
        num=Q(d*p,q)
        book=Counter()
        for u,v,a,b,j,r,m,n in group:
            assert (s,t)==(u,v)
            assert (x*p*n,y*p*n)==(a*m*q,b*m*q)
            assert j*m*q==d*p*n and (x*j,y*j)==(a*d,b*d)
            assert n==num.denominator*r and j//r*m==num.numerator
            book[r,m]+=1
            weight+=r
        assert max(book.values())<=2
    print('labels, distinct values, nontrivial reduction, largest fiber, total gcd weight',
          cnt,len(Z),common,max(map(len,Z.values())),weight)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(582,'ShortRatiosOnPrimeDifferences')
