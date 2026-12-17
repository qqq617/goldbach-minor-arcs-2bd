"""Checks for the primitive p-Poisson Ramanujan comparison."""
from cmath import exp, pi
from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt

def e(a,n):
    return exp(2j*pi*(a%n)/n)

def mu(n):
    s=1
    d=2
    while d*d<=n:
        if n%d==0:
            n//=d
            s=-s
            if n%d==0: return 0
        d+=1
    return -s if n>1 else s

def divs(n): return [d for d in range(1,n+1) if n%d==0]

def inv(a,n): return pow(a,-1,n)

def kl(p,t):
    return sum(e(x+t*inv(x,p),p) for x in range(1,p))/p**.5

def sk(p,t,b):
    return sum(e(t*x+b*inv(x,p),p) for x in range(1,p))/p**.5

ram=0
for k in range(1,46):
    for m in range(-70,71):
        ar=sum(Q(mu(a),a) for a in divs(k) if m%(k//a)==0)
        direct=sum(e(m*a,k) for a in range(1,k+1) if gcd(a,k)==1)/k
        assert abs(float(ar)-direct)<1e-9
        assert abs(ar)<=Q(gcd(k,m),k)
        ram+=1
    if k>1:
        assert sum(sum(Q(mu(a),a) for a in divs(k) if m%(k//a)==0)
                   for m in range(k))==0

crt=0
for u,r,rp in [(7,11,13),(11,13,17)]:
    c=u*r*rp
    for k,nu in product([-6,-3,-2,-1,1,2,3,4,6],range(-8,9)):
        for a in divs(abs(k)):
            j=k//a
            m=j*nu
            # Three generic fixed unit inverse arguments, with the right conjugate.
            B=(3,4,-5)
            xs=[nu*inv(c//p,p) for p in (u,r,rp)]
            one=1
            two=1
            for p,x,d in zip((u,r,rp),xs,B):
                one*=sk(p,x,j*d)
                two*=kl(p,m*inv(c//p,p)*d)
            assert abs(one-two)<1e-9
            crt+=1

means=ap=0
for p in [5,7,11,13,17,19,23]:
    for b in range(1,p):
        z=sum(kl(p,b*m) for m in range(1,p))/(p-1)
        assert abs(z-1/((p-1)*p**.5))<1e-10
        means+=1
    coeff=[(-1)**j*(j+1) for j in range(p-1)]
    spec=[sum(coeff[j-1]*kl(p,j*x) for j in range(1,p)) for x in range(p)]
    assert abs(spec[0]+sum(coeff)/p**.5)<1e-10
    norm=sum(abs(v)**2 for v in spec)
    assert norm<=p*sum(a*a for a in coeff)+1e-9
    unit_mean=sum(spec[1:])/(p-1)
    assert abs(unit_mean-sum(coeff)/((p-1)*p**.5))<1e-10
    assert sum(abs(v-unit_mean)**2 for v in spec[1:])<=norm+1e-9
    ap+=1

corners=[]
for z,s,q in product(map(Q,['.28995','.29005']),
                     map(Q,['.29989','.300185']),
                     map(Q,['.5624','.5625'])):
    f=z+s-q
    h=z+s+q-1
    corners.append((2*h-z-2*s,2*h-z-f,2*h+(z-s)/2-s-f/2,2*h-s-f))
worst=tuple(max(row[j] for row in corners) for j in range(4))
assert worst==tuple(map(Q,['-.584950','-.012315','-.013650','-.022450']))
print(f'{ram} Ramanujan signs, {crt} product-argument identities, '
      f'{means} local principal means, {ap} AP norm tests')
print('corner bounds:',*worst)
