"""Finite accounting for the signed large a-Möbius comparison."""
from fractions import Fraction as Q
from itertools import product
from math import gcd

def mu(n):
    sign=1
    d=2
    while d*d<=n:
        if n%d==0:
            n//=d
            sign=-sign
            if n%d==0: return 0
        d+=1
    return -sign if n>1 else sign

def inv(x,n): return pow(x,-1,n)

phases=0
for u,d,l,r in [(47,19,2,67),(19,23,2,71),(59,23,6,73)]:
    g=(u-d)//l
    for a,q,j,A in product(range(1,11),range(1,28),[-3,-1,1,2,4],[30,59]):
        p,k=a*q,a*j
        if abs(k)>=min(u,r,d) or gcd(p,u*r)>1:
            continue
        old=Q(A*k,u*l*p*r)-Q(A*k*inv(l*p*r,u),u)+Q(A*k*g*inv(u*d*p,r),r)
        new=Q(A*j,u*l*q*r)-Q(A*j*inv(l*q*r,u),u)+Q(A*j*g*inv(u*d*q,r),r)
        assert (old-new).denominator==1
        phases+=1

def w(p,k):
    if not (5<=p<=70 and 3<=abs(k)<=29 and gcd(p,47*67)==1): return 0
    y=Q(k,p)
    return Q((p*(k+77))%137,37)*(y.numerator**2+1)

direct=sum(w(p,k) for p,k in product(range(1,71),range(-29,30))
           if gcd(p,k)==1)
reordered=sum(mu(a)*w(a*q,a*j) for a in range(1,30)
              for q,j in product(range(1,71//a+1),range(-(29//a),29//a+1)))
assert direct==reordered
for low,high in [(1,2),(2,7),(5,19),(18,30)]:
    input_term=sum(w(p,k)*sum(mu(a) for a in range(low,high)
                              if p%a==k%a==0)
                   for p,k in product(range(1,71),range(-29,30)))
    output_term=sum(mu(a)*w(a*q,a*j) for a in range(low,high)
                    for q,j in product(range(1,71//a+1),range(-(29//a),29//a+1)))
    assert input_term==output_term

corners=[]
for z,s,q in product(map(Q,['.28995','.29005']),
                     map(Q,['.29989','.300185']),
                     map(Q,['.5624','.5625'])):
    h=z+s+q-1
    a=Q('.0842')
    corners.append((3*h/2-z/2-a,2*h-z-a/2))
best=tuple(max(row[j] for row in corners) for j in range(2))
assert best==(Q('-.0001225'), Q('-.026680'))
print(f'{phases} exact a-independent phases, full signed expansion and 4 dyadic shell tests')
print('corner bounds:', *best)
