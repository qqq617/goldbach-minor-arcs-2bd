from itertools import product
from math import gcd
from fractions import Fraction as F
c0=0
for b,a,j,sg,g in product(range(-9,10),range(-7,8),range(-7,8),(-1,1),(1,2,4)):
    if b==0: continue
    if (-(sg*a*j)) % b: continue
    # Pick enough determinant-compatible integers A to audit gcd factoring exactly.
    for A in (1,abs(sg*a*j)+2*abs(b),abs(sg*a*j)+3*abs(b)):
        if (A+sg*a*j)%b: continue
        d1=gcd(a,b)
        d2=gcd(A//d1,b//d1)
        assert A%d1==0 and d1*d2==gcd(A,b)
        assert j%d2==0
        q=abs(b)//(d1*d2)
        assert gcd(a//d1,q)==gcd(j//d2,q)==1
        assert (sg*(a//d1)*(j//d2)+A//(d1*d2))%q==0
        c0+=1
# The carrier identity and both exact zero branches.
axes=[0,0,0]
n=0
for b,a,j,mu,e,g,h in product(range(-5,6),range(-6,7),range(-4,5),range(-5,6),(-1,1),(1,2),(-3,-2,-1,1,2,3)):
    B=e*a+g*b
    J=e*mu+g*j
    A=-B*j-e*b*mu
    if B<=0 or A<=0:continue
    z1=J*h-a
    z2=h*mu-B
    assert J*z2==z1*mu+A*g
    if z1==0:
        assert J and A%J==0 and b==-A//J-e*h*j and z2
        axes[0]+=1
    if z2==0:
        assert mu and A%mu==0 and b==-e*(A//mu+h*j) and z1
        axes[1]+=1
    if b==0:
        assert e*a*j==-A and A%a==0 and A%B==0
        axes[2]+=1
    n+=1
# Endpoint guards with exact real tiling, including sub-integer mesh.
tiles=0
for A,B0,U,mu0 in ((6000,100,15,4),(100000,300,1,2),(6000,100,2,5)):
    rho=F(U*mu0,A)
    width=F(B0)*rho
    for B in range(B0,2*B0):
        z=(F(B)-B0)//width
        center=B0+z*width
        assert center<=B<center+width
        for b in range(U,2*U):
            for mu in range(-mu0,mu0+1):
                if (A+b*mu)%B:continue
                j=-(A+b*mu)//B
                assert abs(j+F(A,center))<=3*F(U*mu0,B0)
                tiles+=1
print("strict gcd normalize; carrier triples; zero axes; endpoint tiles:",c0,n,axes,tiles)
ends=[]
for ds in product((-5,5),repeat=6):
    a,b,c,pi,eta,S=[x+y for x,y in zip((146161,147033,147325,499179,60769,147650),ds)]
    N=a+b+c
    H=N+pi+eta+S-10**6
    ends.append((-pi-eta+S+1600,1021600-2*S+H))
assert max(x[0] for x in ends)==-410683
assert min(x[1] for x in ends)==874387
print("B X^2/A max, mu min (twice millionth for latter):",-410683,874387)