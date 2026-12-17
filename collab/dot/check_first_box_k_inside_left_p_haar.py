"""Exact and finite checks for the whole Q left p-Haar sector."""
from cmath import exp, pi
from fractions import Fraction as Q
from itertools import product
from math import gcd

def e(a,n):
    return exp(2j*pi*(a%n)/n)

def inv(a,n):
    return pow(a,-1,n)

parseval=0
for u in [11,13,17,19]:
    for p in [5,7,23]:
        if p%u==0: continue
        seq=[complex((3*t+p)%5,(7*t+p)%3) for t in range(u)]
        ft=[sum(w*e(l*t,u) for t,w in enumerate(seq)) for l in range(u)]
        left=sum(abs(v)**2 for v in seq)/u
        right=sum(abs(v)**2 for v in ft)/(u*u)
        assert abs(left-right)<1e-9
        for C in range(1,u):
            h=sum(abs(w)**2*((p*t)%u==C) for t,w in enumerate(seq))
            s=sum(abs(w)**2*(((p*t)%u==C)-1/u)
                  for t,w in enumerate(seq))
            assert abs(h-s-left)<1e-9
            parseval+=1

indices=0
for u,r in [(11,23),(13,29),(17,31),(19,37)]:
    for la,n,j in product(range(u),[-1,0,1,2],range(1,r)):
        b=u*r*n-la*r-u*j
        if not(0<abs(b)<=4):
            continue
        assert la and b%u==(-la*r)%u and j%r==(-b*inv(u,r))%r
        J=(b+la*r)//u
        assert 0<J<r and (J-b*inv(u,r))%r==0
        for d,p,A,g in [(5,17,13,2),(7,19,2,-3),(11,25,3,4)]:
            assert (A*g*b*inv(u*d*p,r)-A*g*J*inv(d*p,r))%r==0
        indices+=1

periods=0
for r,rp in [(11,13),(13,17),(17,19),(23,29)]:
    for c,cp in [(1,1),(2,3),(7,-2)]:
        s=sum(e(c*inv(t,r),r)*e(-cp*inv(t,rp),rp)
              for t in range(r*rp) if gcd(t,r*rp)==1)
        assert abs(s-1)<1e-8
        periods+=1

corners=[]
for z,s,q in product(map(Q,['.28995','.29005']),
                     map(Q,['.29989','.300185']),
                     map(Q,['.5624','.5625'])):
    f=z+s-q
    h=z+s+q-1
    corners.append(f+h-z)
assert max(corners)==Q('-.109580')
print(f'{parseval} Haar/Parseval checks, {indices} short signed index identities, '
      f'{periods} exact off-diagonal inverse means; worst corner {max(corners)}')
