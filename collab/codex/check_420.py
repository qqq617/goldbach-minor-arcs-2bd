"""Finite algebra of the shifted column in 420; no numerical spectral bound."""
from cmath import exp,pi
from collections import Counter,defaultdict
from itertools import product
from fractions import Fraction as Q
from math import gcd
from check_419 import exps


def finite():
    stats=Counter()
    for j,s,C in product((9,17,25),(7,11),(1,5,11,35)):
        for a in (Q(7,11),Q(-4,3)):
            def weight(n):
                return (1+(n-j)/j)*exp(2j*pi*float(a*n/s))
            orig=defaultdict(complex)
            new=defaultdict(complex)
            for i,k in product(range(j,2*j),repeat=2):
                for h in range(1,gcd(i,k)+1):
                    if i%h==k%h==0 and gcd(h,C)==1:
                        orig[i*k//(h*h)]+=weight(i)*weight(k)/j
            for h in range(1,2*j):
                if gcd(h,C)>1:
                    continue
                X=Q(j,h)
                def rescale(n):
                    assert a*j/s*(n/X)==a*(n*h)/s
                    return float(n/X)*exp(2j*pi*float(a*j/s*(n/X)))
                indices=[n for n in range(1,2*j) if X<=n<2*X]
                for i,k in product(indices,repeat=2):
                    new[i*k]+=rescale(i)*rescale(k)/float(X)/h
            assert orig.keys()==new.keys()
            for n in orig:
                assert abs(orig[n]-new[n])<1e-11
                stats['indices']+=1
            stats['polynomials']+=1
    for D0 in range(1,121):
        for b1,b2 in product(range(1,D0+1),repeat=2):
            if D0%b1 or D0%b2:
                continue
            z=Q(1,D0)
            assert z*b1/b2<=1
            for B,V in product([1,2,5,18],repeat=2):
                assert z*B*(V**2+Q(b1,b2)*(V+B)**2)<=5*V**2*B**3
                stats['switched']+=1
    assert max(a[1] for a in exps())==Q('-.02984')
    print(stats)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(420,'ArchimedeanFourth')
