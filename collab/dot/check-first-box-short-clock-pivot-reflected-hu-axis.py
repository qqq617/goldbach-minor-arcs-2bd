from fractions import Fraction as F
from itertools import product
from cmath import exp
from math import gcd, pi, isqrt

def e(n,m):
    return 1+0j if m==1 else exp(2j*pi*(n%m)/m)
def mu(n):
    c=1
    p=2
    while p*p<=n:
        if n%p==0:
            n//=p
            c=-c
            if n%p==0:return 0
        p+=1
    return -c if n>1 else c

lift=zn=inj=op=0
for ell,p1,T,v in product(range(2,31),(5,7,11),(-36,-15,1,18,24,48),range(-11,12)):
    if gcd(p1,ell)>1 or v==0:continue
    g=gcd(v,ell)
    ell1=ell//g
    v1=v//g
    for k in range(-8,9):
        k0=(g*k*pow(p1,-1,ell))%ell
        original=sum(e(-T*r,ell) for r in range(ell) if gcd(r,ell)==1 and (r*v-k0)%ell==0)
        read=0
        if gcd(k,ell1)==1:
            for j in range(1,g+1):
                if g%j or gcd(j,ell1)>1 or T%(g//j):continue
                z=-(T//(g//j))*k*pow(j*p1*v1,-1,ell1) if ell1>1 else 0
                read+=mu(j)*(g//j)*e(z,ell1)
        assert abs(original-read)<5e-12, (ell,p1,T,v,k,original,read)
        lift+=1
        zn+=ell1==1

for ell1,cap in product(range(53,151),range(1,5)):
    primes=[p for p in (5,7,11,13) if gcd(p,ell1)==1]
    if 2*cap*max(primes)>=ell1:continue
    seen={}
    for p,k in product(primes,range(-cap,cap+1)):
        if k%p==0:continue
        r=k*pow(p,-1,ell1)%ell1
        assert r not in seen
        seen[r]=(p,k)
        inj+=1
for q,T in product(range(1,31),range(-12,13)):
    t=gcd(q,T)
    for x in range(q):
        gram=sum(e(T*x*y,q) for y in range(q))
        assert abs(gram-(q if x%(q//t)==0 else 0))<5e-12
        op+=1
assert min(lift,zn,inj,op)>0
print(f'{lift} signed exact lifts, {zn} trivial reduced moduli, {inj} injection records, {op} nonunit Fourier Gram rows')

ext=[('.14995','.15005'),('.25995','.26005'),('.199815','.20006'),('.49995','.50000'),('.06245','.06250')]

vals=[]
for X,Y,D,p,e in product(*[tuple(map(F,a)) for a in ext]):
 N=X+Y; B=p+e-D; J=1-N-B; U=B+J; L=N+J; VV=N
 vals.append((F('.004')+L-D-F('.5'),F('.004')+(VV+L)/2-D-F('.5'),
              F('.004')+2*D+L-1-J, F('.004')+2*D-U))
got=tuple(map(max,zip(*vals)))
assert got==tuple(map(F,('-.058400','-.1720575','-.185780','-.185780')))
print(f'{len(vals)} corners: {list(map(float,got))}')
