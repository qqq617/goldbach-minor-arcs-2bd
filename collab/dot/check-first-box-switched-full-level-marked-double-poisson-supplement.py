#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm

r,rp,p,pp=5,7,11,13
roles=(r,rp,p,pp)
Q=r*rp*p*pp
q1=p*r
S=p*pp
SETS=[{a for i,a in enumerate(roles) if mask&(1<<i)} for mask in range(16)]
def ppd(xs):
    ans=1
    for x in xs: ans*=x
    return ans
def info(e1set,M,c,t):
    b0=gcd(q1,M)
    qprime=q1//b0
    B=ppd(({r,pp}^{a for a in roles if b0%a==0})^e1set)
    if c%(Q//B) or gcd(c,B)!=1:return
    h=gcd(t,c);t0=t//h;c0=c//h
    Jc=gcd(qprime,c);Js=qprime//Jc
    B1=B//Js;C0=c//(h*Jc)
    e1=ppd(e1set)
    am=pow(e1*S,-1,t) if t>1 else 0
    beta=pow(M,-1,qprime) if qprime>1 else 0
    return B,h,t0,c0,Jc,Js,B1,C0,am,beta,b0
def check(e1set,M,c,t,x,xi,eta,A):
    B,h,t0,c0,Jc,Js,B1,C0,am,beta,b0=info(e1set,M,c,t)
    assert gcd(x,c)==gcd(A,Q)==1
    assert (xi-t0*x-c0*am)%(c*t0)==0
    assert (eta-Js*A*pow(B*x,-1,c)-(c//Jc)*beta)%(c*Js)==0
    D=B1*xi*eta-A*t0
    assert D%C0==0
    K=D//C0
    V=M*eta-h*C0
    W=M*K-h*B1*xi
    assert V%Js==W%Jc==0 and V*K-eta*W==A*t
    assert V or W
    if V==0: assert Jc==1 and A*t%eta==0 and C0==M*eta//h
    if W==0: assert Js==1 and K and A*t%K==0 and B1*xi==M*K//h
    if K==0: assert B1==Jc==1 and e1set=={p,pp}
    if M==0 and eta==0: assert c and A%c==0 and B==Q and e1set=={r,rp}
    if M==0 and xi==0: assert c==t and B==Q and e1set=={r,rp}
    if B1*xi*eta!=0:
        for a in roles:
            if b0%a==0 and M:
                assert B1%a==0 or C0%a==0
    return K,V,W

zerosV=zerosW=zerosK=modeaxes=0
for e1set,M,t,w in product(SETS,(1,2,3,5,11,15,33),(1,2,3,4),(1,2,3,4,6)):
    B=ppd(({r,pp}^{a for a in roles if gcd(q1,M)%a==0})^e1set)
    c=(Q//B)*w
    row=info(e1set,M,c,t)
    if row is None:continue
    B,h,t0,c0,Jc,Js,B1,C0,am,beta,b0=row
    for x in range(min(c,8)):
        if gcd(x,c)>1:continue
        xi=t0*x+c0*am+c*t0
        # Literal V=0, choose the true A class from the second congruence.
        if Jc==1 and h*C0%M==0:
            eta=h*C0//M
            assert (eta-(c//Jc)*beta)%Js==0
            a0=((eta-(c//Jc)*beta)//Js)*(B*x)%c
            for k in range(1,40):
                A=a0+k*c
                if gcd(A,Q)==1:
                    K,V,W=check(e1set,M,c,t,x,xi,eta,A)
                    assert V==0
                    zerosV+=1;zerosK+=K==0
                    break
        # Literal W=0, retain genuine t0=1 here for a simple exact test.
        if Js==1 and t0==1 and h*B1*xi%M==0:
            K0=h*B1*xi//M
            for eta in range(1,45):
                A=B1*xi*eta-C0*K0
                if A<=0 or gcd(A,Q)>1:continue
                if (eta-A*pow(B*x,-1,c)-(c//Jc)*beta)%c:continue
                K,V,W=check(e1set,M,c,t,x,xi,eta,A)
                assert W==0 and K==K0
                zerosW+=1;break
        # Set B1=Jc=1, fix t0=1 and force the true reduced K=0.
        if B1==Jc==t0==1:
            for j in range(1,20):
                eta=h*C0*beta+Js*j
                A=xi*eta
                if A<=0 or gcd(A,Q)>1:continue
                if (eta-Js*A*pow(B*x,-1,c)-c*beta)%(c*Js):continue
                K,V,W=check(e1set,M,c,t,x,xi,eta,A)
                assert K==0
                zerosK+=1;break

for t in (2,3,4,6,8):
    for c in (t, t*2+1):
        row=info({r,rp},0,c,t)
        if row is None:continue
        B,h,t0,c0,Jc,Js,B1,C0,am,beta,b0=row
        for x in range(1,c):
            if gcd(x,c)>1:continue
            xi0=t0*x+c0*am
            # eta=0 when c|A and A stays prime to the true right roles.
            A=c
            if gcd(A,Q)==1:
                check({r,rp},0,c,t,x,xi0,0,A);modeaxes+=1
            if xi0%(c*t0)==0:
                A=1; eta=A*pow(B*x,-1,c)%c
                assert eta
                check({r,rp},0,c,t,x,0,eta,A);modeaxes+=1
assert min(zerosV,zerosW,zerosK,modeaxes)>0
print(f"{zerosV} V-zero rows, {zerosW} W-zero rows, {zerosK} K-zero rows, {modeaxes} literal M=0 axes")
corners=[]
for x,y,d,pi_,eta_ in product(*[tuple(map(F,a)) for a in [
    ('.14995','.15005'),('.25995','.26005'),('.199815','.20006'),
    ('.49995','.50000'),('.06245','.06250')]]):
    N=x+y; B=pi_+eta_-d
    f=N-B; H=2*d-(1-N-B)
    corners.append((f-d,f+H-N-d,f+d-N,f-N,-1,f+H-2*d,
                    f+H-N-2*d,f+H-N-4*d,f+2*H-N-2*d))
worst=list(map(max,zip(*corners)))
assert worst==list(map(F,["-.152300","-.389840","-.162280","-.362340","-1",
                         "-.179800","-.589900","-.989530","-.417240"]))
print([float(v) for v in worst])
