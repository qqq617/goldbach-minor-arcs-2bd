#!/usr/bin/env python3
"""Exact Selberg-mask and rational corner checks for Type I odd-R comparison."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

def mob(n):
    out=1
    for p in range(2,n+1):
        if n%p==0:
            n//=p
            if n%p==0:
                return 0
            out=-out
    return out

def residue(poly, monic):
    cur=list(poly)
    for k in range(len(cur)-1,len(monic)-2,-1):
        v=cur[k]
        for i,a in enumerate(monic):
            cur[k-len(monic)+1+i]-=v*a
    return cur[:len(monic)-1]

def exact_div(poly,monic):
    cur=list(poly)
    quo=[0]*(len(cur)-len(monic)+1)
    for k in range(len(cur)-1,len(monic)-2,-1):
        v=cur[k]
        quo[k-len(monic)+1]=v
        for i,a in enumerate(monic):
            cur[k-len(monic)+1+i]-=v*a
    assert not any(cur)
    return quo

@lru_cache(None)
def cyclotomic(n):
    p=[-1]+[0]*(n-1)+[1]
    for d in divisors(n)[:-1]:
        p=exact_div(p,cyclotomic(d))
    return tuple(p)

def equal(left,right,M):
    return not any(residue([left[i]-right[i] for i in range(M)],cyclotomic(M)))

def kl(a,b,c,M):
    if c==1: return Counter({0:1})
    return Counter(((M//c)*(a*t+b*pow(t,-1,c)))%M
                   for t in range(1,c) if gcd(t,c)==1)

def finite():
    selberg_n=bad_mask_n=0
    for R in (3,5,9,15,25,27,45):
        for a,b in product(range(R),repeat=2):
            dset=divisors(gcd(gcd(a,b),R))
            s=Counter()
            t=Counter()
            for D in dset:
                for i,v in kl(1,(a//D)*(b//D),R//D,R).items():
                    s[i]+=D*v
                for i,v in kl(a//D,b//D,R//D,R).items():
                    t[i]+=mob(D)*D*v
            assert equal(s,kl(a,b,R,R),R)
            assert equal(t,kl(1,a*b,R,R),R)
            selberg_n+=2
        for D,h in product(divisors(R),range(R)):
            e=gcd(h,D)
            L=D//e
            R0=R//D
            actual=[x for x in range(R) if h*x%D==0]
            model=[L*t for t in range(e*R0)]
            assert actual==model
            assert Counter((x//L)%R0 for x in actual)==Counter({y:e for y in range(R0)})
            bad_mask_n+=1
    return selberg_n,bad_mask_n

def lifted():
    nforward=nsecond=0
    for R,u,b in ((9,5,2),(15,7,2),(27,5,2),(45,7,2)):
        c=u*R
        for D in divisors(R):
            R0=R//D
            for h in list(range(-9,0))+list(range(1,10)):
                if h%u==0: continue
                e=gcd(h,D)
                L=D//e
                h0=h//e
                for x0 in range(e*R0):
                    for z in range(1,u):
                        nu=D
                        bu,br=pow(b,-1,u),pow(b,-1,R)
                        x=(L*x0+R*((z-L*x0)*pow(R,-1,u)%u))%c
                        Xr=(br*x0)%R0
                        Xu=(bu*e*pow(D,-1,u)*z)%u
                        X=Xr+R0*((Xu-Xr)*pow(R0,-1,u)%u)
                        # Both first and second CRT charts use a genuine divisible lift.
                        a=(nu*pow(u,-1,R))%R
                        aa=(x*br*h*pow(u,-1,R))%R
                        assert a%D==aa%D==0
                        assert ((a//D)*(aa//D)-h0*Xr*pow(u,-2,R0))%R0==0
                        assert (nu*z*h*bu*pow(R,-2,u)-h0*Xu*pow(R0,-2,u))%u==0
                        nforward+=1
                        for Dp in divisors(R0):
                            ep=gcd(Dp,h0)
                            Lp=Dp//ep
                            if x0%Lp: continue
                            R1=R0//Dp
                            assert X%Lp==0
                            assert ((X//Lp)-br*(x0//Lp))%R1==0
                            assert (X//Lp-Xu*pow(Lp,-1,u))%u==0
                            if gcd(h0,D//e)!=1: raise AssertionError()
                            assert gcd(ep,D//e)==1
                            assert gcd(h0//ep,(D*Dp)//(e*ep))==1
                            nsecond+=1
    return nforward,nsecond

def powers():
    keys=("J0 diag","J0 second floor",
          "zero diag small","zero small E1","zero small E2","zero small E3","zero small E4",
          "zero large E1","zero large E2",
          "even two adj shifts","even two adj zero","even one adj shifts","even one adj zero",
          "all U same long","all U same short")
    mx={k:F(-2) for k in keys}
    for q,n,p,j in product(map(F,(".5624",".5625")),map(F,(".28995",".29005")),
                           map(F,(".262265",".26306")),(0,1)):
        sigma,f,h=q-p,n-p,2*q+n-p-1
        w=j*f
        start=h-(sigma+f)/2-2*w
        r=F(".025")
        ell_ratios=(0,sigma+w-n,
                    0,n+w-p-sigma,n+2*h+2*w-p-2*sigma,sigma+h+2*w-n-p,
                    r+3*h+3*w-n-p,
                    n-p-2*r,sigma+w-p-r,
                    h-p-w,sigma-p-h,
                    2*h+n/2-p-sigma-w,n/2-p,
                    2*h-p-n/2-2*w,w-n/2-p-h)
        for key,wgt in zip(keys,ell_ratios):
            mx[key]=max(mx[key],start+wgt/2)
    return mx

if __name__=="__main__":
    print("Selberg/inverse tests, exact right-mask fibers:", finite())
    print("lifted two-step CRT records:",lifted())
    p=powers()
    assert max(p.values())<0
    print("corner maxima:",{k:float(v) for k,v in p.items()})
