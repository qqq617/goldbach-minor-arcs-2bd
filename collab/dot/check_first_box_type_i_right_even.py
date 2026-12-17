#!/usr/bin/env python3
"""Exact B-reversal, composite gcd contraction and first-box margins."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd

def inv(x,m):
    return pow(x,-1,m) if m>1 else 0

def divs(n):
    return [d for d in range(1,n+1) if n%d==0]

def local():
    cn=sn=roots=reorder=0
    for u,r,b in ((5,3,2),(7,5,2),(5,9,2),(7,15,2),(11,27,2),(7,45,2)):
        c=u*r
        Bu=inv(b,u)*inv(r,u)**2%u
        hs=[h for h in range(-6,7) if h%u!=0]
        ts=[(t,1+((t*t+5*t+7)%5)) for t in range(1,2*r+3) if gcd(t,u)==1]
        for z,gamma in product(range(1,u),range(r)):
            opened=Counter()
            for h,(t,wt) in product(hs,ts):
                for a in range(1,u):
                    if (Bu*h*z*inv(a,u)*r+gamma*h*u-t)%c==0:
                        opened[a]+=wt
                        roots+=1
            reverse=Counter()
            for h,(t,wt) in product(hs,ts):
                if (t-gamma*u*h)%r==0:
                    reverse[Bu*r*h*z*inv(t,u)%u]+=wt
            assert opened==reverse
            cn+=1
            for d in divs(r):
                r0=r//d
                g0=gamma%r0
                e=gcd(g0,r0)
                r1=r0//e
                gamma0=g0//e
                lam=inv(u*gamma0,r1)
                zp=z*inv(b*d*e*e,u)%u
                assert gcd(lam,r1)==1
                filtered=Counter()
                reduced=Counter()
                for h,(t,wt) in product(hs,ts):
                    if gcd(h,r)!=d: continue
                    if (t-gamma*u*h)%r==0:
                        filtered[Bu*r*h*z*inv(t,u)%u]+=wt
                        assert t%(d*e)==0
                        assert gcd(t//(d*e),r1)==1
                    if t%(d*e): continue
                    h0=h//d
                    s=t//(d*e)
                    if (h0-lam*s)%r1==0:
                        reduced[inv(r1,u)*zp*h0*inv(s,u)%u]+=wt
                assert filtered==reduced
                sn+=1
        for d in divs(r):
            r0=r//d
            counts=Counter(g%r0 for g in range(r))
            assert set(counts.values())=={d}
            for e in divs(r0):
                r1=r0//e
                gs=[g//e for g in range(r0) if gcd(g,r0)==e]
                got=[inv(u*g,r1) for g in gs]
                want=[a for a in range(r1) if gcd(a,r1)==1]
                assert sorted(got)==want
                reorder+=len(got)
    return cn,sn,roots,reorder

def corners():
    names=("physical F0 diagonal","offdiag first","offdiag second","offdiag third",
           "offdiag fourth","wrap first","wrap second","same U/R pairing","cross U/R pairing")
    out={n:F(-2) for n in names}
    for q,n,p,t in product(map(F,(".5624",".5625")),map(F,(".28995",".29005")),
                           map(F,(".262265",".26306")),(0,1)):
        sigma,f,h=q-p,n-p,2*q+n-p-1
        w=t*f
        x=h-(sigma+f)/2-2*w
        rs=(0,n+w-p-sigma,n+2*h+2*w-p-2*sigma,
            sigma+h+2*w-n-p,3*h+3*w-n-p,n+h+w-p-2*sigma,
            n+3*h+w-p-2*sigma,n/2-p,h+n/2-p-sigma)
        for name,b in zip(names,rs):
            out[name]=max(out[name],x+b/2)
    assert max(out.values())<0
    return out

if __name__=="__main__":
    print("Exact transforms, local gcd cases, roots, quotient fibers:",local())
    print("Rational corner maxima:",{k:float(v) for k,v in corners().items()})
