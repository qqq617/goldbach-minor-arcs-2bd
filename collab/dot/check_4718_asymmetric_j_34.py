"""Exact finite checks for the independent 47.18 application of peer criterion J."""
from fractions import Fraction
from itertools import product
from math import gcd


def corners():
    rows = []
    for nu, pi, eta, d in product((266975, 267177), (498325, 498527),
                                   (61649, 61851), (211499, 215501)):
        q = pi + eta
        sigma = q - d
        f = nu - d
        h = 2 * q + f - 1_000_000
        rows.append((f, 133600-f, 2_000_000-3*(nu+sigma),
                     sigma-h-eta, sigma+eta-2*h, 2*nu-3*h, eta, sigma-eta))
        assert 529000 <= q <= 562500
    minima = tuple(map(min, zip(*rows)))
    assert minima == (51474, 77922, 151832, 110594, 57862, 5052, 61649, 282824)
    assert min(Fraction(minima[3]), Fraction(minima[4], 4),
               Fraction(minima[5], 4)) == 1263
    return len(rows), minima


def lifting():
    n = shared = 0
    for c,b,v,w,j1,j2 in product(range(2,11),range(2,10),range(1,8),range(1,8),
                                  (-3,-1,1,2),(-4,-1,1,3)):
        if gcd(c*b,v*w) != 1:
            continue
        delta = j1*w-j2*v
        for x0 in range(1,c):
            if gcd(c,x0) > 1:
                continue
            inv = pow(v*w,-1,c*b)
            phases = {(x0+c*i)*delta*inv % (c*b) for i in range(b)}
            if delta%b == 0:
                power = (b*(x0*(delta//b)*pow(v*w,-1,c)%c)) % (c*b)
                assert phases == {power}
            else:
                stride = gcd(b,delta)
                assert len(phases) == b//stride
                assert phases == {(next(iter(phases))+c*stride*i)%(c*b)
                                  for i in range(b//stride)}
            n+=1
            shared+=int(gcd(c,b)>1)
    assert shared
    return n, shared


def reduced_differences():
    n=0
    for v,w,j1,j2 in product(range(1,17),range(1,17),(-3,-1,1,2),(-4,-1,1,3)):
        a,beta=gcd(v,j1),gcd(w,j2)
        s,t=v//a,w//beta
        i,j=j1//a,j2//beta
        R=gcd(s,t)
        s1,t1=s//R,t//R
        delta=i*t1-j*s1
        if not delta:
            continue
        for b in range(1,10):
            if gcd(b,v*w)>1 or (j1*w-j2*v)%b:
                continue
            assert delta%b==0
            d0=gcd(R,delta//b)
            Q=(R//d0)*s1*t1
            k=delta//(b*d0)
            assert gcd(k,Q)==1
            assert Fraction(j1*w-j2*v,b*v*w)==Fraction(k,Q)
            for c in range(2,10):
                assert (gcd(c,v*w)==1)==(gcd(c,a*beta*d0)==gcd(c,Q)==1)
            n+=1
    return n

if __name__ == "__main__":
    print("full parent corners and margins:", corners())
    print("lift identities / shared c,b:", lifting())
    print("reduced rational and unit masks:", reduced_differences())



def direct_axis():
    A=10**6
    X,Y,W,PI,E=(186035,186237),(266975,267177),(273431,273633),(498325,498527),(61649,61851)
    for x,p,e in product(X,PI,E):
        def interval(t):
            assert t<250000
            z=500000-2*t
            return 4*t+e+2*p+z-1999800,min(t-e-200,999800-3*t-e-z)
        lo,hi=interval(x); lo2,hi2=interval(x+e)
        assert lo<0<hi and lo2<hi and 3*hi2>p
        assert 3*165608<=p-1500 and p<=2*249264
    expected={"A":(20124,11971,52932), "C":(80,18451,104652),
              "J":(17711,77923,151835,110594,57863,5055)}
    for name,Ds,ns in [("A",(165608,185000),Y),("C",(185000,211500),W),
                       ("J",(211500,249264),Y)]:
        rows=[]
        for n,p,e,d in product(ns,PI,E,Ds):
            q=p+e;l=d+(e if name!="J" else 0)
            f=n-l;h=2*q+f-A;s=q-l
            assert 529000<=q<=562500 and n>133600 and 0<f<133600 and 3*(n+s)<2*A
            rows.append((f,s-2*h,2*n-3*h) if name!="J" else
                        (f,133600-f,2*A-3*(n+s),s-h-e,s+e-2*h,2*n-3*h))
        assert tuple(map(min,zip(*rows)))==expected[name]
    return expected


if __name__ == "__main__":
    print("direct D-axis bypass:", direct_axis())
