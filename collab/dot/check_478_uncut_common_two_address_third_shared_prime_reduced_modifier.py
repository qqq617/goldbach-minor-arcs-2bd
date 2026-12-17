from itertools import product
from math import gcd

def inv(a,q):
    return pow(a,-1,q) if q>1 else 0

def units(q):
    return [a for a in range(q) if gcd(a,q)==1]

def rad(n):
    R=1
    p=2
    while p*p<=n:
        if n%p==0:
            R*=p
            while n%p==0:
                n//=p
        p+=1
    return R*n

def mobius(n):
    s=1
    p=2
    while p*p<=n:
        if n%p==0:
            n//=p
            s=-s
            if n%p==0:
                return 0
        p+=1
    return s*(-1 if n>1 else 1)

def divisors(n):
    return [j for j in range(1,n+1) if n%j==0]

r,s,t1,t2=5,7,11,13
D=r*t1
blocks=((4,2),(8,2),(8,4),(9,3),(12,6),(36,6),(36,12))
checks=reductions=displaced=counts=ie=0
for (cR,u),cE,j,k0,ell,Ae in product(blocks,(1,17,19),(-7,-5,-2,-1,1,2,5,7),(-19,-1,1,17),(-8,-3,1,4),(1,4,9)):
    if gcd(cR//u,j)>1:
        continue
    J1=u*j
    if gcd(cR,J1)!=u or gcd(rad(cR),J1)!=rad(cR):
        continue
    sg=1 if J1>0 else -1
    Q=s*t2*abs(J1); C=cR*Q; c=cR*cE; big=c*Q
    if gcd(Q,D*cE*k0)>1:
        continue
    assert gcd(C,cE*k0*D)==1
    K=inv(cE*k0,C)
    F=J1*K%cR
    base=-17
    sharp=c*base+ell*r*s
    rR=cR//gcd(cR,ell*Ae)
    if ell*Ae%(cR//u)==0:
        assert u%rR==0
    ste=max(1,big//25)
    for w in range(-13,big,ste):
        x=J1+k0*w
        W=(gcd(w,c)==1 and gcd(x,Q)==1)
        assert W==(gcd(w,cE)==1 and gcd(x*K,C)==1)
        counts+=1
        if not W:
            continue
        gamma=inv(w*t1*t2,c)
        h=(1-gamma*w*t1*t2)//c
        th=base+ell*h*r*s
        y=x*K%C
        assert gcd(y,cR)==gcd(y-F,cR)==1
        BR=-ell*Ae*inv(cE**3*k0*t1*t2,cR)
        local=BR*inv(y*(y-F),cR)%cR
        pure=BR*inv(y*y,cR)%cR
        if ell*Ae%(cR//u)==0:
            assert local==pure
            assert (cR//rR)*(BR//(cR//rR))*inv(y*y,rR)%cR==local
            reductions+=1
        elif local!=pure:
            displaced+=1
        for nu in (-7,0,1,18):
            original=(nu*w-sg*s*t2*ell*gamma*Ae
                 -sg*c*k0*Ae*th*inv(D*x,Q))%big
            E=(nu*w-sg*s*ell*Ae*inv(t1*w,cE))*inv(C,cE)%cE if cE>1 else 0
            ex=-sg*nu*inv(cE*k0,cR*s*t2)*(C//(cR*s*t2))
            middle=nu*y-sg*Ae*sharp*inv(D*cE*cE*y,C)
            target=(C*E+cE*(ex+middle+(C//cR)*local))%big
            assert original==target
            checks+=1

for cR,u in blocks:
    rr=rad(cR//u)
    for cE,d,j in product((1,17,19),(1,23,29),range(1,50)):
        assert gcd(cR,cE*d)==1 and gcd(cE,d)==1
        countsigned=sum(mobius(i) for i in divisors(rr) if j%i==0)
        assert countsigned==int(gcd(j,cR//u)==1)
        if gcd(j,D*cE)>1:
            continue
        C=s*t2*cR*u*d*j
        for i in divisors(rr):
            if not j%i==0:
                continue
            R=D*cE*cE
            B0=s*t2*cR*u*d*i
            assert C%B0==0 and gcd(R,B0)==1
            r0=inv(R,B0)
            b0=(1-R*r0)//B0
            for y in (1,-1,C+1):
                dr=b0*C+R*y
                lo=R*r0*C-R*B0*y
                assert gcd(lo,dr)==1 and lo+dr*B0==C
                assert dr%cR==R*y%cR and dr%cE==(C//B0)%cE
                ie+=1

pc=[]
for Z,V,T,H in ((0,213700,443100,-1),(0,284400,443100,6000),
                (0,0,332800,-1),(0,0,404500,6000),
                (20000,223500,443100,-1),(20000,294200,443100,6000),
                (20000,0,342800,-1),(20000,0,414300,6000)):
    mx=-10**9
    for a,b,c,p,e,s in product(*[(x-5,x+5) for x in (146161,147033,147325,499179,60769,147650)]):
        f=a+b+c-p-e+s
        h=s if H<0 else H
        assert 0<h<2*s<T
        for g in (f-1000,f):
            assert g>=Z
            for zR,zE in ((Z,0),(Z,g-Z),(g,0)):
                z=zR+zE
                for v,zu,t,ch in product((0,V or g+2*s),(0,zR),(0,h,T),(0,2000)):
                    u=T-t; beta=v-g-2*s
                    ct=min(t,h+max(0,t-2*s))
                    K=(381952+64*zE+32*zu+64*(5*s-1000000+ch+beta+ct)
                        +32*max(0,2*(v+t-4*s)-3*zE-2*zR-zu)
                        +32*max(0,1000000-ch+u-8*s-z)
                        +14*max(0,1000000-ch-beta-t-5*s-z))
                    mx=max(mx,K)
    pc.append(mx)
assert pc==[-58432,-74112,-183744,-72064,-84032,-99712,-183744,-97664]
assert checks>1000 and reductions>1000 and displaced>1000 and counts>1000 and ie>1000
print(checks,reductions,displaced,counts,ie,pc)
