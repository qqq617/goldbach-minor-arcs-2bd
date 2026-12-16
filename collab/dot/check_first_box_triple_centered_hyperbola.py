"""Exact local centered hyperbola transforms and CRT sign coordinates."""
from collections import Counter
from itertools import product
from math import gcd


def check():
    counts=Counter()
    for p in (3,5,7,11):
        U=range(1,p)
        for mu,a,b in product(U,range(p),range(p)):
            f=Counter()
            for h,n in product(U,repeat=2):
                base=(a*h+b*n)%p
                f[base]-=1
                for v in U:
                    f[(base+v+mu*h*n*pow(v,-1,p))%p]+=p-1
            rhs=(p*p*((p-1)*int(a*b%p==mu)-1)) if a and b else 0
            assert all(f[k]-f[p-1]==(rhs if k==0 else 0) for k in range(p-1))
            counts["local_transforms"]+=1
    d,s,t=5,7,11
    Q=d*s*t
    A=13
    for x,v,w in product((1,2,3,9,13,17,23),repeat=3):
        assert gcd(x*v*w,Q)==1
        for p in (d,s,t):
            fac=pow(Q//p,-1,p)
            a,b=(-v*fac)%p,(-w*fac)%p
            mu=A*pow(x,-1,p)*fac**2%p
            assert (a*b%p==mu)==((x*v*w-A)%p==0)
            counts["crt_signs"]+=1
    print(dict(counts),"exact checks")
if __name__=="__main__":
    check()

