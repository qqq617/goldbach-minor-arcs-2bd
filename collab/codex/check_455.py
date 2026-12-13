"""Finite checks of level raising, reduced phases, axes, and the large divisor bound."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd


def phases():
    stats=Counter()
    for (a,b),s,t in product(((1,1),(2,3),(3,2),(3,5),(5,3)),(7*11,11*13),(17*19,19*23)):
        q=b*s*t
        for v in range(1,38):
            if gcd(v,s*t)!=1:continue
            for r in range(-6,7):
                if not r:continue
                d=gcd(r*v,b*s)
                assert d in (1,b)
                p=b*s//d
                n=(r*v//d)*pow(a*t,-1,p)%p
                assert gcd(n*(q//p),p)==1
                phase=pow(n*(q//p),-1,p)
                assert (phase-a*pow(r*v,-1,p))%p==0
                if b==1: tag='equal'
                elif v%b==0:tag='aux | v'
                elif r%b==0:tag='aux | r'
                else:tag='full'
                stats[tag]+=1
    print('phase families',dict(stats))
    assert len(stats)==4


def axes():
    n=0
    for (a,b),s,t in product(((1,1),(2,3),(3,2)),(35,55),(77,91)):
        if gcd(a*t,b*s)>1:continue
        H=12
        for v in range(1,34):
            if gcd(v,s*t)>1:continue
            rows=Counter((a*t*i-b*s*j)//v
                         for i,j in product(range(-H,H+1),repeat=2)
                         if (a*t*i-b*s*j)%v==0)
            for k in range(-40,41):
                rem=v*k*pow(a*t,-1,b*s)%(b*s)
                sol=[i for i in range(-H,H+1) if i%(b*s)==rem
                         and abs(a*t*i-v*k)<=b*s*H]
                assert rows[k]==len(sol)
                n+=1
    print('axes included',n)


def finite():
    phases()
    axes()
    count=0
    for H,v in product((1,13,46,139),range(1,199)):
        if v<H:continue
        for D in (1,2,16,32,65,103,4000):
            b=min(Q(H),Q(D))
            assert b*(1+Q(H,D*v))*(Q(1,H)+Q(1,D*v))<=4
            count+=1
    print('large-divisor inequalities',count)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(455,'SignedShortAverage')
