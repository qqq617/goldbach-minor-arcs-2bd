#!/usr/bin/env python3
from fractions import Fraction as Q
from itertools import product
from math import gcd

def divs(n):
    return [i for i in range(1, n+1) if n%i == 0]

def phi(n):
    return sum(gcd(i,n)==1 for i in range(1,n+1))

def cusps(N):
    return sum(phi(gcd(w,N//w)) for w in divs(N))

c0=c1=c2=0
for base in range(1, 81):
    for r in (2,3,5,7,11,13):
        if base%r==0: continue
        assert cusps(base*r)==2*cusps(base)
        # sqrt(r) W_r, with lower-left equal to base*r.
        # W_r alpha_r^{-1} = [a,B; base,d1*r],
        # alpha_r W_r = [a*r,B; base,d1]; both PSL2 matrices.
        d1=pow(r,-1,base) if base>1 else 1
        B=(d1*r-1)//base
        assert d1*r-base*B==1
        c0+=1
        for b in divs(base):
            e=base//b
            if gcd(b,e)!=1: continue
            # sqrt(b) W_b at the raised level base*r; conjugate
            # alpha_r W_b alpha_r^-1, clearing only the scalar sqrt(b).
            D=pow(b,-1,e*r)
            B=(b*D-1)//(e*r)
            G=(b,r*B,base,b*D)
            assert Q(G[0]*G[3]-G[1]*G[2], b)==1
            assert G[0]%b==G[3]%b==G[2]%base==0
            assert b*D-e*r*B==1
            c1+=1

def pprod(xs):
    out=Q(1)
    for x in xs: out*=x
    return out

for gammas in product((Q(-1,4),Q(0),Q(1,5),Q(1,3)), repeat=4):
    I=list(product((0,1),repeat=4))
    G=lambda a,b: pprod(1 if x==y else g for x,y,g in zip(a,b,gammas))
    U=lambda a,b: pprod(Q(1 if x==y else -g,1-g*g)
                         for x,y,g in zip(a,b,gammas))
    for a,b in product(I,repeat=2):
        assert sum(G(a,c)*U(c,b) for c in I)==(a==b)
    assert U(I[0],I[-1])==pprod(-g/(1-g*g) for g in gammas)
    c2+=1

f=lambda s: Q(s)
mx=-1
for z,s,q,b in product(map(f,(".28995",".29005")),map(f,(".29989",".300185")),
                       map(f,(".5624",".5625")),map(f,("0",".0054"))):
    h=z+s+q-1
    F=z+s-q
    assert (1+F+h-2*z-2*s)/2==0 # Z maximal at natural J,T.
    # q-b + (b/2+2*s) -6*s + (4*s+2*h) + F
    #   + (1+b+h+2*s)/2 - [2*(z+s)+2*(s+h)-2*b]
    raw=q-b+b/2+2*s-6*s+4*s+2*h+F+(1+b+h+2*s)/2-2*(z+s)-2*(s+h)+2*b
    simplified=-3*s/2-z/2+q/2+2*b
    assert raw==simplified
    mx=max(mx,raw)
assert mx==Q(-7569,25000)
print(c0,c1,c2,mx)
