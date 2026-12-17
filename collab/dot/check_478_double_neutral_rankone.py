#!/usr/bin/env python3
import math, random
Z=random.Random(478)
def phi(Q,Rc,w,r,s,rp,t,ell,D,J,U,f,xi,eta,n,h,missing):
    p=r*s
    P=r*(rp if (Rc%rp)==0 else 1)
    b=U*pow(J*(Rc//P),-1,P)%P
    beta=(Rc//P)*b
    C=Rc*f
    x=(eta-f*beta)%C
    if math.gcd(x,C)>1:return None
    ix=w*xi
    ans=[]
    for v in range(p):
        alpha=(Q//p)*v
        if any((alpha*D-ell*h)%l for l in [r,s] if l not in missing):continue
        if ((ix+f*alpha)*x-n)%C==0:ans.append(tuple(alpha%l for l in (r,s)))
    assert len(ans)<=1
    return ans[0] if ans else None

zs=0
for i in range(9000):
    r,s,rp,t=Z.sample((5,7,11,13,17,19),4)
    p=r*s
    NR=2**Z.randrange(0,3);w=3**Z.randrange(0,4)
    Rc0=p*NR;Q0=Rc0*w
    f=Z.choice((1,2,r,s,rp,t,t*t,rp*rp,t*rp,2*t*t))
    ell,n=Z.choice((1,23)),Z.choice((1,23,29,31))
    D,J,U=Z.choice((-2,2,-4,4)),Z.choice((1,2,4)),Z.randrange(-30,31)
    h=Z.randrange(-2*p,2*p+1); missing=Z.choice(((),(r,),(s,),(r,s)))
    if i%3==0:
        xi,eta=Z.randrange(-15000,15001),Z.randrange(-15000,15001)
    else:
        C=Rc0*f
        x=Z.randrange(1,C)
        while math.gcd(x,C)>1:x=Z.randrange(1,C)
        beta=(Rc0//r)*(U*pow(J*(Rc0//r),-1,r)%r)
        v=(h*ell*pow((Q0//p)*D,-1,p))%p
        v=next(j for j in range(p) if all((j-v)%l==0 for l in (r,s) if l not in missing))
        xi=n*pow(w*x,-1,C)-f*(Rc0//p)*v+C*Z.randrange(-1,2)
        eta=x+f*beta+C*Z.randrange(-1,2)
    if i%101==0:   # force doubly passive zero-left-frequency examples
        f=1;xi=0
        for eta in range(1,Rc0+1):
            z=phi(Q0,Rc0,w,r,s,rp,t,ell,D,J,U,f,xi,eta,n,h,missing)
            if z is not None:break
    z=phi(Q0,Rc0,w,r,s,rp,t,ell,D,J,U,f,xi,eta,n,h,missing)
    if z is not None:
        assert (w*xi*eta-n)%f==0 and eta
        zs+=(xi==0)
        k=(w*xi*eta-n)//f
    for a,b in ((1,0),(0,1),(1,1)):
        z2=phi(Q0*t**a*rp**b,Rc0*t**a*rp**b,w,r,s,rp,t,ell,D,J,U,f,xi,eta,n,h,missing)
        expect=z if z is not None and (not a or k%t==0) and (not b or (J*k-U*w*xi)%rp==0) else None
        assert z2==expect
        if z is not None and xi==0: assert z2 is None
assert zs>10
print('9000 exact four-level double-centering cases incl.',zs,'actual zero-left passive fibres')
