"""Prime products for an odd mode, multiplicities and exclusion in 501."""
from fractions import Fraction as Q
from math import prod,log,sin,pi,exp
from cmath import exp as cexp
from check_500 import primes
from check_493 import ds
from check_488 import mobius
from random import Random


def rad(c):
    return prod(primes(c))


def power_mask():
    coarse=fine=rows=0
    rng=Random(1102)
    for c in range(2,48001):
        r=rad(c)
        a=c//r
        for T in [1,2,7,19,51]:
            X=rng.randrange(5,70)
            if a<=T:continue
            if max(primes(a))>X:
                assert any(p>X and c%(p*p)==0 for p in primes(c))
                coarse+=1
                continue
            j=1
            for p in sorted(primes(a)):
                while (a//j)%p==0 and j<=T:j*=p
            assert T<j<=T*X and j*rad(j)<=(T*X)**2
            assert c%(j*rad(j))==0 and set(primes(j))==set(primes(j*rad(j)))
            fine+=1
        rows+=1
    print('rows, large squares, small repeated-factor witnesses',rows,coarse,fine)


def masks():
    rng=Random(9223)
    inc=exc=hits=zeros=0
    P=(3,5,11,13,17,23,29,37,41)
    bands=[P[:3],P[3:6],P[6:]]
    for _ in range(5000):
        n=rng.randrange(1,400,2)
        c=rng.randint(2,50000)*rng.choice([1,11*41,65,7,9,121])
        L=rng.uniform(log(c),log(c)+140)
        t=pi*n/L
        D=rng.choice(([],bands[0],bands[1]+bands[2]))
        ps=primes(c)
        left=abs(sum(mobius(d)*cexp(-1j*t*log(d)) for d in ds(c)))
        right=prod(2*abs(sin(t*log(p)/2)) for p in ps)
        assert abs(left-right)<2e-10
        wt=prod(0 if p in D else exp(1)*2*abs(sin(t*log(p)/2)) for p in ps)
        missing=not any(c%p==0 for p in D)
        assert abs(wt-exp(len(ps))*left*missing)<5e-8
        if missing:inc+=1
        else:exc+=1
        for p in ps:
            assert 2*abs(sin(t*log(p)/2))<=min(2,t*log(p))+1e-11
            hits+=1
        empty=[all(c%p for p in B) for B in bands]
        assert int(sum(empty)>=2)==sum(empty[i] and empty[j] for i in range(3)
                                        for j in range(i))-2*int(all(empty))
        zeros+=int(sum(empty)>=2)
    print('masked products kept, removed, prime bounds, fewer than two hits',inc,exc,hits,zeros)


def losses():
    count=0
    for i in range(1,301):
        d=Q(i,3300)
        h=d/1000
        for j in range(121):
            m=Q(j,150)
            assert m+d/20-(1-d/8)*(m+d)<-4*d/5
            assert m+d/20+1-d-m-1<-4*d/5
            assert m+d/20-m-d<-4*d/5
            assert 12*h<=d/50
            count+=1
    a=Q(13,10)
    assert 4/pi<float(a)
    assert 1-Q(1,20)-(1+a)*Q(19,100)>Q(1,2)
    print('logarithmic margins',count)


def finite():
    power_mask()
    masks()
    losses()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(501,'RemovingFactorsAtOddFrequencies')
