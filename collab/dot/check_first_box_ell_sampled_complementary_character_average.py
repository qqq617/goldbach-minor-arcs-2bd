#!/usr/bin/env python3
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

def ds(n):
    return [d for d in range(1,n+1) if n%d==0]

def trim(A):
    while A and not A[-1]: A.pop()
    return A

def divmodpoly(A,B):
    A=trim(list(A)); B=list(B); U=[0]*max(0,len(A)-len(B)+1)
    assert B[-1]==1
    while len(A)>=len(B):
        s=len(A)-len(B); q=A[-1]; U[s]=q
        for j,b in enumerate(B): A[s+j]-=q*b
        trim(A)
    return tuple(trim(U)),tuple(A)

@lru_cache(None)
def cyc(n):
    A=tuple([-1]+[0]*(n-1)+[1])
    for d in ds(n):
        if d<n:
            A,R=divmodpoly(A,cyc(d)); assert not R
    return A

def mob(n):
    m=1
    for p in ds(n)[1:]:
        if len(ds(p))==2:
            if n%(p*p)==0: return 0
            m=-m
    return m

roots={3:2,5:2,7:3,11:2,13:2}
logs={p:{pow(g,j,p):j for j in range(p-1)} for p,g in roots.items()}

def gauss(c, L, H, phase):
    out=[0]*L
    for y in range(c):
        if gcd(y,c)==1:
            term=phase(y)*(L//H)+y*(L//c)
            out[term%L]+=1
    return out

tests=0
for P in ((3,),(5,),(7,),(11,),(13,),(3,5)):
    M=1
    for p in P: M*=p
    H=lcm(*(p-1 for p in P))
    for pars in product(*(range(1,p-1) for p in P)):
        def phase(y):
            return sum(logs[p][y%p]*j*(H//(p-1)) for p,j in zip(P,pars))%H
        for s in range(1,13):
            C=M*s
            L=lcm(C,H)
            A=gauss(C,L,H,phase)
            if gcd(M,s)>1 or not mob(s):
                B=[0]*L
            else:
                v=(L//H)*phase(s)
                base=gauss(M,L,H,phase)
                B=[mob(s)*base[(i-v)%L] for i in range(L)]
            assert not divmodpoly([a-b for a,b in zip(A,B)],cyc(L))[1]
            tests+=1

mos=bs=space=0
for s,y,yp in product(range(1,18),range(1,18),range(1,18)):
    v=sum(mob(i)*mob(j) for i in ds(gcd(s,y)) for j in ds(gcd(s,yp)))
    assert v==int(gcd(s,y*yp)==1)
    mos+=1
for B,w,s in product(range(1,17),repeat=3):
    assert ((w*s)%B==0)==(s%(B//gcd(B,w))==0)
    bs+=1
for M,a,Y in product(range(2,10),range(1,10),range(8,40)):
    for R1 in range(Y,2*Y+1):
        R2=R1+a*M
        if R1%a or R2>2*Y: continue
        # log(R2/R1) >= (R2-R1)/R2 >= a*M/(2*Y).
        assert F(R2-R1,R2)>=F(a*M,2*Y)
        space+=1

Fmax=max(z+s-q for z,s,q in product(map(F,(".28995",".29005")),
                                    map(F,(".29989",".300185")),
                                    map(F,(".5624",".5625"))))
first=F(".020")+Fmax/2-F(".060")
second=F(".020")-F(".060")/2
assert (Fmax,first,second)==(F(".027835"),F("-.0260825"),F("-.010"))
print(tests,mos,bs,space,first,second)
