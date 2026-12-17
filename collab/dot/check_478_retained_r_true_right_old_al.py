from itertools import product
from fractions import Fraction as F
from math import gcd

cent=(146161,147033,147325,499179,60769,147650)
mx={}
for shift in product((-5,5),repeat=6):
    a,b,c,p,e,s=[v+w for v,w in zip(cent,shift)]
    nu=a+b+c; q=p+e; f=nu-q+s; h=nu+q+s-10**6; r0=2*s-h
    for side,loss,al in (("vol",32*s,32*f),("ind",32*(4*s-500000),0)):
        B1=64*(h+2*s-nu)-loss-25*s+al
        B2=96*h+64*(s-nu)-loss-25*s
        terms=(B1,B1+32*(f+r0)+7*110000,
               B2+32*(f+r0),B2+7*(f+r0-43000))
        for i,v in enumerate(terms,1):
            k=side+str(i)
            mx[k]=max(mx.get(k,-10**10),v)
assert mx=={"vol1":-7325871,"vol2":-942623,"vol3":-7325871,"vol4":-12011721,
            "ind1":-6404143,"ind2":-21535,"ind3":-5500751,"ind4":-10186601}

def matmul(u,v):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*v)] for row in u]
ct=[0,0,0]
for a,b in product(range(-37,38),range(38,92)):
    g=F(a,b)
    Gram=[[1,g],[g,1]]
    inv=[[1/(1-g*g),-g/(1-g*g)],[-g/(1-g*g),1/(1-g*g)]]
    W=[[0,1],[1,0]]
    assert matmul(Gram,inv)==[[1,0],[0,1]]
    assert matmul(inv,W)==matmul(W,inv)
    assert matmul(inv,W)[0][0]==-g/(1-g*g)
    ct[0]+=1
for p,N,u in product((5,7,11,13),range(1,110),range(1,10)):
    if gcd(p,N)>1 or gcd(p*u,N)>1: continue
    v=pow(p*u,-1,N) if N>1 else 0
    b=(p*u*v-1)//N
    assert p*u*v-N*b==1
    # W_p numerator is gamma · diag(p,1), gamma in Gamma_0(N).
    gam=[[u,b],[N,p*v]]
    assert matmul(gam,[[p,0],[0,1]])==[[p*u,b],[p*N,p*v]]
    ct[1]+=1
r,rp,s,t=11,13,17,19
L={r,rp,s,t}; Q={s,t}
for a0 in (1,2,3,5,7):
    allp=L|({a0} if a0>1 else set())
    for mask in product((0,1),repeat=4):
        missing={p for p,k in zip((r,rp,s,t),mask) if k}
        if not missing: continue
        chosen=next(p for p in (r,rp,s,t) if p in missing)
        cusp={r,s} if chosen in {rp,s} else {rp,t}
        switched=Q^(allp-cusp)
        assert chosen in switched and switched&L in ({rp,s},{r,t})
        ct[2]+=1
print(mx,ct)
