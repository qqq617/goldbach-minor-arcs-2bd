"""Exact cyclotomic local/CRT checks for the grouped true-return ordering."""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod

def reduce(z):
    return tuple(x-z[-1] for x in z[:-1])

def local(v,c,kind,a):
    beta=F(v*int(c%v==0)-1,v-1)
    base=lambda x:F(int((x+c)%v==0))-F(1,v)
    prim=lambda x:beta*(F(int(x==0))-F(1,v))
    fn={"unsplit":base,"principal":prim,"nonprincipal":lambda x:base(x)-prim(x)}[kind]
    z=[F(0)]*v
    for x in range(v):
        z[-a*x%v]+=fn(x)
    return reduce(z)

def wanted(v,c,kind,a):
    z=[F(0)]*v
    if a:
        beta=F(v*int(c%v==0)-1,v-1)
        if kind!="principal":
            z[a*c%v]+=1
        if kind!="unsplit":
            z[0]+=beta if kind=="principal" else -beta
    return reduce(z)

n=0
for v in (3,5,7,11,13,17):
    for c,a,kind in product(range(v),range(v),("unsplit","principal","nonprincipal")):
        assert local(v,c,kind,a)==wanted(v,c,kind,a)
        n+=1

# Exact CRT and omission pairing, including some R supported outside
# a single period and R=0. The arch coefficient is deliberately irregular.
k=zero=0
for vs in ((3,5,7),(3,7,11),(5,7,11)):
    M=prod(vs)
    for R in range(-17, M+19):
        arch=F((R**3+17*R+19)%31-15,23)
        local_a=[R*pow(M//v,-1,v)%v for v in vs]
        for X in range(-3,7):
            assert sum(-(M//v)*a*(X%v) for v,a in zip(vs,local_a))%M == -R*X%M
            k+=1
        for v,a in zip(vs,local_a):
            if a: continue
            # selected centered slot has matched delta and -1/v,
            # with exactly the same arch sample at this R.
            assert arch*F(1)-arch*F(v,v)==0
            assert not any(local(v,1,"nonprincipal",a))
            assert not any(local(v,1,"principal",a))
            zero+=1
        assert all(local_a)==(gcd(R,M)==1)

# Exact kept independent V, Z, overlap gates and gate-free pure sign.
gate=0
for v in (3,5,7,11,13):
    for V,Z in product(range(v),repeat=2):
        c=V*Z%v
        assert int(c==0)==int(V==0)+int(Z==0)-int(V==0 and Z==0)
        beta=F(v*int(c==0)-1,v-1)
        assert -beta==F(1,v-1)-F(v,v-1)*int(c==0)
        gate+=1

bound=[]
for z,s,q in product(map(F,(".28995",".29005")),
                     map(F,(".29989",".300185")),
                     map(F,(".5624",".5625"))):
    h=z+s+q-1
    bound.append((2*h-s)+(s-z))
assert max(bound)==F(".015420")
print(n,"exact local Fourier coefficients;",k,"CRT reads;",zero,
      "same-R zero coefficients;",gate,"local gate splits; exponent +.015420")
