#!/usr/bin/env python3
"""Exact finite checks for the independent Type-I input-gcd split."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, lcm

@lru_cache(None)
def div(n):
    return tuple(i for i in range(1,n+1) if n%i == 0)

@lru_cache(None)
def units(n):
    return tuple(i for i in range(n) if gcd(i,n) == 1)

@lru_cache(None)
def mu(n):
    return 1 if n == 1 else -sum(mu(d) for d in div(n)[:-1])

def rem(v, g):
    v = list(v)
    while len(v) >= len(g):
        a = v[-1]
        k = len(v)-len(g)
        for j,b in enumerate(g):
            v[k+j] -= a*b
        assert v.pop() == 0
    return tuple(v)

def quo(v, g):
    v = list(v)
    out = [0]*(len(v)-len(g)+1)
    for k in range(len(out)-1,-1,-1):
        a = v[k+len(g)-1]
        out[k] = a
        for j,b in enumerate(g):
            v[k+j] -= a*b
    assert not any(v)
    return tuple(out)

@lru_cache(None)
def cyc(n):
    pol = [-1]+[0]*(n-1)+[1]
    for d in div(n)[:-1]:
        pol = quo(pol,cyc(d))
    return pol

mask_n = 0
assign_n = 0
partition_n = 0
for R in (1,3,5,9,15,21,25,27,45,75,105):
    for h, nu in product(range(-9,10),repeat=2):
        if not h or not nu:
            continue
        g = gcd(R, h*nu)
        for G in (1,2,3,4,5,6,8,11,16,25,36,76):
            assert sum(sum(mu(d//a) for a in div(d) if a>=G)
                       for d in div(g)) == (g>=G)
            mask_n += 1
        for d in div(R):
            if gcd(d,R//d)>1 or mu(d)==0:
                continue
            assert sum(mu(gcd(s,t)) for s,t in product(div(d),repeat=2)
                       if lcm(s,t)==d and h%s==nu%t==0) == (h*nu%d==0)
            assign_n += 1
        if gcd(g,R//g)==1 and mu(g):
            s=gcd(g,h); t=g//s
            assert h%s==nu%t==0 and gcd(h//s,t)==1
            assert gcd((h//s)*(nu//t),R//g)==1
            partition_n += 1

crt_n = 0
for u,R in product((5,7,11),(3,9,15,21,27,33,45)):
    if gcd(u,R)>1:
        continue
    c=u*R
    for d in div(R):
        if not mu(d) or gcd(d,c//d)>1:
            continue
        C=c//d
        for s,t in product(div(d),repeat=2):
            if lcm(s,t)!=d:
                continue
            w=gcd(s,t)
            # h=s and nu=-t suffices to test the signed product CRT.
            M=-s*t
            for X in units(c)[::max(1,len(units(c))//3)]:
                for a in units(c):
                    z=pow(C,-1,d)*a % d if d>1 else 0
                    y=pow(d,-1,C)*a % C
                    at_c=(a+M*X*pow(a,-1,c))%c
                    at_C=(y-w*pow(d,-1,C)*X*pow(y,-1,C))%C
                    assert at_c==(C*z+d*at_C)%c
                    crt_n += 1

inverse_n = 0
for c in range(1,34):
    for nu,h in product(range(-6,7), range(-5,6)):
        if not h:
            continue
        for X in units(c)[:3]:
            poly=[0]*c
            for a in units(c):
                poly[(a+nu*h*X*pow(a,-1,c))%c]+=1
            for f in div(gcd(gcd(nu,h),c)):
                C=c//f
                for a in units(C):
                    e=(nu//f)*a+(h//f)*X*pow(a,-1,C)
                    poly[f*(e%C)]-=mu(f)*f
            assert not any(rem(poly,cyc(c)))
            inverse_n += 1

lift_n = 0
for R in range(1,121):
    for R1 in div(R):
        assert F(len(units(R)),R*len(units(R1)))<=F(1,R1)
        assert all(sum(x%R1==y for x in units(R))==len(units(R))//len(units(R1))
                   for y in units(R1))
        lift_n += 1

# Direct normalization check with rational dyadic proxies, not fitted powers.
ratios_n = 0
N,P,V,H = map(F,(202,103,307,71))
for rho,b,D,d,s,t,f in product((1,3),(1,2),(1,3),(1,3,15),(1,3,5,15),(1,3,5,15),(1,5)):
    if lcm(s,t)!=d:
        continue
    w=gcd(s,t)
    S=V/b
    Sp=S*t/d
    Hp=H/(D*s*f)
    R1=V/(rho*D*d*f)
    C1=N*R1
    B=N*P*(V/rho)*(V*H)**2
    diag=C1**2*(Sp*Hp)**2/(t**4*R1*B)
    vol=Sp**3*Hp*(Sp*Hp)**2/(t**4*R1*B)
    assert diag == (N/P)/(b**2*D**3*f**3*d**5*w**2)
    assert vol == V*H*rho**2/(N*P*b**5*D**2*f**2) * F(t,d**4*s**3)
    assert vol <= V*H*rho**2/(N*P*b**5*D**2*f**2*d**3)
    ratios_n+=1

G=F('0.0015')
corners=list(product((F('.5624'),F('.5625')),(F('.28995'),F('.29005')),
                     (F('.262265'),F('.26306')),(F(0),F('.00155'))))
out=[[],[],[]]
for q,n,p,rho in corners:
    sig=q-p; h=2*q+n-p-1
    out[0].append(h-sig/2-2*G-2*rho)
    out[1].append(3*h/2-n-G-rho)
    out[2].append(2*h-sig/2-(n-p)/2-2*n-rho)
assert list(map(max,out))==list(map(F,('-0.0003325','-0.0623725','-0.43849')))
print("exact masks, assignments, small partitions:",mask_n,assign_n,partition_n)
print("exact CRT, inverse Selberg, unit lifts, ratios:",crt_n,inverse_n,lift_n,ratios_n)
print("enclosing normalized powers:",*[float(max(v)) for v in out])
