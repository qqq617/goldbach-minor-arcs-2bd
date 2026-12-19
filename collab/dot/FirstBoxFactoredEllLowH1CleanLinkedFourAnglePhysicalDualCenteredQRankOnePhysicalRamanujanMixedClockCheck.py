#!/usr/bin/env python3
"""Exact mixed-period stationary coordinate identities and power ledger."""
from fractions import Fraction as F
from itertools import product

def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def mul(a,b): return tuple(a*x for x in b)
def det(a,b): return a[0]*b[1]-a[1]*b[0]

coords=clocks=0
for q,f,z in product((5,7,11),(6,10,15,22),(-2,-1,0,2)):
    if f%q==0:continue
    Qp=q*13
    beta=(z*f*q+Qp,f*q)
    gamma=(z,1)
    assert det(beta,gamma)==Qp
    for j in range(q):
        tau=F(j,q)
        shift=(j-4,j+3)
        uL=sub(shift,mul(tau,beta))
        assert all(F(x).denominator==1 for x in uL)
        assert (tau*beta[1])%f==0
        for m,n,s1,rx,ry in product(range(-2,3),range(-2,3),(-3,0,2),(-2,0,3),(-1,1)):
            y=add(mul(m,gamma),mul(n,beta)); k=(rx,ry)
            Cy=(F(-7,4),0); Ck=sub((s1,0),Cy)
            yp=add(y,uL);kp=sub(k,shift);Cyp=add(Cy,shift);Ckp=sub(Ck,shift)
            K=sub(k,Ck);Y0=sub(mul(m,gamma),Cy)
            assert sub(kp,Ckp)==K and kp[1]+Cyp[1]==k[1]+Cy[1]
            assert sub(yp,Cyp)==add(Y0,mul(n-tau,beta))
            assert sub(add(yp,kp),(s1,0))==add(add(Y0,mul(n-tau,beta)),K)
            coords+=1

for d,Qp,nu,V,rho in product((18,30,54,84),(35,55,77),(-2,-1,1,2),(-3,-1,1,3),range(-8,9)):
    if nu==0:continue
    f=6;t=d//f
    if not t:continue
    A0=nu%d; M=3;inv=1
    m=F(rho+A0*M*inv*V,t)
    vals=[z for z in range(-30,31) if t*z-A0*M*inv*V==rho]
    assert vals==([int(m)] if m.denominator==1 and abs(m)<=30 else [])
    clocks+=1

S=F('.299890');T=F('1.311965');W=F('.289950');front=F('.1543425')
for c,expect in (('.5900',('-.0464800','-.0462425','-.0824650','-.045598125')),
                 ('.611025',('-.04122375','-.04098625','-.07720875','-.040341875'))):
    C=F(c)
    vals=(front+(C+F('.021')+F('.675')-W-6*S)/4,
          front-F('.134')/2+(C+F('.675')-6*S)/4,
          front-F('.134')/4+(C+F('.021')+F('.675')-7*S)/4,
          front-F('.134')/4+(C-2*S-T/2)/4)
    assert vals==tuple(F(x) for x in expect)
print(coords,clocks)
