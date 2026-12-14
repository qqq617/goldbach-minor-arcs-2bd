"""Finite weight identities in the one- and two-divisor bounds of note 506."""
from fractions import Fraction as Q
from itertools import product
from math import gcd,log
from random import Random
from check_504 import mobius_table


def factors(n, primes):
    ps = []
    for p in primes:
        if p*p>n:
            break
        if n%p==0:
            j = 1
            while n%p==0:
                n//=p
                j*=p
            ps.append((p,j))
    if n>1:
        ps.append((n,n))
    return ps


def split():
    mu,ps=mobius_table(30000)
    pairs=small=equal=nontrivial=0
    rng=Random(916)
    for _ in range(110000):
        a=rng.randrange(1,30001)
        b=a if _%37==0 else rng.randrange(1,30001)
        if not mu[a]*mu[b]:
            continue
        g=gcd(a,b)
        x,y=a//g,b//g
        assert gcd(g,x*y)==1 and gcd(x,y)==1
        assert g*x*y==a*b//g
        assert len(factors(g*x*y,ps))==sum(len(factors(t,ps)) for t in (g,x,y))
        u=rng.choice([Q(17,25),Q(1),Q(34,25)])
        def w(n):
            return u**len(factors(n,ps))/n
        assert w(g*x*y)==w(g)*w(x)*w(y)
        h=rng.randrange(1,10)
        E=a*rng.randint(1,h)
        F=b*rng.randint(1,h)
        assert F*x<=y*E*h and y*E<=F*x*h
        pairs+=1
        small+=min(x,y)<=32
        equal+=F==E
        nontrivial+=g>1
    print("ordered pairs, small ratio, equal centers, shared prime",pairs,small,equal,nontrivial)


def prime_powers():
    mu,ps=mobius_table(20000)
    trials=terms=0
    for u,P in [(0.68,{2,7}),(1,{3}),(1.36,{3,5,17})]:
        f=[0]
        pp={}
        for n in range(1,len(mu)):
            fac=factors(n,ps)
            f.append(0 if any(p in P for p,_ in fac) else u**len(fac))
            if len(fac)==1 and f[n]:
                pp[n]=fac[0][0]
        direct=[0.0]*len(f)
        for d,p in pp.items():
            for t in range(1,(len(f)-1)//d+1):
                if t%p:
                    direct[t*d]+=f[t]*u*log(d)
                    terms+=1
        for n in range(1,len(mu)):
            assert abs(direct[n]-f[n]*log(n))<1e-10
            trials+=1
    print("weighted log identities, exact powers",trials,terms)


def bounds():
    n=0
    for i,j,k in product(range(26),range(26),range(1,25)):
        u=Q(25+i,50)
        t=Q(25+j,50)
        a=Q(k,100)
        e=Q(1,100000)
        whole=u*(Q(1,2)+e)
        long=a-1+whole
        X= -u/2+u*e+t*u
        Y= a-u/2+u*e+t*(u-1)
        assert whole+long==a-1+u*(1+2*e)
        assert whole+long+X+Y<=2*a-2+2*u*(1+2*e)
        n+=1
    print("block exponents",n)


def finite():
    split()
    prime_powers()
    bounds()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(506,'WeightsForTwoDivisors')
