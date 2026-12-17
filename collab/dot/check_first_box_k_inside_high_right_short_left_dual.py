"""Finite sign and scale audit for the high-right short-left lift sectors."""
from cmath import exp, pi
from fractions import Fraction as Q
from itertools import product
from math import gcd

def ef(a,p):
    return exp(2j*pi*(a%p)/p)

def inv(a,p):
    return pow(a,-1,p)

signs=0
for u,B,r,rp,v,vp in product([7,11],[0,1,-1,2],[13,17],[13,17],[1,4],[2,7]):
    theta=Q(v,r)-Q(vp,rp)
    left=sum(((t*t+3*t)%23)/23 * ef(theta.numerator*t,theta.denominator)
             * ef(B*inv(t,u),u) for t in range(-19,25) if t%u)
    right=0
    for j in range(u):
        sk=sum(ef(j*x+B*inv(x,u),u) for x in range(1,u))
        angle=theta-Q(j,u)
        right+=sk*sum(((t*t+3*t)%23)/23 *ef(angle.numerator*t,angle.denominator)
                      for t in range(-19,25))/u
    assert abs(left-right)<1e-8
    signs+=1

farey=[]
for p in [11,13,17,19,23]:
    farey.extend(Q(n,p) for n in range(1,p))
assert len(set(farey))==len(farey)
sorted_farey=sorted(farey)
assert min(y-x for x,y in zip(sorted_farey,sorted_farey[1:]))>=Q(1,23**2)
degree_checks=0
for x,u,j,T in product(farey,[7,11],[0,-2,2,5],[90,130]):
    for shift in [-1,1]:
        n=sum(abs(y-x+shift*Q(j,u))<=Q(1,T) for y in farey)
        assert n<=1+Q(2*23**2,T)
        degree_checks+=1

parseval=0
for r,d,A,b in product([13,17,19,23],[1,2,-2],[2,3],[1,2,-1,3]):
    B=A*b*inv(d,r)
    energy=0
    for nu in range(r):
        s=sum(ef(-nu*x+B*inv(x,r),r) for x in range(1,r))/r
        energy+=abs(s)**2
    assert abs(energy-Q(r-1,r))<1e-9
    parseval+=1

corners=[]
for z,s,q in product(map(Q,['.28995','.29005']),
                     map(Q,['.29989','.300185']),
                     map(Q,['.5624','.5625'])):
    f=z+s-q
    h=z+s+q-1
    corners.append((f+2*h-2*z,f+h-z,Q('.1018')+f+2*h-3*z/2))
worst=tuple(max(row[i] for row in corners) for i in range(3))
assert worst==tuple(map(Q,['-.246895','-.109580','-.000070']))
print(f'{signs} exact t-unit Fourier signs, {degree_checks} shifted Farey degree checks, '
      f'{parseval} exact normalized right Parseval tests')
print('corner bounds:',*worst)
