#!/usr/bin/env python3
"""Exact reduced-e CRT, lcm masks and exponent check."""
from fractions import Fraction as F
from itertools import product
from math import gcd

def ds(n): return [d for d in range(1,n+1) if n%d==0]

def mu(n):
    p,s=2,1
    while p*p<=n:
        if n%p==0:
            n//=p
            if n%p==0: return 0
            s=-s
        p+=1
    return -s if n>1 else s

def key(u,d,b,x,qa,qb,A):
    h=gcd(x,d)
    e,r,x2=d//h,b*h,x//h
    assert gcd(x2,u*e)==1 and (b*x-r*x2)%u==0
    assert (gcd(qa*qb,u*d*b)==1)==(gcd(qa*qb,u*e*r)==1)
    if gcd(qa*qb,u*d*b)==1:
        old=(x*(A*pow(qa,-1,u*d)-pow(qb,-1,u*d)))%(u*d)
        new=(x2*(A*pow(qa,-1,u*e)-pow(qb,-1,u*e)))%(u*e)
        assert old==h*new
    return e,r,x2

N=0
for u,beta in product((3,5,7,11),(1,2,4,6,8,9,10,12,15,18,24,27,30,36)):
    if gcd(u,beta)>1: continue
    masks=[ds(beta), [d for d in ds(beta) if d<=4], [d for d in ds(beta) if d%2]]
    for mask in masks:
        left={}
        for d in mask:
            for x in range(u*d):
                if x%u==0: continue
                k=key(u,d,beta//d,x,13,17,11)
                left[k]=left.get(k,0)+mu(beta//d)
                N+=1
        right={}
        for e in ds(beta):
            r=beta//e
            z=sum(mu(r//h) for h in ds(r) if e*h in mask)
            for x in range(u*e):
                if gcd(x,u*e)==1: right[e,r,x]=z
        assert all(left.get(k,0)==right.get(k,0) for k in set(left)|set(right))
        if mask==ds(beta):
            assert {k:z for k,z in right.items() if z}=={(beta,1,x):1 for x in range(u*beta) if gcd(x,u*beta)==1}
print("signed gcd-reduction checks:",N)
corners=list(product(map(F,(".28995",".29005")),map(F,(".29989",".300185")),map(F,(".5624",".5625"))))
v=[]
low,high=F(".284"),F(".2972")
for z,s,q in corners:
    h=z+s+q-1
    v.append((2*(high-s),s+h-2*z,q-z-low,2*(high-s)+2*h-s))
b=tuple(max(row[i] for row in v) for i in range(4))
assert b==(F("-.00538"),F("-.12708"),F("-.01145"),F("-.00039"))
assert b[0]+F(".005285")==F("-.000095")
print("exact exponent maxima:",[float(x) for x in b])
beta_small=F(".2944")
b_v=max(beta_small+2*z+2*q-2 for z,s,q in corners)
b_floor=max(z+3*s+3*q-3 for z,s,q in corners)
assert (b_v,b_floor)==(F("-.0005"),F("-.121895"))
print("independent physical beta shell:",float(b_v),float(b_floor))
