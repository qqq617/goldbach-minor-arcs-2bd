"""Exact finite sign/CRT checks for the primitive rank-two rewrite."""
from collections import Counter
from itertools import product
from math import gcd


def units(q):
    return [i for i in range(q) if gcd(i,q)==1]


def centered(x,q):
    return (x+q//2)%q-q//2


def test():
    d,s,t=5,7,11
    Q=d*s*t
    U=units(Q)
    cases=Counter()
    for w in (1,2,3,13,17):
        for a,b in ((1,1),(-2,1),(0,2),(2,0)):
            k=a*t-b*s
            direct=Counter((v+r-w*k*pow(v*r,-1,Q))%Q for v,r in product(U,repeat=2))
            rhs=Counter()
            for v,x in product(U,repeat=2):
                y1,y2=centered(x,d*s),centered(x,d*t)
                assert (y1-y2)%d==0
                r=w*pow(v*x,-1,Q)%Q
                assert gcd(r,Q)==1
                z=(v+r-a*y1*t+b*y2*s)%Q
                assert z==(v+r-w*k*pow(v*r,-1,Q))%Q
                rhs[z]+=1
            assert direct==rhs
            cases["grouped_signs"]+=1
            for p in (s,t):
                if k%p:
                    continue
                # The factor at the unique prime p is independent of w mod p.
                wt=[(w+j*(Q//p))%Q for j in range(p)]
                for wp in wt:
                    if gcd(wp,Q)==1:
                        assert Counter((v+r-wp*k*pow(v*r,-1,Q))%Q
                            for v,r in product(U,repeat=2))==direct
                        cases["constant_local_zero_mode"]+=1
    for p in (d,s,t):
        tot=Counter((v+z*pow(v,-1,p))%p for v,z in product(units(p),repeat=2))
        last=tot[p-1]
        assert tuple(tot[j]-last for j in range(p-1))==(1,)+(0,)*(p-2)
        cases["principal_mean"]+=1
    print(dict(cases),"exact arithmetic; Poisson identities proved in the note")


if __name__=="__main__":
    test()

