"""Finite local tests and Lean audit for note 428, independent of any graph norm bound."""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod


def closed():
    primes=(2,3,5,7,11)
    Q=prod(primes)

    def mass(k,hs,active):
        tot=0
        for n in range(Q):
            hits=0
            for h,required in zip(hs,active):
                v=n+k*h
                if any(v%p for p in required):
                    break
                hits+=sum(v%p==0 for p in primes)-len(required)
            else:
                tot+=F(1,2**hits)
        return tot
    # All local factors here are 1/2 on an extra hit.
    walks=[((0,2,-3,0),[(2,),(2,),(5,),(2,)]),
           ((0,-2,17,15,0),[(3,),(2,),(7,),(3,),(3,)]),
           ((0,1,0),[(2,),(2,),(2,)])]
    tested=0
    for hs,lists in walks:
        base=mass(1,hs,lists)
        for k in [13,-17,Q*10**27-1,-Q*10**36+13]:
            assert gcd(Q,k)==1
            assert mass(k,hs,lists)==base
            for p in primes:
                for n,h in product(range(p),hs):
                    assert ((n+k*h)%p==0)==((pow(k,-1,p)*n+h)%p==0)
                    tested+=1
    assert mass(1,*walks[0])>0
    assert mass(1,*walks[-1])==0<mass(-2,*walks[-1])
    print("unit coordinate tests",tested,"and nonunit obstruction")


def blocks():
    tested=0
    for k in (1,-3,15,-22,10**35,-10**60):
        for H in (1,3,4,11):
            for n in range(-75,76):
                j,r=divmod(n,abs(k))
                for d in range(1,H+1):
                    j2,r2=divmod(n+k*d,abs(k))
                    assert r==r2 and abs(j//H-j2//H)<=1
                    tested+=1
    print("block tests",tested)


def restricted():
    P=(2,3,5)
    R=(2,5)

    def law(primes):
        v=sum(F(1,p) for p in primes)
        return {p:F(1,p)/v for p in primes}
    u=law(P)
    v=law(R)
    w=sum(u[p] for p in R)
    for M,t,c in [(2,1,0),(2,2,1),(3,2,1),(3,3,2)]:
        def form(mu):
            val=0
            for tpl in product(R,repeat=M+t+c):
                src=tpl[:M]
                dst=tpl[:M-t]+tpl[M:M+t]
                aux=tpl[M+t:]
                # Correlated retained coordinates, possibly repeated labels.
                K=prod(tpl[:M-t])*prod(aux)
                val+=sum(src)*sum(dst)*K*prod(mu[p] for p in tpl)
            return val
        assert form(u)/w**M==form(v)*w**(t+c)
    print("restricted ideal probability tests",4)


def finite():
    closed()
    blocks()
    restricted()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(428,'CoprimeStep')
