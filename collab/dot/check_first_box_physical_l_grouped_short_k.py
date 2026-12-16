from fractions import Fraction
from itertools import product
from math import gcd, exp, pi
from collections import defaultdict

def labels(d, ell, s, t, gs, rr):
    Q=d*s*t
    for g,r in product(gs,rr):
        u=d+g*ell
        if g and r and u>0 and gcd(u*r,Q)==1 and gcd(g,d)==1:
            yield (g,u,r)

cnt=0;zero=0;nontriv_zero=0;nonzero=0
for A,d,ell,s,t,gs,rr in [
 (4830,19,1,29,31,range(1,9),list(range(-12,13))+[44,63]),
 (1018,23,-1,31,37,range(1,10),range(-20,21)),
 (690,29,3,37,41,range(1,9),range(-14,15)),
]:
    Q=d*s*t
    Z=list(labels(d,ell,s,t,gs,rr))
    classes=defaultdict(list)
    for g,u,r in Z:
        x=Fraction(A*g,u*r)
        b=x.denominator
        q=abs(u*r)//b
        qa=gcd(q,A); qg=q//qa
        assert A%qa==0 and g%qg==0 and (b*qa)%u==0
        assert (u-d)//ell==g and abs(r)*u==b*qa*qg
        classes[x%1].append((g,u,r))
    for (g,u,r),(gg,uu,rr) in product(Z,repeat=2):
        x=A*g*pow(u*r,-1,Q)%Q; y=A*gg*pow(uu*rr,-1,Q)%Q
        D=(x-y+Q//2)%Q-Q//2
        assert (D-A*pow(ell,-1,d)*(pow(r,-1,d)-pow(rr,-1,d)))%d==0
        L=D*u*uu*r*rr-A*(g*uu*rr-gg*u*r)
        assert L%Q==0
        if L==0:
            assert Fraction(A*g,u*r)-Fraction(A*gg,uu*rr)==D
            assert Fraction(A*g,u*r)%1==Fraction(A*gg,uu*rr)%1
            zero+=1
            nontriv_zero+=(g,u,r)!=(gg,uu,rr)
        else: nonzero+=1
        cnt+=1
assert nontriv_zero>0 and nonzero>0
print('Congruence/integer checks:',cnt,'zero',zero,'nondiagonal zero',nontriv_zero,'nonzero',nonzero)

# Exact uniqueness k=a t−b s at relevant finite supports.
for s,t,H in [(17,19,5),(29,31,11)]:
    P={}
    for a,b in product([k for k in range(-H,H+1) if k],repeat=2):
        k=a*t-b*s
        assert k and k not in P
        P[k]=(a,b)
print('Short k uniqueness passed')

zs=[.28995,.29005];ss=[.29989,.300185];qs=[.5624,.5625]
hi=max(z+s/2+2*q-1.5+.303/2 for z,s,q in product(zs,ss,qs))
hi_s=max(z+s+2*q-1.5 for z,s,q in product(zs,ss,qs))
off=max(1-2*q+.303-s for s,q in product(ss,qs))
assert max(abs(hi-.2166425),abs(hi_s-.215235),abs(off+.12169))<1e-12
print('Worst corner exponents:',hi,hi_s,off)

both=0; either=0; differ=0
for A,d,ell,s,t,gs,rr in [
 (4830,19,1,29,31,range(1,8),list(range(-8,9))+[44,63]),
 (1018,23,-1,31,37,range(1,8),range(-10,11)),
]:
    Q=d*s*t
    Z=list(labels(d,ell,s,t,gs,rr))
    for (g,u,r),(gg,uu,rr) in product(Z,repeat=2):
        x=A*g*pow(u*r,-1,Q)%Q; y=A*gg*pow(uu*rr,-1,Q)%Q
        dp1,dp2=d*s,d*t
        ds=(x-y+dp1//2)%dp1-dp1//2
        dt=(x-y+dp2//2)%dp2-dp2//2
        Ls=ds*u*uu*r*rr-A*(g*uu*rr-gg*u*r)
        Lt=dt*u*uu*r*rr-A*(g*uu*rr-gg*u*r)
        assert ds%d == dt%d == (A*pow(ell,-1,d)*(pow(r,-1,d)-pow(rr,-1,d)))%d
        assert Ls%dp1 == Lt%dp2 == 0
        if Ls==0 or Lt==0:
            assert Fraction(A*g,u*r)%1 == Fraction(A*gg,uu*rr)%1
            either+=1
        if Ls==Lt==0: both+=1
        if ds!=dt: differ+=1
assert either>=both>0 and differ>0
print('Two short coordinates: either-zero',either,'both-zero',both,'distinct reps',differ)

corner=[(2*h-s+(.303-f)/2,h+.303-s,2*h-s+(s-f)/2,h)
        for z,s,q in product(zs,ss,qs) for h in [z+s+q-1] for f in [z+s-q]]
mv=list(map(max,zip(*corner)))
assert max(abs(x-y) for x,y in zip(mv,[.1429175,.15555,.14151,.152735]))<1e-12
print('Two-coordinate corners:',mv)
