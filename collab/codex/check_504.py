"""Check the lower product cutoff in the original two-prime sum."""
from math import gcd, isqrt
from fractions import Fraction as Q
from itertools import combinations
from random import Random


def mobius_table(n):
    mu = [1]*(n+1)
    prime = [True]*(n+1)
    prime[:2] = [False, False]
    for p in range(2,n+1):
        if prime[p]:
            for k in range(p,n+1,p):
                mu[k] *= -1
                if k>p:
                    prime[k] = False
            for k in range(p*p,n+1,p*p):
                mu[k] = 0
    return mu, [p for p in range(2,n+1) if prime[p]]


def rows():
    mu, pr = mobius_table(8192)
    primes = set(pr)
    trials = hits = zeros = at = um = 0
    rng = Random(504)
    for c in range(2,8193):
        ds = [k for d in range(1,isqrt(c)+1) if c%d == 0
              for k in ([d] if d*d==c else [d,c//d])]
        for i in range(6):
            b = rng.choice(pr[35:90])
            U = rng.randrange(2,101)
            T = b*rng.choice(ds) if i%3==0 else rng.randrange(b,b*U+1)
            V = min(U,T//b)
            low = sum(mu[d] for d in ds if d<=V)
            assert low == sum(mu[d] for d in ds if d<=U and b*d<=T)
            high = sum(mu[d] for d in ds if d<=U)-low
            cells = [d for d in ds if d<=U and b*d>T and mu[d]]
            assert high == sum(mu[d] for d in cells)
            if c in primes and c>U:
                assert not cells
            trials += 1
            hits += bool(cells)
            zeros += bool(cells) and high==0
            at += any(b*d==T and d<=U for d in ds)
            um += U in cells
    assert zeros and hits and at and um
    print('cuts, nonempty, net zero, lower equalities, upper hits',
          trials,hits,zeros,at,um)


def rank_split():
    rng = Random(201504)
    mu, pr = mobius_table(4000)
    pred = list(combinations([2,3,5,7,11,13],3))
    n = count = 0
    for _ in range(4000):
        b = rng.choice(pr[100:])
        U = rng.randrange(30,min(400,b))
        a,b0,c = rng.choice(pred)
        M = a*b0*c
        D = [d for d in range(1,M+1) if M%d==0]
        h = rng.randrange(1,4001)
        if gcd(M,h)>1:
            continue
        V = min(U,rng.randrange(b,b*(U+31))//b)
        y = M*h
        J = [j for j in range(1,U+1) if h%j==0]
        for R in (U,V):
            left = sum(mu[i]*(int(y%(b*i)==0)*b-1)
                       for i in range(1,R+1) if y%i==0)
            right = sum(mu[d]*mu[j]*(int(h%(b*j)==0)*b-1)
                        for d in D for j in J if d<=R//j)
            assert left==right
            for j in J:
                for d in D:
                    assert (d*j<=R)==(d<=R//j)
                    n += 1
            count += 1
    print('marked differences and integer comparisons',count,n)


def margins():
    n = 0
    for x in range(43360,50001):
        pi = Q(x,100000)
        q = Q(529,1000)
        k = min(Q(1,16),q-pi)
        assert k>=Q(29,1000) and k+pi<=q<Q(17,32)
        assert k-Q(1,1000)>=Q(28,1000)
        assert (k<Q(1,16))==(pi>Q(933,2000))
        n += 1
    print('scale checks',n)


def finite():
    rows()
    rank_split()
    margins()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(504,'CuttingTheOriginalRow')
