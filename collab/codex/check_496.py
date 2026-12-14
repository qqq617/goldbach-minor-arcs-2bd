"""Quotient markers, their multiplicities and interval endpoints in 496."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import prod,log
from random import Random


def real_hits():
    bands=(((3,5),(7,)),((11,13),(17,19)),((23,),(29,31)),((37,41),(43,)))
    primes=sum((sum(b,()) for b in bands),())
    rng=Random(1496)
    rows=n=common=excess=0
    for _ in range(8000):
        factors=rng.sample(primes,rng.randint(2,9))
        y=prod(factors)*rng.choice((1,2,47,47**2,53,47*53))
        j=prod(p for p in factors if rng.randrange(5)==0)*rng.choice((1,1,2,47))
        k=rng.choice((1,47,53,47*53))
        def records(z):
            return [[sum(z%p==0 and j%p!=0 for p in block) for block in b]
                    for b in bands]
        def choose(res):
            return [(i,next(k0 for k0,c in enumerate(l) if c))
                for i,l in enumerate(res) if any(l)][:2]
        def value(res):
            return Q((j+k+sum((7+i)*(2+z)*u for i,l in enumerate(res)
                               for z,u in enumerate(l)))%17-8,8)
        def core(z):
            return int(z%(j*k)==0)-Q(int(z%j==0),k)
        ref=records(y)
        want=value(ref)*core(y) if len(choose(ref))==2 else Q(0)
        rhs=Q(0)
        for i,i2 in combinations(range(4),2):
            for z,z2 in product(range(2),repeat=2):
                for p,p2 in product(bands[i][z],bands[i2][z2]):
                    a=p*p2
                    if y%a:continue
                    h=y//a
                    n+=1
                    if j%p==0 or j%p2==0:
                        common+=1
                        assert h%j and core(h)==0
                        excess+=int(core(y)!=0)
                    if not core(h):continue
                    rec=records(h)
                    rec[i][z]+=1
                    rec[i2][z2]+=1
                    assert ref==rec
                    if choose(rec)==[(i,z),(i2,z2)]:
                        rhs+=value(rec)*core(h)/(rec[i][z]*rec[i2][z2])
        assert rhs==want
        rows+=1
    assert excess>0
    print('weighted rows, choices, shared markers, order-sensitive choices',
          rows,n,common,excess)


def squares():
    n=c=0
    for p,a1,j1,h in product((3,5,7,11),range(1,17),range(1,22),range(1,180)):
        a=a1*p
        j=j1*p
        if h%j:continue
        assert (a*h)%(p*p)==0
        n+=1
        c+=int(h%(p*p)==0)
    print('common-prime square rows and higher powers',n,c)


def exponents():
    rng=Random(31496)
    for _ in range(20000):
        d=Q(rng.randint(1,3333),10000)
        q=Q(2,3)-d-Q(rng.randint(0,1000),10000)
        v=1-q-d*rng.randint(0,1000)/2000
        assert v>=Q(1,3)+d/2
        assert 2*v/3+Q(1,9)+d/24<v-d/10
        assert 1-q-Q(1,4)>=Q(1,12)
    n=0
    for A in (8,19,50,145,262):
        for b,u in product(range(1,A+1),repeat=2):
            x=log(b+.5)-log(u)
            assert 1/(3*A)<=abs(x)<2*log(2*A)
            assert (x>0)==(u<=b)
            n+=1
    print('Burgess margins and exact integer cutoffs',20000,n)


def finite():
    real_hits()
    squares()
    exponents()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(496,'MarkingOutsideTheModulus')
