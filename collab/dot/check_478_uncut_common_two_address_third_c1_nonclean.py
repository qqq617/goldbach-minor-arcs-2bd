from fractions import Fraction as F
from itertools import product
from math import gcd

shift = crt = cancel = 0
for r,s,t1,p in ((5,7,11,13),(7,11,13,17),(11,13,17,19)):
    D=r*t1
    for de,b,d,e,h,ell in product((1,3),(1,2),(1,2,4),(1,2,3),
                                  (-7,-4,1,3),(-101,-17,1,49)):
        if gcd(de*e,r*s)>1 or gcd(d*b*h,r*s)>1:
            continue
        beta=pow(r*s,-1,de*e) if de*e>1 else 0
        Lbeta=(1-beta*r*s)//(de*e)
        th=d*h*b*Lbeta*t1*p+ell*r*s
        ls=F(d*t1*p*h*b,de*e)*(beta-F(1,r*s))
        assert F(th,r*s)==ell-ls and th%s!=0
        assert (th%p==0)==(ell%p==0)
        shift+=1
    for sg, J1, Ae, th1 in product((-1,1),(1,2,3,4,6,8,p,2*p),(1,2,3),(-3,1,4)):
        C=s*J1
        if gcd(C,D)>1:
            continue
        Q=p*C
        y=(-sg*Ae*p*th1*pow(D,-1,Q))%Q
        for nu in (-7,-3,1,2,8):
            if nu%p==0:
                continue
            if C%p==0:
                step=Q//p
                for x in range(1,min(80,Q)):
                    if gcd(x,Q)>1:
                        continue
                    v=[(nu*(x+i*step)+y*pow(x+i*step,-1,Q))%Q for i in range(p)]
                    assert set(v)=={(v[0]+j*step)%Q for j in range(p)}
                    cancel+=1
            else:
                z=-sg*Ae*th1*pow(D*p,-1,C)
                pc,cp=pow(C,-1,p),pow(p,-1,C)
                for x in range(1,min(80,Q)):
                    if gcd(x,Q)>1:
                        continue
                    xp,xc=x%p,x%C
                    xx=cp*xc % C
                    vb=F(nu*x+y*pow(x,-1,Q),Q)-F(nu*pc*xp,p)
                    vb-=F(nu*xx+z*pow(xx,-1,C),C)
                    assert vb.denominator==1
                    crt+=1

# Exterior corner checks. Relative numerators over 128e6; native over 256e6.
scales=[]
for a,b,c,pi,eta,s in product(*[(x-5,x+5) for x in
                                 (146161,147033,147325,499179,60769,147650)]):
    f=a+b+c-pi-eta+s
    for g in (f-1000,f):
        scales.append((s,g))
rows=[]
for vcap,T,H,ps,omega,zeta in (
    (213700,443100,-1,(0,1),0,0),
    (284400,443100,6000,(0,),0,0),
    (260000,443100,6000,(0,1),0,0),
    (0,332800,-1,(0,),0,0),
    (0,404500,6000,(0,),0,0),
    (0,443100,-1,(1,),1,0),
    (0,443100,6000,(1,2),1,0),
    (270000,443100,-1,(1,2),1,0),
    (0,443100,-1,(1,2),1,1),
):
    pair=[]
    for p in ps:
        mx=-10**9
        for s,g in scales:
            h=s if H<0 else H
            end=T-p*s
            assert end>=0
            assert not vcap or vcap<g+2*s
            for v in (0,vcap or g+2*s):
                V=v-g-2*s
                for X in (0,h,end):
                    if not 0<=X<=end:
                        continue
                    u=T-X
                    for chi in (0,2000):
                        C=min(X,h+max(0,X-2*s))
                        E=(64*(5*s-1000000+chi+V+C+max(0,v+X-4*s)-omega*s)
                           +32*max(0,1000000-chi+u+(p-zeta)*s-8*s)
                           +14*max(0,1000000-chi-V-X-5*s+(p-zeta)*s))
                        mx=max(mx,E)
        pair.append(mx)
    rows.append(pair)
assert rows==[
    [-440384,-660440],[-456064],[-3579264,-895050],
    [-565696],[-454016],[-4670670],[-7220280,-428390],
    [-7294720,-503050],[-11462340,-4670670]
]
assert [max(row)+381952 for row in rows]==[
    -58432,-74112,-513098,-183744,-72064,-4288718,-46438,-121098,-4288718
]

# Correct normalized d/e elimination, at non-integer dyadic exponent examples.
for s,g in scales[::27]:
    for d,e,u,x,p in product((0,7000,120000),(0,4200,93000),
                             (0,50000,150000,310000),(0,12000,220000,480000),(0,1,2)):
        T=443100
        if u<p*s or u+x>T+d-e:
            continue
        h=s
        v=g+2*s
        C=lambda y:min(y,h+max(0,y-2*s))
        N=(64*(5*s-1000000+C(x)+max(0,v+x-4*s))-128*d
           +32*max(0,1000000-d-e+u+p*s-8*s)
           +14*max(0,1000000-2*e-x-5*s+p*s))
        x0=min(x,T-p*s)
        assert x0>=0
        U=T-x0
        N0=(64*(5*s-1000000+C(x0)+max(0,v+x0-4*s))
           +32*max(0,1000000+U+p*s-8*s)
           +14*max(0,1000000-x0-5*s+p*s))
        assert N<=N0

print(shift,crt,cancel,rows)
