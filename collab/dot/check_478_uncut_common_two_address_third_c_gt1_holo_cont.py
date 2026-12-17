from itertools import product
from math import gcd
from fractions import Fraction as F

pairs=geo=para=0
for c in range(1,65):
    U=[x for x in range(c) if gcd(x,c)==1]
    for y in U:
        yi=pow(y,-1,c) if c>1 else 0
        actual={(al*yi%c,pow(al,-1,c)*yi%c) for al in U} if c>1 else {(0,0)}
        expected={(x,z) for x,z in product(U,U) if (x*z*y*y-1)%c==0}
        assert actual==expected
        pairs+=len(expected)

D=5*11
s,t2=7,13
for c,dk in product((2,3,4,8,9,12,16,18,25,32),(1,2,3,17)):
    if gcd(c,D*s*t2*dk)>1:
        continue
    Rp=D*c*c
    B=s*t2*dk
    q=Rp*B
    Dinv=pow(Rp,-1,B)
    Binv=(1-Rp*Dinv)//B
    # Canonical scaling = triangular scaling times translation -Binv/Rp.
    assert -F(Rp*Binv,Rp)==-Binv
    assert 1-B*Binv==Rp*Dinv
    for z in range(-4,5):
        par=(1-B*Rp*z,Rp*z,-B*B*Rp*z,1+B*Rp*z)
        assert par[0]*par[3]-par[1]*par[2]==1
        assert par[2]%q==0 and par[3]%c==1%c
        para+=1
    for j in range(1,10):
        Q=B*j
        if gcd(Q,Rp)>1:
            continue
        for v in range(1,min(37,Q)):
            if gcd(v,Q)>1:
                continue
            x=pow(Rp*v,-1,Q)
            z=(Rp*x*v-1)//Q
            g11=Rp*Dinv*x-B*z
            g12=Binv*x+z
            g21=Rp*(Dinv*Q-B*v)
            g22=Binv*Q+Rp*v
            assert g11*g22-g12*g21==1 and g21%q==0
            assert g11+B*g12==x and g21+B*g22==Q
            assert -g21*Binv+g22*Rp*Dinv==Rp*v
            assert (g22-j)%c==0
            assert gcd(B,q//B)==1
            geo+=1

out=[]
for V,T,H in ((0,344000,-1),(0,443100,6000),(224000,443100,-1)):
    mx=-10**9
    for a,b,c,pi,eta,s in product(*[(v-5,v+5) for v in
                                     (146161,147033,147325,499179,60769,147650)]):
        f=a+b+c-pi-eta+s
        h=s if H<0 else H
        assert T<4*s
        for g in (f-1000,f):
            assert g+2*s<4*s
            for v in (0,V or g+2*s):
                beta=v-g-2*s
                for chi in (0,2000):
                    E=5*s-1000000+chi+beta+h+max(0,T-2*s)+2*g
                    mx=max(mx,E)
    out.append(mx)
assert out==[-6878,-49433,-7339]
assert [e+5968 for e in out]==[-910,-43465,-1371]
print(pairs,geo,para,out)
