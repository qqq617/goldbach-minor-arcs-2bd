"""Finite arithmetic checks for wide k-inside physical gcd cuts."""
from fractions import Fraction as Q
from itertools import product
from math import gcd

tests=pair_checks=cross_tests=0
for u,l,d,dp in [(47,2,19,23),(19,2,11,23),(59,6,17,23),(53,3,23,29)]:
    g,gp=(u-d)//l,(u-dp)//l
    assert u-d==l*g and u-dp==l*gp and g and gp and g!=gp
    for p,A in product([25,33,37,49,55,64],[41,43,59,83]):
        if gcd(p,A*l*u)>1 or gcd(A,u*d*dp*l)>1:
            continue
        L=l*p
        m0=(A*pow(u,-1,L))%L
        for j,h in product(range(-8,9),[-8,-5,-2,1,4,7]):
            m=m0+L*j
            mp=m+L*h
            assert (u*m-A)%L==0 and (u*mp-A)%L==0
            assert (d*m-A)%l==0 and (dp*mp-A)%l==0
            a,ap=(u*m-A)//L,(u*mp-A)//L
            y,yp=(d*m-A)//l,(dp*mp-A)//l
            assert a and ap and y and yp
            assert gcd(y,d)==1 and gcd(yp,dp)==1
            assert gcd(a,u)==gcd(ap,u)==1
            assert ap-a==u*h
            assert u*y==d*p*a-A*g and u*yp==dp*p*ap-A*gp
            det=A*(gp-g)-d*dp*p*h
            assert dp*y-d*yp==det and det!=0
            G=gcd(y,yp)
            assert det%G==0 and gcd(G,d*dp)==1
            assert (gp-g)%gcd(G,p)==0
            y0=(d*m0-A)//l
            assert y==y0+d*p*j
            step=G//gcd(G,p)
            assert (y0+d*p*(j+step))%G==0
            for x,z,n in [(a,ap,h),(a,y,-A*g),(ap,yp,-A*gp),
                          (a,yp,dp*p*u*h-A*gp),(ap,y,-d*p*u*h-A*g)]:
                assert n and n%gcd(x,z)==0
                pair_checks+=1
            if ap%d and a%dp:
                assert gcd(d*a,dp*ap)==gcd(a,ap)
                assert gcd(u*y+A*g,u*yp+A*gp)==p*gcd(a,ap)
                cross_tests+=1
            tests+=1

def tau(n):
    return sum(abs(n)%d==0 for d in range(1,abs(n)+1))

divs=0
for S in [20,40,80,100,200]:
    for h in range(1,S+1):
        assert sum(gcd(p,h) for p in range(S,2*S+1))<=3*S*tau(h)
        divs+=1

corners=[]
for z,s,q in product(map(Q,['.28995','.29005']),
                     map(Q,['.29989','.300185']),
                     map(Q,['.5624','.5625'])):
    h=z+s+q-1
    corners.append((h-s,-Q('.005'),-z))
worst=tuple(max(row[i] for row in corners) for i in range(3))
assert worst==tuple(map(Q,['-.147450','-.005','-.28995']))
print(f'{tests} exact determinant/step tests, {pair_checks} other-pair tests, '
      f'{cross_tests} crossed-prime factorizations, {divs} divisor-average tests')
print('corner bounds:',*worst)
