#!/usr/bin/env python3
"""Exact finite tests for conductor projection, nonunit Gauss and composite floors."""
from fractions import Fraction as F
from itertools import combinations,product
from math import gcd,prod
from collections import defaultdict

def ds(n):
    return [b for b in range(1,n+1) if n%b==0]
def mu(n):
    v=n;ans=1
    for p in range(2,n+1):
        if p*p>v:break
        if v%p==0:
            v//=p;ans=-ans
            if v%p==0:return 0
    return -ans if v>1 else ans
def U(d):
    return [x for x in range(d) if gcd(x,d)==1]
def sheaf(d,e,x,n):
    su=[u for u in U(d) if (u-x)%e==0]
    out=[F(0)]*d
    for u in su:out[n*u%d]+=F(1,len(su))
    return out
def red(v):
    # For general composite d, the cyclotomic quotient by Phi_d is symbolic:
    # construct Phi_d successively by dividing X^d-1 over all proper divisors.
    d=len(v)
    p=poly[d]
    w=list(v)
    for k in range(len(w)-1,len(p)-2,-1):
        z=w[k]
        if z:
           for j,u in enumerate(p):w[k-(len(p)-1)+j]-=z*u
    return w[:len(p)-1]
def pdiv(a,b):
    q=[0]*(len(a)-len(b)+1)
    for k in range(len(q)-1,-1,-1):
        q[k]=a[k+len(b)-1]
        for j,x in enumerate(b):a[k+j]-=q[k]*x
    assert not any(a)
    return q
poly={}
mds=(4,8,9,12,16,18,20,24,27,36,45,60,72,81,96,120)
for d in range(1,601):
    a=[0]*(d+1);a[0]=-1;a[d]=1
    for v in range(1,d):
        if d%v==0:a=pdiv(a,poly[v])
    poly[d]=a

projections=gauss=units=space=0
for d in mds:
 for f in ds(d):
   c=d//f
   # Local CRT factorization of the exact conductor inclusion-exclusion:
   # expansion coefficients for quotient means match tensor-factor differences.
   pp=[]
   dd=d
   for p in range(2,d+1):
       if dd%p:continue
       pe=1;pa=1
       while dd%p==0:dd//=p;pe*=p
       while f%(pa*p)==0:pa*=p
       pp.append((p,pe,pa))
   co={1:1}
   for p,pe,pa in pp:
       opts=((1,1),) if pa==1 else ((pa,1),(pa//p,-1))
       co={k*t:w*v for k,w in co.items() for t,v in opts}
   assert co=={e:mu(f//e) for e in ds(f) if mu(f//e)}
   for n in (-15,-12,-8,-4,-3,-1,1,2,3,4,5,8,12,18):
      for x in U(d)[:3]:
         prod_abs=F(1)
         for p,pe,pa in pp:
            pu=n*pow(d//pe,-1,pe)
            a=sheaf(pe,pa,x,pu)
            if pa>1:
                b=sheaf(pe,pa//p,x,pu)
                a=[h-j for h,j in zip(a,b)]
                if n%(pe//pa):assert not any(red(a))
                # A difference of normalized finite means has L1 <=2.
                bound=2 if n%(pe//pa)==0 else 0
            else:
                bound=F(p,p-1)*F(gcd(n,pe),pe)
                cr=sum(b*mu(pe//b) for b in ds(pe) if n%b==0)
                assert abs(F(cr,len(U(pe))))<=bound
            prod_abs*=bound
         assert prod_abs<=prod(F(2*p,p-1) for p,_,_ in pp)*F(gcd(n,c),c)
         projections+=1
   for y in range(-2*d,2*d+1):
      rr=sum(mu(sc)*mu(sf) for sc in ds(c) for sf in ds(f)
             if gcd(sf,c)==1 and not y%(sf*sc))
      assert rr==int(gcd(y,d)==1)
      units+=1

def lp(x,p):
    if x%p==0:return 0
    return 1 if pow(x,(p-1)//2,p)==1 else -1
def p4(x):
    return 0 if x%2==0 else (-1)**((x-1)//2)
def p8(x):
    return 0 if x%2==0 else (-1)**((x*x-1)//8)
tests={3:lambda x:lp(x,3),4:p4,5:lambda x:lp(x,5),7:lambda x:lp(x,7),8:p8,
       12:lambda x:p4(x)*lp(x,3),15:lambda x:lp(x,3)*lp(x,5),24:lambda x:p8(x)*lp(x,3)}
for f,chi in tests.items():
 for c in (1,2,3,4,6,8,9,10,12,15,20,24):
    d=f*c
    for nu in range(-2*d,2*d+1, max(1,d//15)):
       if nu==0:continue
       lhs=[0]*d;rhs=[0]*d
       for x in U(d):lhs[nu*x%d]+=chi(x)
       for b0 in ds(c):
           t=c//b0
           if gcd(b0,f)>1 or nu%t:continue
           coeff=mu(b0)*chi(b0)*t*chi(nu//t)
           for x in range(f):rhs[(c*x)%d]+=coeff*chi(x)
       assert red([a-b for a,b in zip(lhs,rhs)])==[0]*(len(poly[d])-1)
       gauss+=1
for sf in (1,2,3,7):
    fs=range(sf,10*sf+1,sf)
    dd=[(F(a,f),f,a) for f in fs for a in U(f)]
    for (x,f,a),(xx,ff,aa) in combinations(dd,2):
       v=abs(x-xx);v=min(v,1-v)
       assert v>=F(sf,f*ff)
       space+=1

C=S0=F('.1900');mx={}
sets=[(".29989",".300185"),(".28995",".29005"),(".5624",".5625"),
      (".2899",".2903"),("0",".0054"),("0",".00275"),("0",".023"),
      ("0",".0100"),("0","1")]
num=0
for s,z,q,B,b,g,h,l,ic in product(*(map(F,t) for t in sets)):
    num+=1
    K=(s/2,z+q+s-1)[int(ic)]
    W=z-g;Y=h+B-b;L=2*s+b-B-h+K+l
    base=(s+K-B+l)/2-3*b/2-2*g
    a=(W-s-L)/4
    E=base+a+l+3*max(0,Y-s)/4
    D=base+a+l/2+(L-3*K-l)/4
    floor=(s+L)/4-W+(C+S0)/4
    floorD=(s+L)/4-W+C/4+S0/2-K/4
    mid=(L-2*W+S0-K)/4
    vals={'large':base-C/2,'E':E,'D':D,'E floor':E+floor,'D floor':D+floor,
          'D K floor':D+floorD,'D K mid':D+mid}
    for k,v in vals.items():mx[k]=max(mx.get(k,-100),v)
want={'large':'-.00849','E':'-.0086175','D':'-.027414375','E floor':'-.01636625',
      'D floor':'-.0297025','D K floor':'-.019725625','D K mid':'-.044796875'}
assert all(mx[k]==F(v) for k,v in want.items())
print("finite projections, imprimitive Gauss, unit allocations, spaced fractions:", projections,gauss,units,space)
print(num,'exact corners:',{k:str(v) for k,v in mx.items()})
