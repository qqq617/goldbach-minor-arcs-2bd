"""Right quotient averaging with both multiple restrictions, 487."""
from itertools import product
from math import gcd
from fractions import Fraction as Q
from collections import Counter


def spacing():
    count=0
    for G in (1,2,3,5,8,11,16,31):
        for v in range(1,120):
            for a in range(1,v+1):
                if v%a:continue
                ws=[w for w in range(G,2*G) if gcd(w,v)==1]
                f={w:a*pow(v,-1,w)%w for w in ws}
                assert all(x==pow(v//a,-1,w) for w,x in f.items())
                for w in ws:
                    bounds=[]
                    for t,x in f.items():
                        if t==w:continue
                        d=abs(x*w-f[w]*t)
                        d=min(d,w*t-d)
                        assert d*4*G*G>=w*t
                        bounds.append((w*t+2*d-1)//(2*d))
                    # Round each geometric-progression bound upward.
                    for J in (1,G,G*G,4*G*G):
                        total=J+sum(min(J,B) for B in bounds)
                        assert total<=J+4*G*G*(1+len(ws).bit_length())
                        count+=1
    print('separation and row sums',count)


def restrictions():
    count=0
    for s,t,H in product(range(7,19),range(7,19),(2,4,7)):
        m=gcd(s,t)
        r=s//m
        z=t//m
        col=Counter(i*z-j*r for i,j in product(range(-H,H+1),repeat=2) if i*j)
        for kappa in range(1,24):
            if gcd(kappa,r*t)!=1:continue
            K=1
            while K<=2*H*max(r,z):
                total=sum(x*x for k,x in col.items() if K<=abs(k)<2*K and k%kappa==0)
                assert total<=(1+2*H//max(r,z))*(2*H)*min(1+2*H//kappa,1+4*K//r)
                if total:assert kappa<2*K
                count+=1
                K*=2
    print('restricted difference blocks',count)


def costs():
    from random import Random
    rng=Random(487)
    count=0
    for _ in range(40000):
        s=rng.randint(100000,300000)
        h=rng.randint((7*s+24)//25,s)
        f=rng.randint(0,(25*h)//32)
        b=rng.randint(0,f)
        v=s-b
        g=rng.randint(0,f-b)
        a=rng.randint(0,v)
        z=rng.choice([0,v-a,rng.randint(0,g+v-a)])
        d=rng.choice([0,h+s-a,rng.randint(0,h+s-a)])
        alpha=min(-32*z,max(-32*z-32*g,32*a-32*v))+7*z
        beta=max(7*d-32*h,7*d-32*max(a,d))
        assert alpha<=max(-32*g,25*(a-v)) and beta<=0
        assert alpha+beta<=-32*g
        assert (g+b-f)*64+7*(f-g-b)<=0
        count+=1
    print('pairs of columns',count)


def exponent(n,s,q):
    return 5*s+2*q-2+max(0,Q(1,2)-3*s)+max(0,2*n+s-1)


def finite():
    spacing()
    restrictions()
    costs()
    for x,y in ((410,200),(423,207),(435,160)):
        n,s,q=Q(x,1000),Q(y,1000),Q(9,16)
        f=n+s-q
        h=f+2*q-1
        E=exponent(n,s,q)
        assert E==2*h+3*s-2*n+max(0,Q(1,2)-3*s)+max(0,f+h-s)
        assert E+f==n+6*s+q-2+max(0,Q(1,2)-3*s)+max(0,2*n+s-1)
        assert 32*f<=25*h and 7*s<=25*h
        print('old and new at',n,s,q,(E+f)/2,E/2)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(487,'AveragingRightQuotients')
