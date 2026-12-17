#!/usr/bin/env python3
import math, random
R=random.Random(478)
def fiber(Q,p,P,ell,D,U,f,xi,eta,n,h,missing):
    c=Q*f
    beta=(Q//P)*(U*pow(Q//P,-1,P)%P)
    x=(eta-f*beta)%c
    if math.gcd(x,c)>1:return []
    vals=[]
    for v in range(p):
        alpha=(Q//p)*v
        if any((alpha*D-ell*h)%l for l in primes_p if l not in missing):continue
        if ((xi+f*alpha)*x-n)%c==0:
            vals.append(tuple(alpha%l for l in primes_p))
    assert len(vals)<=1
    return vals
for k in range(6000):
    r,s,rp,t=R.sample((3,5,7,11,13),4)
    q=r*s*rp*t; qm=q//t; p=r*s; P=r*rp; primes_p=(r,s)
    f=R.choice((1,2,r,s,rp,t,t*t,t*r,2*t*t))
    ell,n,D,U=R.choice((1,2,4)),R.choice((2,4,8,16)),R.choice((-4,-2,2,4)),R.randrange(-20,21)
    h=R.randrange(-2*p,2*p+1); missing=R.choice(((),(r,),(s,),(r,s)))
    if k%2:
        beta=(qm//P)*(U*pow(qm//P,-1,P)%P)
        x=R.randrange(1,qm*f)
        while math.gcd(x,qm*f)>1:x=R.randrange(1,qm*f)
        v=(h*ell*pow((qm//p)*D,-1,p))%p
        v=next(w for w in range(p) if all((w-v)%l==0 for l in primes_p if l not in missing))
        xi=n*pow(x,-1,qm*f)-f*(qm//p)*v+qm*f*R.randrange(-1,2)
        eta=x+f*beta+qm*f*R.randrange(-1,2)
    else: xi,eta=R.randrange(-10000,10001),R.randrange(-10000,10001)
    passive=fiber(qm,p,P,ell,D,U,f,xi,eta,n,h,missing)
    full=fiber(q,p,P,ell,D,U,f,xi,eta,n,h,missing)
    want=passive if (xi*eta-n)%(t*f)==0 else []
    assert full==want,(k,passive,full,want)
print('6000 exact full/passive CRT fibre checks, including missing r/s and f divisible by t')
