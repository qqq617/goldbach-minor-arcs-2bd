"""Short centered divisor weights against full-shift characters, note 492."""
from fractions import Fraction as Q
from math import gcd,lcm,prod
from itertools import product,combinations
from random import Random


def powerset(s):
    for k in range(1+len(s)):
        for t in combinations(s,k):
            yield frozenset(t)


def records():
    rng=Random(492)
    n=m=0
    for ps in ((2,3,5,7),(2,3,5,7,11,13),(7,11,13,17,19,23,29)):
        for _ in range(12):
            values={s:rng.randint(-37,37) for s in powerset(ps)}
            coeff={s:sum((-1)**(len(s)-len(t))*values[t] for t in powerset(s))
                   for s in powerset(ps)}
            for s in powerset(ps):
                assert abs(coeff[s])<=37*2**len(s)
                for t in (0,2,3,len(s)):
                    ans=sum(coeff[r] for r in powerset(s) if len(r)<=t)
                    assert abs(ans)<=37*3**len(s)
                    if t>=len(s):assert ans==values[s]
                    n+=1
            for h in range(1,101):
                assert sum(c for s,c in coeff.items() if h%prod(s)==0)==values[frozenset(p for p in ps if not h%p)]
                m+=1
    print('record truncations and divisibility tests',n,m)


def lcm_counts():
    n=t=overlap=0
    rng=Random(4920)
    for _ in range(65000):
        A=rng.randrange(2,110)
        g=rng.choice((1,2,3,4,5,6,7,8,9,10,11))
        if gcd(g,A)>1:continue
        R=rng.choice((1,2,3,5,6,10,14,15,21,30,42,70))
        k=rng.choice((1,5,7,11,13,17,19,25,35))
        if gcd(R*g*A,k)>1:continue
        j=rng.randrange(1,150)
        l=lcm(R//gcd(R,g),j//gcd(j,g))
        lk=lcm(R//gcd(R,g),j*k//gcd(j*k,g))
        assert lk==l*k
        overlap+=gcd(j,R*g*k)>1
        for z in (l,l*k,lk+1,rng.randrange(1,1000)):
            assert ((g*z)%R==0 and (g*z)%(j*k)==0)==(z%lk==0)
            assert ((g*z)%R==0 and (g*z)%j==0)==(z%l==0)
            t+=1
        n+=1
    assert lcm(3,2*3)!=3*lcm(3,2)  # the new factor must avoid the record
    print('lcm rows, overlapping rows, actual tests',n,overlap,t)


def principal():
    n=0
    for q in (3,4,6,8,9,10,12,15,16,18,20,27,45):
        for l,k in product((1,2,3,4,5,6,9,10,12,15),(2,3,4,5,7,11)):
            if gcd(q,k)!=1:continue
            period=l*k*q
            s=sum(gcd(t,q)==1 for t in range(l*k,period+1,l*k))
            r=sum(gcd(t,q)==1 for t in range(l,period+1,l))
            assert s==Q(r,k)
            n+=1
    assert Q(1,9)-Q(39,300)==-Q(17,900)
    assert Q(1,9)-Q(39,300)+Q(1,1000)<-Q(17,1000)
    print('principal periods',n)


def finite():
    records()
    lcm_counts()
    principal()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(492,'MarkedCharacterCenter')
