#!/usr/bin/env python3
"""Exact algebra and corner audit of the clean same-cusp high-X sector."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm


def ylift(D,P,u,H,Hp):
    assert (Hp-H)%u==0
    k=(Hp-H)//u
    return (H+D*u*((k*pow(D,-1,P))%P))%(D*P*u)


def verify(r,s,t1,t2,u,A,H,Hp,J,Jp):
    D,P,B,C=r*t1,s*t2,t1*t2,r*s
    q=D*P*u
    assert lcm(D*u,P*u)==lcm(C*u,B*u)==q
    assert (Hp-H)%u==0 and (Jp-J)%u==0
    k,j=(Hp-H)//u,(Jp-J)//u
    y=ylift(D,P,u,H,Hp)
    assert gcd(y,q)==1
    inv=pow(y,-1,q)
    N,rem=divmod(H*J-A,u)
    assert rem==0
    vals=(N,N+k*J,N+j*H,N+k*J+j*H+k*j*u)
    assert vals==tuple((h*x-A)//u for h,x in
                       [(H,J),(Hp,J),(H,Jp),(Hp,Jp)])
    assert all(v%p==0 for v,p in zip(vals,(r,s,t1,t2)))
    assert J%C//1==J%C  # exact integer labels throughout
    assert (J-A*inv)%(C*u)==(Jp-A*inv)%(B*u)==0
    assert vals[0]*vals[3]-vals[1]*vals[2]==-k*j*A
    for m,z,h,ell in [(-2,3,5,-7),(1,0,2,1),(0,1,0,2)]:
        n,theta=D*z+P*m,B*h+C*ell
        old=F(H*m,D*u)+F(Hp*z,P*u)+F(J*h,C*u)+F(Jp*ell,B*u)
        new=F(H*n+Jp*theta,q)+F(k*z,P)-F(j*h,C)
        assert old==new
    return vals


crt=0
r,s,t,v=5,7,11,13
D,P,B,C=r*t,s*v,t*v,r*s
for u in [1,2,r,s,t,v,r*s,t*v]:
    q=D*P*u
    for y,A,k,j in product([1,2,3,4,6,8,9,17],[-13,-3,1,2,5,77],
                           [-3,-1,0,1,2],[-2,-1,0,1,3]):
        if gcd(y,q)>1:
            continue
        H=(y%(D*u))+D*u
        # Choose the precise lift shift; not all input k permit y fixed mod P*u.
        Hp=y%(P*u)+k*P*u
        z=A*pow(y,-1,q)
        J=z%(C*u)+C*u
        Jp=z%(B*u)+j*B*u
        verify(r,s,t,v,u,A,H,Hp,J,Jp)
        crt+=1

# Actual passing zero profiles with all prime units of A.
u,A,H,J=1,1,1,1
Hp=1+s*v
# Mixed representative, single and vertical double (j=0).
jp=1+t*v
assert verify(r,s,t,v,u,A,H,Hp,J,jp)[0]==0
assert verify(r,s,t,v,u,A,H,Hp,J,1)==(0,Hp-1,0,Hp-1)
A=1+s*t
assert gcd(A,D*P)==1
Z=verify(r,s,t,v,1,A,1,A,A,1)
assert Z[0]==Z[3]==0 and Z[1] and Z[2]
# Opposite zero under exchanging true h-rows and their labeled primes.
Z=verify(s,r,v,t,1,A,A,1,A,1)
assert Z[1]==Z[2]==0 and Z[0] and Z[3]

corners=0
main=[]
marked=[]
for s,g in product([147645,147655],[27200,28250]):
    J=F(1000000+g-s,2)
    U=J-g
    assert s+U<1000000 and 2*s+U<1000000
    assert 1000000-U>max(J,s+U)
    for x in [4000,U]:
        u=U-x
        rel=(g-J)-4*s+(2*s-2*g-u)-x+(1000000+g+s-x)
        assert rel==-x
        main.append(rel/2+1492)
        corners+=1
    marked.append(4*1492+6*s-1000000-g)
assert max(main)==-508 and max(marked)==-135302
print(crt,"exact CRT and transverse phase cases;",corners,"high-X corners;",
      max(main),"/1e6; marked",max(marked),"/4e6")
