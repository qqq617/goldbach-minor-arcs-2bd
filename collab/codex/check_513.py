"""Test a single sharp cut, and compare a two-step smoothing with its spectrum."""
from math import comb, factorial, log, pi, prod, sin, isqrt, gcd
from cmath import exp
from check_504 import mobius_table
from check_508 import powerset
from random import Random


def one_upper():
    mu,ps=mobius_table(15000)
    unique=merged=empty=0
    for c in range(2,15001):
        p=next(q for q in ps if not c%q)
        U=1+(37*c+123)%255
        H=max(p+1,11)
        s=prod(q for q in ps if q<H and c%q==0)
        ds=[x for t in range(1,isqrt(c)+1) if c%t==0
            for x in ([t] if t*t==c else [t,c//t])]
        ds=[x for x in ds if mu[x]]
        exact=sum(mu[d] for d in ds if d<=U)
        R={d//gcd(d,s) for d in ds if U<p*d and d<=U}
        paired=sum(mu[d] for d in ds if d%p and U<p*d and d<=U)
        assert exact==paired
        if len(R)==1:
            g=next(iter(R))
            assert exact==mu[g]*sum(mu[j] for j in ds if (s//p)%j==0 and
                                    U<p*g*j and g*j<=U)
            unique+=1
        elif not R:
            assert exact==0
            empty+=1
        else:
            merged+=1
    print('unique, multiple, empty',unique,merged,empty)


def step(x,a,h):
    # Survival function of the sum of six independent uniforms.
    t=3+3*(x-a)/h
    if t<=0:
        return 1.
    if t>=6:
        return 0.
    return 1-sum((-1)**j*comb(6,j)*max(t-j,0.)**6 for j in range(7))/factorial(6)


def coeff(n,a,h):
    x=2*pi*n
    return exp(1j*x*a)*(sin(x*h/6)/(x*h/6))**6


def spectral():
    rng=Random(513)
    cases=freq=0
    worst=0
    for _ in range(40):
        ps=rng.sample([3,5,7,11,13,17,19,23,29],rng.randrange(1,6))
        L=log(prod(ps))/.65
        a=rng.uniform(.1,.21)
        b=.45
        value=sum((-1)**len(d)*(step(log(prod(d))/L,b,.045)-step(log(prod(d))/L,a,.04))
                  for d in powerset(ps))
        total=0.
        for n in range(1,601):
            g=(coeff(n,b,.045)-coeff(n,a,.04))/(2j*pi*n)
            f=prod(1-exp(-2j*pi*n*log(p)/L) for p in ps)
            total+=2*(g*f).real
            freq+=1
        worst=max(worst,abs(total-value))
        assert abs(total-value)<1e-8
        cases+=1
    print('spectral samples, positive frequencies, worst error',cases,freq,'%.2g'%worst)


def finite():
    one_upper()
    spectral()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(513,'OneHardEndpointAndShortFrequencies')
