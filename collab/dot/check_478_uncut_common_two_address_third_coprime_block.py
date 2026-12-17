from itertools import product
from math import gcd

def inv(a,q):
    return pow(a,-1,q) if q>1 else 0

def units(q):
    return [a for a in range(q) if gcd(a,q)==1]

r,s,t1,t2=3,5,7,11
D=r*t1
blocks=((2,13),(4,13),(8,17),(13,2),(13,4),(13,8),(16,13),(13,16))
checks=miss=0
for (u,v),J2,k0,ell,Ae in product(blocks,(-5,-2,-1,1,2,5),(-17,-13,-1,1,13,17),(-2,1,4),(1,2,13)):
    c=u*v
    J1=u*J2; Q=s*t2*abs(J1); C=u*Q; big=c*Q
    k=c*k0
    if gcd(k0,Q)>1 or gcd(v,Q)>1:
        continue
    assert gcd(k,Q)==u and gcd(C,D*v*v)==1
    K=inv(v*k0,C)
    sg=1 if J2>0 else -1
    base=-17
    sharp=c*base+ell*r*s
    Rres=-sg*s*ell*Ae*inv(t1,c)
    UU=units(c)
    for al0 in UU[::max(1,len(UU)//8)]:
        for z in (-1,1):
            alpha=al0+z*c
            gamma=inv(alpha*t1*t2,c)+z*c
            La=(1-gamma*alpha*t1*t2)//c
            theta=base+ell*La*r*s
            a=J1+k0*alpha
            A0=-sg*k0*Ae*theta*inv(D,Q)%Q
            B0=sg*s*t2*ell*gamma*k0*Ae
            for nu in (-2,0,1,Rres*inv(alpha*alpha,u)-u,Rres*inv(alpha*alpha,u),1+Rres*inv(alpha*alpha,u)):
                ps=(nu+B0*inv(a,u))%u==0
                assert ps==((nu*alpha*alpha-Rres)%u==0)
                if not ps:
                    miss+=1
                    continue
                O=-sg*s*t2*ell*gamma*Ae+nu*alpha
                ev=(nu*alpha+Rres*inv(alpha,v))*inv(C,v)
                ect=-sg*nu*inv(k,s*t2)*(big//(s*t2))
                for n in (0,1,Q//u-1):
                    x0=(a+k*n)%Q
                    if gcd(x0,Q)>1:
                        continue
                    for t in (0,u-1):
                        y=(x0+t*Q)*K%C
                        assert y%u==alpha*inv(v,u)%u
                        assert (nu*y*y-Rres*inv(v*v,u))%u==0
                        lhs=(O+c*(nu*n+(A0+B0*n)*inv(x0,Q)))%big
                        rhs=(ect+C*ev+v*(nu*y-sg*Ae*sharp*inv(D*v*v*y,C)))%big
                        assert lhs==rhs
                        checks+=1

quot=0
for r in (2,4,8,13,16):
    for a,b,y in product(range(-r,r+1),range(-r,r+1),units(r)):
        w=gcd(a,r)
        if gcd(b,r)!=w:
            assert (a*y*y-b)%r
        else:
            q=r//w
            assert gcd(a//w,q)==gcd(b//w,q)==1
            assert ((a*y*y-b)%r==0)==((y*y-b//w*inv(a//w,q))%q==0)
        quot+=1

rows=0
for (u,v), D,Bbase,j in product(blocks,(21,35),(15,55,77),(1,2,3,6,8)):
    R=D*v*v; B0=Bbase*u*u; C=B0*j
    if gcd(C,R)>1:
        continue
    r0=inv(R,B0); b0=(1-R*r0)//B0
    for y in units(C)[::max(1,C//41)]:
        d=b0*C+R*y
        lo=R*r0*C-R*B0*y
        assert gcd(d,lo)==1 and lo%(R*B0)==0 and lo+B0*d==C
        assert d%u==(R*y)%u and d%v==j%v
        a=inv(d,abs(lo)) if lo else (1 if d==1 else -1)
        bp=(a*d-1)//lo if lo else 0
        assert (R*(a+B0*bp)*y-1)%C==0
        # Determinant-l integer conjugation: no slash phases at fixed unit level.
        # This uses all integer matrices with C0 a multiple of RB0.
        for A0,Bp,C0,D0 in ((11,17,R*B0,47),(7,-3,0,-11),(-5,7,-2*R*B0,13)):
            det=A0*D0-Bp*C0
            if gcd(det,R*B0)>1:
                continue
            x11=(R*A0-b0*C0)*r0-(R*Bp-b0*D0)*B0
            x22=(B0*R*A0+R*r0*C0)*b0//R+B0*R*Bp+R*r0*D0
            assert x11%u==A0%u and x22%u==D0%u
            assert x11%v==D0%v and x22%v==A0%v
        rows+=1

pc=[]
for U,V,T,H in ((0,213700,443100,-1),(0,284400,443100,6000),
                 (0,0,332800,-1),(0,0,404500,6000),
                 (20000,228500,443100,-1),(20000,299200,443100,6000),
                 (20000,0,347800,-1),(20000,0,419300,6000),
                 (25000,232250,443100,-1),(25000,303000,443100,6000),
                 (25000,0,352000,-1),(25000,0,423000,6000)):
    mx=-10**9
    for a,b,c,p,e,s in product(*[(x-5,x+5) for x in (146161,147033,147325,499179,60769,147650)]):
        f=a+b+c-p-e+s
        h=s if H<0 else H
        assert 0<h<2*s<T
        for g in (f-1000,f):
            assert g>=U
            for v,z,t,ch in product((0,V or g+2*s),(U,g),(0,h,T),(0,2000)):
                u=T-t
                beta=v-g-2*s
                Ct=min(t,h+max(0,t-2*s))
                K=(381952+64*(z-U+5*s-1000000+ch+beta+Ct)
                    +32*max(0,2*(v+t-4*s)-3*z)
                    +32*max(0,1000000-ch+u-8*s-z)
                    +14*max(0,1000000-ch-beta-t-5*s-z))
                mx=max(mx,K)
    pc.append(mx)
assert pc==[-58432,-74112,-183744,-72064,-84032,-99712,-183744,-97664,
            -84032,-93312,-126144,-104064]
assert checks>500 and miss>500 and quot>500 and rows>500
print(checks,miss,quot,rows,pc)
