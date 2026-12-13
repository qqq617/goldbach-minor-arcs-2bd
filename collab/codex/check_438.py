"""Exact coefficient multiplicities for the arbitrary m-column in 438."""
from fractions import Fraction as Q
from itertools import product
from math import gcd


def divisors(n):
    return [i for i in range(1,n+1) if n%i==0]


def finite():
    pairs=norms=families=costs=0
    for X,Y,d in product(range(1,14),range(1,19),(1,2,5)):
        J=d*X
        T=d*Y
        v={n:((3*n+2)%11-5) if (n%5 or n%7==0) else 0 for n in range(T,2*T)}
        B=sum(z*z for n,z in v.items() if n%d==0)
        coeff={}
        for j,m in product(range(X,2*X),range(Y,2*Y)):
            coeff[j*m]=coeff.get(j*m,0)+(-1)**j*v[d*m]
            pairs+=1
        tau=max(len(divisors(n)) for n in coeff)
        assert sum(z*z for z in coeff.values())<=tau*X*B
        assert sum(sum(z*z for n,z in v.items() if n%r==0) for r in range(1,2*T))==sum(
            len(divisors(n))*z*z for n,z in v.items())
        norms+=1
        if X>Y:
            continue
        for D0 in range(1,8):
            for b1,b2 in product(divisors(D0),repeat=2):
                if b1>X or b2>Y:
                    continue
                total=0
                for U in (1,2,4,8,16):
                    C=sum(sum(v[d*n]**2 for n in range(Y,2*Y) if n%(b2*a)==0)
                          for a in range(U,2*U))
                    total+=C
                    I,K=Q(X,b1*U),Q(Y,b2*U)
                    Z0=Q(1,D0)
                    assert Z0*b1*b2*U*(I+K)==Z0*(b2*X+b1*Y)<=X+Y
                    costs+=1
                assert total<=sum(len(divisors(n))*v[d*n]**2 for n in range(Y,2*Y))
                families+=1
    print('products',pairs,'norms',norms,'divisor families',families,'costs',costs)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(438,'ArbitrarySecondColumn')
