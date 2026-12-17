#!/usr/bin/env python3
import cmath
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, pi

A1=10**6
ctr=(146161,147033,147325,499179,60769,147650)

defs={}
for i,j in product(range(2),repeat=2):
    bounds=[[],[],[]]
    for ep in product((-5,5),repeat=6):
        a,b,c,pie,eta,sig=[F(x+y,A1) for x,y in zip(ctr,ep)]
        n=a+b+c
        q=pie+eta
        f=n-q+sig
        h=n+q+sig-1
        rp=2*sig-h
        vm=4*sig-h+F(3200,A1)
        bt=1-q+sig+F(1600,A1)
        gs=max(0,sig+1+vm-2*(3+i+j)*sig)/4
        cut=F(540000,A1)*F(25,32)
        bs=(1+vm-F(24800,A1)-2*sig)/2
        bounds[0].append((3+i+j)*sig-(1+rp)/2+vm/2+gs-cut)
        bounds[1].append((F(13,4)+F(i,2)+j)*sig+bt-1-rp/2+gs-cut)
        bounds[2].append(2*sig+bs-1-rp/2-F(540000,A1))
    defs[i,j]=tuple(int(max(B)*4*A1) for B in bounds)
assert defs=={(0,0):(-611172,-997665,-3021960),
              (0,1):(-315862,-702355,-3021960),
              (1,0):(-315862,-997665,-3021960),
              (1,1):(-20552,-702355,-3021960)}, defs

def e(n,d): return cmath.exp(2j*pi*((n%d)/d))
def inv(n,d): return pow(n,-1,d) if d>1 else 0
def close(a,b):
    assert abs(a-b)<1e-7*max(1,abs(a),abs(b)), (a,b)
def kl(a,b,m):
    return sum(e(a*x+b*inv(x,m),m) for x in range(m) if gcd(x,m)==1)
def crt(x,m,y,n):
    return (x+m*((y-x)*inv(m,n)%n))%(m*n)

tests=0
r,s,rp,tp,A=5,7,11,13,19
p=r*s; tau=crt(1,r,0,s)
for th,g,d,B,Q,N in product((-1,1),(2,3),(1,2,3),(4,8,9,12,13,22,26),(1,2,3,4,6,8,9,11,13),(1,13,22)):
    b=th*Q*d
    if gcd(b*B,p)!=1 or gcd(B,b)!=1 or gcd(N,p*Q)!=1:
        continue
    x=B-g*b*tau
    if gcd(x,p*Q)!=1:
        continue
    C=g*th*d
    v=-A*N*C*inv(s,r)
    L=p*Q*B
    # Pure integer closed CRT identity with the real phase included.
    left=(-A*N*inv(x,p*Q)*B+A*N)%L
    right=(A*N*inv(p*Q,B)*p*Q+v*inv(B*(B-g*b),r)*(L//r))%L
    assert left==right
    tests+=1

for B,C,v,j in product((3,7,9,11,13),(1,2,3),range(1,5),(0,1)):
    if (gcd(B,p)!=1 or gcd(C*v,r)!=1) or (j and B%rp==0):
        continue
    for delta,eAP in product((1,s),(1,3)):
        U=eAP*delta*(rp**j)
        if gcd(B*r,U)!=1: continue
        q0=crt(0,eAP*delta,B*inv(C,rp),rp) if j else 0
        if j: assert (q0*C-B)%rp==0
        for k in (-7,-1,0,1,3,5,7):
            ell=-k*inv(B*U,r)%r
            L0=ell*B*inv(C,r)%r
            ft=sum(e(v*inv(B*(B-C*q),r)-ell*q,r)
                   for q in range(r) if q and (B-C*q)%r)/r
            close(ft,(e(-L0,r)*kl(L0,v*inv(B*B,r),r)-e(v*inv(B*B,r),r))/r)
            for n in (1,6):
                M=B*r*U
                left=0j
                for q in range(q0,M,U):
                    if gcd(q,B*r)!=1 or (B-C*q)%r==0: continue
                    left+=e(n*inv(p*q,B),B)*e(v*inv(B*(B-C*q),r),r)*e(k*q,M)
                right=r*ft*kl(k,n*inv(p*r*U,B),B)*e(k*inv(B*r,U)*q0,U)
                close(left,right)
                if j:
                    close(e(k*inv(B*r,U)*q0,U),e(k*inv(C*r*eAP*delta,rp),rp))
                tests+=1

# Verify even-character operator coefficients uniformly, including k=0 where
# the removed y=1 correction is Kloosterman-independent and is not constant.
for r,gen in ((5,2),(7,3),(11,2),(13,2)):
    dl={pow(gen,a,r):a for a in range(r-1)}
    ch=lambda u,j:e(dl[u]*j,r-1)
    for L,v,j in product(range(r),range(1,r),range(r-1)):
        G=sum((e(-L,r)*kl(L,v*inv(B*B,r),r)-e(v*inv(B*B,r),r))
               *ch(B,-j) for B in range(1,r))/(r*(r-1))
        if j%2: close(G,0)
        else: assert abs(G)<=4/r+1e-10
        tests+=1

print(defs, tests)
