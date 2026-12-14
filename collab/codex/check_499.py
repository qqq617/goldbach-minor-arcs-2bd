"""Odd Fourier formula for the complete divisor product in 499."""
from fractions import Fraction as Q
from math import log,sin,cos,pi,prod
from cmath import exp
from functools import lru_cache
from check_493 import ds
from check_488 import mobius


@lru_cache(maxsize=None)
def overlap(M):
    # Count the ordered equal differences by hand.
    diff=[0]*(2*M-1)
    for i in range(M):
        for j in range(M):diff[i-j+M-1]+=1
    assert diff==[M-abs(j) for j in range(1-M,M)]
    den=sum(a*a for a in diff)
    assert 3*den==2*M**3+M
    W=[Q(sum(x*y for x,y in zip(diff,diff[k:])),den) for k in range(2*M-1)]
    assert W[0]==1 and all(0<w<=1 for w in W)
    return W


def kernels():
    n=0
    for M in range(2,33):
        W=overlap(M)
        for j in range(137):
            z=2*j/137-1
            total=abs(sum(exp(pi*1j*a*z) for a in range(M)))**4*3/(2*M**3+M)
            terms=1+2*sum(w*cos(pi*t*z) for t,w in enumerate(W) if t)
            assert abs(total-terms)<5e-10 and total>=0
            n+=1
    print('nonnegative kernels',n)


def convolution(z,M):
    # Integrate the kernel term by term over [z-1,z].
    W=overlap(M)
    return .5+sum(w*(sin(pi*j*z)-sin(pi*j*(z-1)))/(pi*j)
                       for j,w in enumerate(W) if j)


def finite():
    kernels()
    n=repeated=jumps=0
    for c in range(2,1602):
        primes=[p for p in ds(c) if len(ds(p))==2]
        rad=prod(primes)
        M=3+c%9
        L=log(3000000)
        U=ds(c)[c%len(ds(c))] if c%3==0 else 7
        if c%U==0:jumps+=1
        if rad<c:repeated+=1
        W=overlap(M)
        direct=sum(mobius(d)*convolution(log(U/d)/L,M) for d in ds(c))
        assert sum(mobius(d) for d in ds(c))==0
        ans=0
        for j in range(1,len(W),2):
            t=pi*j/L
            lhs=sum(mobius(d)*exp(1j*t*log(U/d)) for d in ds(c))
            rhs=exp(1j*t*log(U))*prod(1-exp(-1j*t*log(p)) for p in primes)
            real=sin(t*(log(U)-log(rad)/2)+pi*len(primes)/2)*prod(
                2*sin(t*log(p)/2) for p in primes)
            assert abs(lhs-rhs)<1e-10 and abs(rhs.imag-real)<1e-10
            ans+=2/pi*W[j]*real/j
            n+=1
        assert abs(ans-direct)<1e-10
    print('rows, repeated powers, jumps, Euler products',1600,repeated,jumps,n)
    for i in range(1,3201):
        s=Q(i,2000)
        assert 3-3*(1+s)<-s/2 and s/4+1-(1+s)<-s/2
        assert Q(1,16)-Q(1,40)>0 and Q(1,16)+Q(1,40)<Q(1,10)
        assert Q(145,256)<Q(57,100)
    print('smoothing margins',3200)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(499,'OddFrequenciesOfThePrefix')
