#!/usr/bin/env python3
"""Exact native primitive/shallow descendant and deep zero-tag tests."""
from fractions import Fraction as F
from itertools import product
from math import gcd

def ds(n):return [a for a in range(1,n+1) if n%a==0]
def norm(h,u,T,E):return max(F(abs(h),T),F(abs(u),E))
def cross(v,w):return v[0]*w[1]-v[1]*w[0]
def skill(R,Z,a,T,E,B):
    HB=(B*T).__floor__(); UB=(B*E).__floor__()//a
    out=[]
    for j in range(-UB,UB+1):
        u=a*j; h0=-HB+(Z*u+HB)%R
        out.extend((h,u) for h in range(h0,HB+1,R) if (h,u)!=(0,0))
    return sorted(out,key=lambda v:(norm(*v,T,E),v))

rays=rank2=verticals=grid=0
for R,Z,f,T,E in product((5,7,11,15),(0,1,2,3),(6,10,14,21),(3,6),(4,9)):
    if gcd(R,f)>1:continue
    for r0,xi in product(range(-8,9),range(1,5)):
        if gcd(r0,f)!=1 or gcd(r0,xi)!=1 or (r0+f*xi*Z)%R:continue
        v=(-r0,f*xi);B=norm(*v,T,E)
        assert gcd(*v)==1 and v[1]%f==0
        base=skill(R,Z,1,T,E,B)
        assert v in base
        if base[0][1]%f:
            assert cross(base[0],v)!=0
            rank2+=1
        for a in ds(f):
            desc=skill(R,Z,a,T,E,B)
            assert v in desc
            if not any(cross(v,w) for w in desc):
                assert desc[0] in (v,(-v[0],-v[1]))
                rays+=1
            assert v[1]%a==0
            verticals+=1

for R in (35,77,143):
    for xi in range(-2*R,2*R+1):
        found=[]
        for q in (5,7,11,13):
            if R%q:continue
            vals={F((R//q)*j*xi,R)%1 for j in range(q)}
            found.append(len(vals)>1)
        assert all(found)==(gcd(xi,R)==1)
        if xi==0:assert not all(found)
        grid+=1

for C,s,x,y in (('.6360',0,'-.0057425','-.00564875'),
                  ('.9360',1,'-.0057150','-.00562125')):
    c=F(C);S=F('.299890')
    assert F('.1208425')+(c+F('.675')-(6+s)*S-F('.0180'))/4==F(x)
    assert F('.1543425')+(c+F('.0360')-F('1.311965')-s*S)/4==F(y)
assert (F('.936')+F('.290050'))/2==F('.613025')
print(rays,rank2,verticals,grid)
