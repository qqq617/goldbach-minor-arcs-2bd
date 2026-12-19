"""Exact root, normalized period and signed primitive-mode reconstruction."""
from itertools import combinations, product
from math import gcd, prod

labels = five = modes = 0
for ell,(u,d),right,A in product(
    (2,3,4,6,8), ((5,7),(5,11),(7,11),(9,13),(13,17),(17,23)),
    ((7,11,13,17),(11,13,17,19),(13,17,19,23)), (1,29,31)
):
    if (u-d)%ell or gcd(ell*u*d*A,prod(right))>1 or gcd(u*d*A,ell)>1:
        continue
    p1,p2,V1,V2=right
    r,s=p2*V2,p1*V1
    if gcd(d*s,u*r)>1:
        continue
    g=(u-d)//ell
    k0=prod(right)
    L0=ell*k0
    inv=pow(d*s,-1,u*r)
    num=A*(1+ell*g*s*inv)
    assert num%u==0
    root=num//u
    assert (u*root-A)%(ell*s)==(d*root-A)%(ell*r)==0
    labels += 1
    for h in (*range(-71,72), -k0, k0, ell, -ell):
        scalar=0
        for j in range(5):
            for omitted in combinations(right,j):
                M=prod(omitted)
                if h%M:
                    continue
                short=L0//M
                assert (h*root - (h//M)*(root%short)*M)%L0==0
                scalar+=(-1)**j
                five+=1
        assert scalar==(gcd(h,k0)==1)
        modes+=1

print(labels,"actual CRT labels;",modes,"signed h rows;",
      five,"omitted-set period and phase matches")
