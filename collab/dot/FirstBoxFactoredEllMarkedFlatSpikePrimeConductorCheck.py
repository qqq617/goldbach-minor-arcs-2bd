#!/usr/bin/env python3
"""Finite reduction, induced Gauss tests, and correlated exponent corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, pi, sin, cos, sqrt

def unitset(q):
    return [x for x in range(q) if gcd(x,q)==1]

def e(a,q):
    t=2*pi*(a%q)/q
    return complex(cos(t),sin(t))

def squarefree(n):
    return all(n%(p*p) for p in range(2,isqrt(n)+1))

counts = [0]*5
for w in range(3,32):
    U=unitset(w)
    Pc={x:F((7*x*x+3*x+1)%31,25) for x in U}
    av=sum(Pc.values())/len(U)
    Pc={x:y-av for x,y in Pc.items()}
    for c in range(-19,20):
        if not c: continue
        f=gcd(c,w)
        c1=c//f
        w1=w//f
        for v in range(1,13):
            j=gcd(v,w1)
            vv=v//j
            w2=w1//j
            assert gcd(vv,w2)==1
            for x,p in product(U,U):
                phase=c*v*x*pow(p,-1,w)
                if w2>1:
                    a=vv*c1*x*pow(p,-1,w2)
                    assert (phase-f*j*a)%w==0
                else:
                    assert phase%w==0
                counts[0]+=1
            if w2>1:
                UU=unitset(w2)
                assert all({x*pow(p,-1,w2)%w2 for p in UU}==set(UU) for x in U)
                val=sum(complex(Pc[x])*sum(e(c1*x*pow(p,-1,w2),w2) for p in UU) for x in U)
                assert abs(val)<2e-8
                counts[1]+=1
            else:
                assert not sum(Pc.values())
                counts[2]+=1
for W,V,c in product(range(4,22),range(2,12),range(1,24)):
    for f in range(1,c+1):
        if c%f: continue
        for q0 in range(2,11):
            hits=sum(gcd(c,w)==f and (w//f)%j==0 and (w//f//j)%q0==0
                     for w in range(W,2*W+1) for j in range(1,V+1))
            upper=sum(2*W//(f*j*q0) for j in range(1,V+1))
            assert hits<=upper
            counts[3]+=1
for q0 in (3,4,5,7,8,11):
    def chi(x):
        x%=q0
        if gcd(x,q0)>1: return 0
        if q0==4: return 1 if x==1 else -1
        if q0==8: return 1 if x in (1,7) else -1
        return 1 if pow(x,(q0-1)//2,q0)==1 else -1
    for m in range(1,25):
        w2=q0*m
        expected=sqrt(q0) if squarefree(m) and gcd(q0,m)==1 else 0
        for a in unitset(w2)[:15]:
            gauss=sum(chi(x)*e(a*x,w2) for x in unitset(w2))
            assert abs(abs(gauss)-expected)<2e-8
            counts[4]+=1

mx={}
for z,s,q,b,g,B in product(*[(F(a),F(b)) for a,b in (
  ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'),
  ('0','.0054'),('0','.00275'),('.3484','.3670'))]):
    W=z-g
    vals={
       'linear before conductor gain':q/4+F(7,8)*s-z/2+g/4-3*B/4,
       'linear with conductor gain':q/4+F(5,8)*s-z/4-3*B/4,
       'low conductor comparison':B+s-3*W,
       'p exceeds w':W-s,
       'v range':s-B,
    }
    for key,t in vals.items():mx[key]=max(mx.get(key,F(-20)),t)
expected={'linear before conductor gain':'-.002300625',
          'linear with conductor gain':'-.005546875',
          'low conductor comparison':'-.194415',
          'p exceeds w':'-.009840',
          'v range':'-.048215'}
for key,val in expected.items(): assert mx[key]==F(val),(key,mx[key])
print("finite arithmetic checks:",counts)
print("exact corner maxima:",{k:float(v) for k,v in mx.items()})
