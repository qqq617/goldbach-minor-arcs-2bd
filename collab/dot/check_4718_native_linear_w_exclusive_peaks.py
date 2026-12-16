"""Finite CRT, four signed local occupancies, and rational scale checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd

count=0
for u,r,l,g in product((41,43,47,53),(11*23,13*29),range(1,12),range(1,6)):
    d=u-l*g
    c=u*r
    A=2
    if d<=0 or gcd(c,d*g*l*A)>1:
        continue
    X=A*g*pow(d,-1,c)%c
    assert X%u==-A*pow(l,-1,u)%u
    for j in range(-10,11):
        n=X+c*j
        assert n and gcd(n,c)==1
        m=(A+l*n)//u
        assert u*m==A+l*n and (n-g*m)%r==0
        for v,p in ((17,5),(19,7),(31,3)):
            assert gcd(v*p,c)==1
            s=v*p
            for k in range(-10,11):
                n2=n+c*k
                assert n2 and gcd(n2,c)==1
                for P in (p,v):
                    if n%P==0==n2%P:
                        assert k%P==0
                        if P>abs(k):
                            assert k==0
                    signed=(v*(n%v==0)-1)*(p*(n%p==0)-1)
                    opened=s*(n%s==0)-v*(n%v==0)-p*(n%p==0)+1
                    assert signed==opened
                for t in (19*7,31*3,17*7):
                    if n%s==0==n2%t and gcd(n2,s)==gcd(n,t)==1:
                        assert gcd(s,t)==gcd(k,s*t)==1
                        assert n//s%t==(-c*k*pow(s,-1,t))%t
                        assert n2//t%s==(c*k*pow(t,-1,s))%s
                count+=1
print("sample reconstruction, signed own exclusions and CRT locks",count)

vals=[]
for y,pi,eta,d,j in product(*[list(map(F,a.split())) for a in
     [".266975 .267177",".498325 .498527",".061649 .061851",
      ".211499 .215501","0 .001965"]]):
    q=pi+eta; ell=d+j; sig=q-ell; rho=eta-j
    v=sig-rho; h=y+sig+q-1
    vals.append((h-sig,-rho,-v,sig-h-v))
z=list(map(max,zip(*vals)))
assert z==list(map(F,["-.172445","-.059684","-.282824","-.109773"]))
print("independent frozen-W exponents",list(map(float,z)))

