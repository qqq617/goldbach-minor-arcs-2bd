"""Exact v-axis partial reversal, actual zero-free g profile, and corner bounds."""
from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import gcd, pi

def er(q,x):
    if q==1:
        return 1
    return exp(2j*pi*(x%q)/q)

def crt(a,m,b,n):
    return a if n==1 else a+m*((b-a)*pow(m,-1,n)%n)

checks=0
for u,p,R,l,A,q,k in product((13,17),(5,),(7,11),(2,3,4),(19,),(23,),
                              (1,-3,5,7,11,35,55)):
    r=p*R;c=u*r
    if gcd(l*A*q,c)!=1:
        continue
    t=A*k*pow(q,-1,c)
    gs=(-2,-1,1,2)
    ws={-2:0.3,-1:1.0,1:0.9,2:0.2}
    W=[sum(ws[g]*er(r,-b*g) for g in gs) for b in range(r)]
    il=pow(l,-1,c)
    for v in (1,p,R,r):
        r0=r//v
        ram=sum(er(v,A*k*z) for z in range(v) if gcd(z,v)==1)
        lhs=er(c,-t*il)/r*sum(
              W[b]*er(r,b*u*il)*sum(
                 er(r,il*(-b*y+t*pow(y,-1,r))) for y in range(r) if gcd(y,r)==1
              ) for b in range(0,r,v))
        rhs=0j
        for g in gs:
            d=u-l*g
            if gcd(d,r0)!=1:
                continue
            x=crt(-A*il,u*v,A*g*pow(d,-1,r0) if r0>1 else 0,r0)
            rhs+=ws[g]*er(c,k*x*pow(q,-1,c))
        assert abs(lhs-rhs*ram/v)<1e-7
        checks+=1

co=((".259950",".260050"),(".199815",".200060"),("0",".002620"),
    (".499950",".500000"),(".499950",".500000"),(".062450",".062500"),
    (".062450",".062500"))
C=tuple(product(*(tuple(map(F,p)) for p in co)))
ans={}
for n,d,a,pi,po,ei,eo in C:
    P=d+a; J=eo-a; R=po-d; I=ei-a+pi-d; S=J+R
    H=P+I+S+n-1; FF=n-P; K=H+I; B=2*n+2*I+S
    val=lambda m:(J if m&1 else 0)+(R if m&2 else 0)
    assert FF<J and FF<R and P<n
    for v,lam in product((1,2,3),range(4)):
        if lam&~v:
            continue
        Lambda=val(lam); L=2*n+S-val(v)
        M=FF if v==3 else 0
        E=2*H if lam==0 else 2*H-J if lam==1 else H
        base=Lambda+(L+M+E)/2+I-B
        for j,z in enumerate((base+n+S-Lambda,base+I+(K-Lambda)/2)):
            idx=v,lam,j
            ans[idx]=max(ans.get(idx,-100),z)
assert tuple(max(z for ix,z in ans.items() if ix[2]==j) for j in (0,1))==(
      F("-.0273575"),F("-.0134475"))
print(checks,"finite signed reversals and",len(C),"exact corners")
