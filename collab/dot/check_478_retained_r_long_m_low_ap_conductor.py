#!/usr/bin/env python3
"""Exact finite primitive Gauss/convolution audits for #478 low AP conductors."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import gcd, lcm

@lru_cache(None)
def pf(n):
    out=[]
    p=2
    while p*p<=n:
        e=0
        while n%p==0: n//=p;e+=1
        if e:out.append((p,e))
        p+=1
    if n>1:out.append((n,1))
    return tuple(out)

@lru_cache(None)
def divs(n):
    D=[1]
    for p,e in pf(n):D=[d*p**j for d in D for j in range(e+1)]
    return tuple(D)

def mu(n): return 0 if any(e>1 for _,e in pf(n)) else (-1)**len(pf(n))
def units(n): return [x for x in range(1,n+1) if gcd(x,n)==1]

def chars(d):
    U=units(d)
    phi=len(U)
    H={1}
    rows=[{1:0}]
    while len(H)<phi:
        a=next(u for u in U if u not in H)
        powers=[1,a]
        while powers[-1] not in H: powers.append(powers[-1]*a%d)
        m=len(powers)-1
        rows=[{h*powers[j]%d:(R[h]+j*t)%phi for h in H for j in range(m)}
              for R in rows for t in range(phi)
              if m*t%phi==R[powers[-1]]]
        H=set(rows[0])
    assert len(rows)==phi
    return [r for r in rows
            if all(any((x-1)%(d//p)==0 and r[x] for x in U) for p,_ in pf(d))]

@lru_cache(None)
def root_for(m):
    P=m+1
    while pf(P)!=((P,1),): P+=m
    r=next(z for z in range(1,P) if pow(z,m,P)==1 and
           all(pow(z,m//p,P)!=1 for p,_ in pf(m)))
    return P,r

gauss=0
for d in range(3,28):
    U=units(d);phi=len(U)
    for ch in chars(d):
        for g in range(d,min(72,5*d)+1,d):
            m=lcm(g,phi)
            P,r=root_for(m)
            R=pow(r,m//g,P)
            S=pow(r,m//phi,P)
            Rd=pow(R,g//d,P)
            tau=sum(pow(S,-ch[x],P)*pow(Rd,x,P) for x in U)%P
            for k in range(-g,g+1):
                direct=sum(pow(S,-ch[x%d],P)*pow(R,(k*x)%g,P) for x in units(g))%P
                rhs=0
                for e in divs(g//d):
                    if gcd(e,d)!=1:continue
                    b=g//(e*d)
                    if k%b or gcd(k//b,d)!=1:continue
                    rhs+=mu(e)*b*tau*pow(S,ch[(k//b)%d]-ch[e%d],P)
                assert direct==rhs%P,(d,g,k)
                gauss+=1

@lru_cache(None)
def lam(C,n):
    v0=1
    for p,e in pf(n):
        x=(p%7)-2
        v,w=1,x
        for _ in range(2,e+1):v,w=w,x*w-(C%p!=0)*v
        v0*=w
    return v0

joins=0
for C,u,w,v,D2 in product((1,5,7,12,25),range(1,7),range(1,8),range(1,4),(1,2,5)):
    B=u*w
    an=lambda b:((7*b+v)%11)-5
    be=lambda m:((9*m+D2)%13)-6
    direct=sum(an(v*x)*be(D2*v*y)*lam(C,x*y//B)
               for x in range(1,16) for y in range(1,21) if x*y%B==0)
    switched=0
    for bx in divs(B):
        by=B//bx
        for t in range(1,min(15//bx,20//by)+1):
            if gcd(t,C)!=1:continue
            L=sum(an(v*bx*t*x)*lam(C,x) for x in range(1,15//(bx*t)+1)
                  if gcd(t*x,by)==1)
            R=sum(be(D2*v*by*t*y)*lam(C,y) for y in range(1,20//(by*t)+1))
            switched+=mu(t)*L*R
    assert direct==switched
    joins+=1

cnt=0
for a,d,b,c in product(range(1,33),range(1,33),range(1,25),range(1,10)):
    if mu(a)==0 or a%c:continue
    a0=a//gcd(a,d)
    assert gcd(a,b*d)==gcd(a,d)*gcd(a0,b)
    D0=d*d//gcd(a,d)
    assert all(D0%p==0 for p,_ in pf(d))
    assert gcd(a0,D0)==1 and a0*gcd(c,d)<=a
    cnt+=1

base=[146161,147033,147325,499179,60769,147650]
scale=10**6;theta=Q(7,64); y=Q(100000,scale); limit=Q(10000,scale)
M={}
def keep(k,e): M[k]=max(M.get(k,Q(-100)),e)
for signs in product((-5,5),repeat=6):
    a,b,c,pi,eta,s=[Q(x+u,scale) for x,u in zip(base,signs)]
    n=a+b+c;q=pi+eta;f=n-q+s;h=n+q+s-1;r=2*s-h
    keep('Beta no-wrap',y-r)
    for spec,Z in (('Maaß',Q(0)),('Holomorphic',Q(185000,scale))):
        for g in (Q(0),f):
            E=h+2*s-n+theta*f+limit+(Q(1,2)-theta)*(y-r)
            keep(spec,E+max(0,g+y-s+theta*Z))
            keep(spec+' moving mark',E-s/2+max(0,(g+y-s)/2))
            keep(spec+' switched L0/U',g+y-2*s+2*theta*Z)
            if Z:keep('Holomorphic small original Z',g+y-(1-2*theta)*Z)
assert M['Maaß']*64*scale==-154386
assert M['Holomorphic']*64*scale==-102522
assert M['Maaß moving mark']*64*scale==-4879346
assert M['Holomorphic moving mark']*64*scale==-4879346
assert M['Maaß switched L0/U']*64*scale==-10691136
assert M['Holomorphic switched L0/U']*64*scale==-8101136
assert M['Holomorphic small original Z']*64*scale==-1041936
assert M['Beta no-wrap']*64*scale==-3017792
print("exact:",gauss,"primitive/induced additive Gauss rows;",joins,
      "marked true-beta convolution joins;",cnt,"squarefree arithmetic cases; 64 corners")
for label,E in M.items(): print(label,E,float(E))
