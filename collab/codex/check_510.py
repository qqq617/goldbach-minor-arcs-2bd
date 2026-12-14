"""A log grid determined by the actual least prime, and two positive weights."""
from fractions import Fraction as Q
from math import log, sqrt
from random import Random


def constants():
    k=Q(331,100)
    u=k/2
    q=Q(20480,20463)
    a=Q(123688,100000)
    w2=u*k
    assert q**256<a and a**8<w2
    wlog=1024*(1-1/q)
    assert wlog==Q(17,20)
    assert k-Q(1,2)-k*wlog==-Q(35,10000)
    assert Q(1,50)+(k+4*u)/2000-3*wlog/4<-Q(3,5)
    print('squared tilt, rigorous log lower bound, exponent',
          w2,wlog,k-Q(1,2)-k*wlog)


def grids():
    cases=0
    rng=Random(510)
    for ll in [100,1000,10000,100000,1000000,10000000]:
        # ll=log L. No exponentiation of L is required.
        lmax=ll-2*log(1+ll)
        for _ in range(4000):
            eta=rng.choice([.0002,.001,.01,.02,.09])
            t=rng.choice([0.,ll/2,ll,lmax,lmax-.5,lmax+.5,
                          rng.random()*ll,ll/2+rng.randrange(100)*log(2)])
            if t<=ll/2:
                y=ll/2
            elif lmax<t:
                y=lmax
            else:
                j=max(0,int((t-ll/2)/log(2)))
                y=ll/2+j*log(2)
                if t<=y:
                    j-=1
                    y=ll/2+j*log(2)
                assert ll/2-1e-8<=y<t and t-y<=log(2)+1e-8
            if eta*ll>=14*max(1.,ll-lmax):
                orig=3.31*min(ll/2,ll-t)+eta*ll
                coarse=3.31*(ll-y)+.75*eta*ll
                assert orig>=coarse
                cases+=1
    print('admissible log grids',cases)


def tilted_prefixes():
    rng=Random(510)
    k=3.31
    u=k/2
    w=sqrt(k*u)
    rows=big=0
    for _ in range(200):
        coefs=[]
        H=rng.random()*6
        for j in range(50):
            primes=rng.sample((2,3,5,7,11,13,17,19,23,29,31,37,41,43,47),
                              rng.randrange(1,10))
            vals=[(1,1)]
            for p in primes:
                vals+=[(p*d,-a) for d,a in vals]
            D=rng.randrange(1,650)
            a=sum(a for d,a in vals if d<=D)
            n=len(primes)
            wt=rng.random()
            coefs.append((wt,n,a))
            rows+=1
            big+=n>H
        lhs=sum(m*abs(a) for m,n,a in coefs if n>H)
        rhs=sum(m*k**n for m,n,a in coefs)*sum(m*u**n*a*a for m,n,a in coefs)
        assert lhs*w**H<=sqrt(rhs)+1e-10
    print('prefix rows, above threshold',rows,big)


def finite():
    constants()
    grids()
    tilted_prefixes()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(510,'AdaptingToTheLeastPrime')
