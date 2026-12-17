from itertools import product
from fractions import Fraction as F
from math import gcd,lcm

center=(146161,147033,147325,499179,60769,147650)
mx={}
for w in product((-5,5),repeat=6):
    a,b,c,p,e,s=[u+v for u,v in zip(center,w)]
    n=a+b+c; q=p+e; f=n-q+s; h=n+q+s-10**6
    R=2*s-h
    assert 2*f+h<2*s
    E={"raw1":64*(h+2*s-n)+32*f-25*110000,
       "raw2":64*(h+2*s-n)+32*(f+h)-57*110000,
       "raw3":64*(2*s-n)+32*(f+h)+14*s,
       "alphaerr":71*f-50*s}
    for k in ("old","new"):
        loss=32*min(s,4*s-500000) if k=="old" else 32*s
        D=0 if k=="old" else s
        B1=64*(h-n)+96*s+32*f-loss
        B2=96*h+64*(s-n)-loss
        E[k+"1"]=B1
        E[k+"2"]=B1+32*(f+R-D)+7*110000
        E[k+"3"]=B2+32*(f+R-D)
        E[k+"4"]=B2+7*(f+R-43000)
    for k,v in E.items():
        mx[k]=max(mx.get(k,-10**10),v)
assert mx=={"raw1":-1659536,"raw2":-438832,"raw3":-1583070,
            "alphaerr":-5376929,"old1":-6534336,"old2":-151088,
            "old3":-1809376,"old4":-6495226,"new1":-8359456,
            "new2":-6701168,"new3":-8359456,"new4":-8320346}

counts=[0,0,0,0]
pr=(11,13,17,19)
L=11*13*17*19
for m in range(1,2*L):
    hit=[p for p in pr if m%p==0]
    zones=[m%p==0 and all(m%q for q in pr[:i]) for i,p in enumerate(pr)]
    assert sum(zones)==bool(hit)==(gcd(m,L)>1)
    counts[0]+=1
for p1,p2 in ((11,13),(13,17),(17,19)):
    P=p1*p2; R=min(pr)//2
    for p0,d,T in product(pr,(1,2,3,5,p1,p2,P,2*P,19*P),(1,3,13,45,128,371,1636,9376)):
        D=lcm(d,p0); b=gcd(D,P)
        if b==P:
            assert D>=P and R*p0<=P
            assert F(T,D)*R*R<=R*(F(T,p0)+P)
            counts[1]+=1
        else:
            assert (F(T,D)+F(P,b))*R<=R*(F(T,p0)+P)
            counts[2]+=1
for a,M,K,G,s0,d0 in product((1,2,3,5),(1,11,38,141),(1,5,19,143),(1,2,3,5),range(3,11),range(1,40)):
    L0=s0**4
    if G*G*M<L0 and F(K,G*G)<=d0:
        assert F(K*M,a*L0*d0)<1
        counts[3]+=1
print(mx,counts)
