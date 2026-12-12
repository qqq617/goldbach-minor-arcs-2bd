"""Exact checks of the two types of primes in the quadratic center of note 302."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm, prod
from functools import cache
from check_296 import run_lean


@cache
def factor_set(n):
    p, primes = 2, []
    while p*p <= n:
        if n%p == 0:
            primes.append(p)
            while n%p == 0:
                n //= p
        p += 1
    if n > 1:
        primes.append(n)
    return tuple(primes)


@cache
def phi(n):
    return int(n*prod(Q(p-1,p) for p in factor_set(n)))


def mu(n):
    return 0 if any(n%(p*p)==0 for p in factor_set(n)) else (-1)**len(factor_set(n))


def w(B,n):
    return prod(p-(B%p!=0) for p in factor_set(n))


def quadratic():
    n = common = signs = 0
    for B,D,E in product((1,2,5,12,30,35,42,77,100),(1,2,12,21,30,42),(1,3,7,11,15,24,32)):
        valid = [u for u in range(1,E+1) if gcd(u,D)==1 and mu(u)]
        left = right = Q(0)
        for i,j in product(valid, repeat=2):
            m = lcm(i,j)
            assert w(B,m)*phi(B) == phi(B*m)
            assert w(B,m)*w(B,gcd(i,j)) == w(B,i)*w(B,j)
            left += Q(mu(i)*mu(j),w(B,m))
            n += 1
            common += gcd(B,m)>1
            signs += mu(i)*mu(j)<0
        for g in valid:
            inner = sum(Q(mu(i),w(B,i)) for i in valid if g*i<=E and gcd(g,i)==1)
            h = prod(w(B,p)-1 for p in factor_set(g))
            right += Q(h,w(B,g)**2)*inner**2
        assert left == right >= 0
    print("lcm, overlap, opposite signs:", n, common, signs)


def prefix():
    count = 0
    for A in range(4,81,2):
        for b in (2,3,4,5,12):
            if gcd(A,b)!=1:
                continue
            for c in range(1,1+A//b):
                for E in (1,2,5,9):
                    s = [u for u in range(1,E+1) if gcd(u,A)==1]
                    val = sum(mu(i) for i in s if c%i==0)
                    triple = sum(mu(i)*mu(j) for i,j in product(s,repeat=2)
                                 if (A-(A-b*c))%(b*lcm(i,j))==0)
                    assert val**2 == triple
                    for F in range(E,2*E+1):
                        high = sum(mu(u) for u in range(1,F+1) if gcd(A,u)==1 and c%u==0)
                        assert abs(high) <= 1+triple+sum(1 for u in range(E+1,2*E+1)
                                                       if gcd(A,u)==1 and c%u==0)
                        count += 1
    print("prefix and square:", count)


if __name__ == "__main__":
    quadratic()
    prefix()
    run_lean(302,"ThinEndpoint")
