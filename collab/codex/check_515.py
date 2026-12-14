"""Exhaust the polynomial for four distinct positions and the dual spacing relation."""
from random import Random
from itertools import product,permutations,combinations
from math import prod,gcd
from fractions import Fraction as Q


def fourth():
    rng=Random(515)
    rows=terms=0
    for n in range(1,10):
        ids=list(permutations(range(n),4))
        for _ in range(50):
            z=[rng.randrange(-5,6) for j in range(n)]
            for state in range(2):
                if state:
                    z=[a+1j*rng.randrange(-4,5) for a in z]
                f=sum(z)
                a,b,d=(sum(x**j for x in z) for j in [2,3,4])
                B=sum(abs(x)**2 for x in z)
                exact=sum(prod(z[i] for i in I) for I in ids)
                assert f**4-6*f*f*a+3*a*a+8*f*b-6*d==exact
                assert abs(exact)<=5*abs(f)**4+21*B*B
                if not state:
                    assert f**4<=2*exact+86*B**2
                rows+=1
                terms+=len(ids)
    print('power sums and ordered distinct monomials',rows,terms)


def dual():
    rows=pairs=0
    for s,t in combinations([11,13,17,19,23,29,31],2):
        for h,k in product(range(-4,5),repeat=2):
            if h*k==0:
                continue
            q=s*t
            n=h*t-k*s
            assert gcd(n,q)==1
            seen=set()
            for c in range(1,min(140,q)):
                if gcd(c,q)>1:
                    continue
                r=(h*pow(c,-1,s)*t-k*pow(c,-1,t)*s)%q
                assert 0<r<q and (r*c-n)%q==0 and r not in seen
                seen.add(r)
                rows+=1
            pairs+=1
    print('pairs of frequencies and nonzero dual classes',pairs,rows)


def scales():
    rows=0
    for S in range(4,56,3):
        for H in range(1,S,3):
            for m in [H,S,(S+H)//2]:
                for C in [S*H,S*S,S**3]:
                    V=Q(S,H)
                    D=S**4/(C*V)
                    X=D*V
                    assert D<=S*S and X>=S
                    assert V/S**4*(m*H)**4<=(m*H)**2
                    assert S**4/(C*C*V)*S*S*m*H*(1+m*H*S*S/(D*X))==(
                        (m*H)**2*(1+Q(S**5,C*C*m)))
                    rows+=1
    print('scale substitutions',rows)


def finite():
    fourth()
    dual()
    scales()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(515,'FourthMomentOnProjectiveRows')
