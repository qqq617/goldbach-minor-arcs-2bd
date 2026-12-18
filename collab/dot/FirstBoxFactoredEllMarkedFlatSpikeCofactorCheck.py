#!/usr/bin/env python3
"""Exact shared-gcd/weight checks and finite Gauss checks for the cofactor proof."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, isqrt, pi, cos, sin, sqrt

def U(q): return [x for x in range(q) if gcd(x,q)==1]
def e(a,q):
    t=2*pi*(a%q)/q
    return complex(cos(t), sin(t))
def mu(n):
    if any(n%(p*p)==0 for p in range(2,isqrt(n)+1)): return 0
    k=0
    for p in range(2,n+1):
        if n%p==0 and all(p%a for a in range(2,isqrt(p)+1)): k+=1
    return (-1)**k
def T(n): return F(mu(n)*n,len(U(n)))
def divs(n): return [d for d in range(1,n+1) if n%d==0]

cnt=[0]*6
A,be,kap=19,17,13
for f,j,q,m in product(range(1,6),range(1,6),(3,4,5,7,8),range(1,9)):
    w=f*j*q*m
    if gcd(A*be*kap,w)>1: continue
    C=A*pow(be,-1,w)%w
    Cq=A*pow(be,-1,q)%q
    assert C%q==Cq
    for c1,vp in product(range(-5,6),range(1,6)):
        if not c1: continue
        assert (gcd(f*c1,w)==f)==(gcd(c1,j*q*m)==1)
        assert (gcd(j*vp,w//f)==j)==(gcd(vp,q*m)==1)
        for y in U(w)[:12]:
            x=C*pow(y,-1,w)%w
            assert c1*x*pow(kap,-1,w)%(q*m)==c1*x*pow(kap,-1,q*m)%(q*m)
            assert x%q==Cq*pow(y,-1,q)%q
            cnt[0]+=1

# Primitive complex character at 5 checks conjugations, and primitive
# quadratic characters at the other example conductors check induced Gauss.
for q,m in product((3,4,5,7,8),range(1,15)):
    w=q*m
    def chi(x):
        a=x%q
        if gcd(a,q)>1: return 0
        if q==4: return 1 if a==1 else -1
        if q==8: return 1 if a in (1,7) else -1
        if q==5: return [0,1,1j,-1j,-1][a]
        return 1 if pow(a,(q-1)//2,q)==1 else -1
    tq=sum(chi(x)*e(x,q) for x in U(q))
    P={x:F((5*x*x+3*x)%11,7) for x in U(w)}
    Pav=sum(P.values())/len(P)
    P={x:val-Pav for x,val in P.items()}
    for a in U(w)[:9]:
        tau=sum(chi(x)*e(a*x,w) for x in U(w))
        rhs=mu(m)*chi(m)*tq*complex(chi(a)).conjugate()
        assert abs(tau-rhs)<2e-8
        cnt[1]+=1
    beta=sum(complex(y)*complex(chi(x)).conjugate() for x,y in P.items())/w
    # Finite multiplicative coefficient of the inverse-p table, a=1.
    actual=sum(complex(chi(p)).conjugate()*sum(complex(y)*e(x*pow(p,-1,w),w)
                    for x,y in P.items())/w for p in U(w))/len(U(w))
    assert abs(actual-beta*mu(m)*chi(m)*tq/len(U(w)))<2e-8
    cnt[2]+=1

for m,y,v in product(range(1,32),range(-13,14),range(1,12)):
    if not y: continue
    a=sum(mu(l) for l in divs(gcd(m,y)))
    b=sum(mu(s) for s in divs(gcd(m,v)))
    assert a*b==int(gcd(y,m)==1 and gcd(v,m)==1)
    for l,s in product(divs(gcd(m,y)),divs(gcd(m,v))):
        lam=lcm(l,s)
        assert m%lam==0 and l*s*lam*gcd(l,s)==(l*s)**2
        other=m//lam
        assert T(m)==(T(lam)*T(other) if gcd(lam,other)==1 else 0)
        cnt[3]+=1
    cnt[4]+=1

for p in (2,3,5,7,11):
    for chi_p,X in product((-1,0,1),(F(1,2),F(1,3),F(1,5))):
        den=1-chi_p*X
        factor=1-F(p,p-1)*chi_p*X
        assert den*(factor/den)==factor
        assert den*(1/den)==1
        cnt[5]+=1

mx={}
for z,s,q,b,g in product(*[(F(a),F(b)) for a,b in (
 ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'),
 ('0','.0054'),('0','.00275'))]):
    Fp=z+s-q
    E=q/4+s-3*z/4
    vals={
      'high J0 lower':Fp-F('.0056')-g,
      'full j, B=.3052':E-3*F('.3052')/4,
      'short j, B=.2997':E-3*F('.2997')/4-F('.0082')/2,
      'true p beyond w': z-s,
    }
    for k,t in vals.items():
        if k=='high J0 lower': mx[k]=min(mx.get(k,F(100)),t)
        else: mx[k]=max(mx.get(k,F(-100)),t)
expected={'high J0 lower':'.018990','full j, B=.3052':'-.0055525',
          'short j, B=.2997':'-.0055275','true p beyond w':'-.009840'}
for k,v in expected.items(): assert mx[k]==F(v),(k,mx[k],F(v))
print("finite arithmetic checks:",cnt)
print("exponent ledger:",{k:float(v) for k,v in mx.items()})
