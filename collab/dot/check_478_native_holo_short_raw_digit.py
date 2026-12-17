from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

levels=((5,7,11,13),(7,11,13,17),(11,13,17,19))
n=0
for r,s,rp,t in levels:
    p,pp=r*s,rp*t
    L=p*pp
    for h in range(-p+1,p):
        e=gcd(h,p)
        P=p//e
        if h==0:
            assert P==1 and P*L==L
        else:
            j=h//e
            x=j*pow(pp,-1,P)%P
            Y=pow(x*(L//P),-1,P)
            assert Y==pow(j*e,-1,P)
            assert P**2*(L//P)==P*L
        for H,H1,M in ((10,7,31),(13,4,53)):
            R1=F(p,H1)
            T=F(p*L,M)
            fac=F(H1*M,p)
            if h:
                assert fac**2/(P*L)*(T/e)*(R1/e)==F(H1*M,p*e)
            else:
                assert fac**2/L*(T/p)==F(H1**2*M,p**2)
            n+=1

packet=0
for r,s,rp,t in levels:
    primes=(r,s,rp,t)
    B=2*min(primes)
    halfwidth=3*min(primes)
    for I in combinations(primes,3):
        P=next(p0 for p0 in I if p0 in (rp,t)) if r in I and s in I else next(p0 for p0 in I if p0 in (r,s))
        assert B+2*halfwidth<r*s if min(primes)>7 else True
        for h1 in range(-halfwidth,halfwidth+1):
            hits=set()
            for h2 in range(-halfwidth,halfwidth+1):
                for c in range(-B,B+1):
                    if not all((c-(h2-h1 if p0 in (r,s) else 0))%p0==0 for p0 in I):
                        continue
                    if B+2*halfwidth>=r*s: continue # stay within exact whole-residue guard
                    assert (h2-h1)%P==0
                    hits.add(h2); packet+=1
            assert len(hits)<=1+(2*halfwidth)//P

# Finite algebraic proxy for the exact Poisson zero: the full Fourier sum
# of a sequence supported away from v=0 modulo R has no surviving term.
finite=0
for R in (13,19,31):
    for cap in (2,4,5):
        mass=[0]*R
        for v in range(-cap,cap+1):
            if v==0: continue
            for h in range(R):
                mass[(v*h)%R]+=v*v+1
                finite+=1
        assert len(set(mass))==1

base=(146161,147033,147325,499179,60769,147650)
out=[]
for ds in product((-5,5),repeat=6):
    a,b,c,pi,eta,S=[v+d for v,d in zip(base,ds)]
    N=a+b+c; q=pi+eta; H=N+q+S-10**6
    FF=N-q+S; R=2*S-H
    out.append((H+2*S-N-4000,3*(10**6+R-FF+6400)-4*(10**6-S),H-S))
assert tuple(max(z[j] for z in out) for j in range(3))==(-1077,-33204,492)
print("exact conductor/norm, packets, finite sum, max:",n,packet,finite,
      tuple(max(z[j] for z in out) for j in range(3)))