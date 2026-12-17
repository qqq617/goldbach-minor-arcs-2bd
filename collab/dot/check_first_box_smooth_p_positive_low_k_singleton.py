"""Finite checks for the singleton-projective positive smooth-p comparison."""
from fractions import Fraction as Q
from itertools import product
from math import gcd

def inv(x,n): return pow(x,-1,n)

reciprocity = reduction = may_be_nonunit = 0
for u,d,l in [(47,19,2),(19,23,2),(59,23,6),(43,13,5)]:
    assert (u-d)%l==0
    g=(u-d)//l
    for p,r,A,k in product(range(31,95),[67,71,73],[59*2*3*5,2*7*83,41*59],[-5,-1,1,4]):
        if gcd(A,d)>1 or gcd(p,u*r)>1:
            continue
        left=Q(A*k,u*l*p*r)-Q(A*k*inv(l*p*r,u),u)+Q(A*k*g*inv(u*d*p,r),r)
        right=Q(A*k,d*l*p*r)-Q(A*k*g*inv(u*r,d*p),d*p)
        assert (left-right).denominator==1
        reciprocity+=1
        b=gcd(p,A)
        p1=p//b
        q=d*p1
        a1=A//b
        assert gcd(a1,q)==1
        x=(-a1*k*g*inv(u,q))%q
        assert x
        assert (Q(x*inv(r,q),q)+Q(A*k*g*inv(u*r,d*p),d*p)).denominator==1
        if gcd(q,x)>1:
            may_be_nonunit+=1
        assert (x*u+a1*k*g)%q==0
        assert gcd(u,k*g)==1
        reduction+=1

lattices = 0
for q,x,A1 in product(range(2,28),range(1,17),[1,3,5,7]):
    if gcd(A1,q)>1: continue
    Umax,Jmax=24,14
    points=[(u,j) for u in range(1,Umax+1) for j in range(-Jmax,Jmax+1)
            if gcd(u,j)==1 and (x*u+A1*j)%q==0]
    if points:
        if all(points[0][0]*j==points[0][1]*u for u,j in points):
            assert len(points)<=1
        else:
            assert len(points) <= 20*(1+Q(Umax*Jmax,q))
    lattices+=1

corners=[]
for z,s,q in product(
    map(Q,['.28995','.29005']),
    map(Q,['.29989','.300185']),
    map(Q,['.5624','.5625'])):
    k=Q('.0966')
    f=z+s-q
    corners.append((3*k/2-z/2,2*k-z,k+f-s))
worst=tuple(max(row[j] for row in corners) for j in range(3))
assert worst[:2]==(Q('-.000075'),Q('-.096750'))
assert worst[2]<0
assert may_be_nonunit>0
print(f'{reciprocity} reciprocal phases, {reduction} exact reduced points, '
      f'{may_be_nonunit} genuine nonunit x, {lattices} finite lattice tests')
print('corner bounds:', *worst)
