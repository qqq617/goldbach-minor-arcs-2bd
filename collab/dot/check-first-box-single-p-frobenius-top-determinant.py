from fractions import Fraction as F
from itertools import product
from math import gcd

frame=tuple(tuple(map(F,s.split())) for s in (
    ".14995 .15005",".25995 .26005",".199815 .20006",
    ".49995 .50000",".06245 .06250"))
worst={}
for x,y,d,p,e in product(*frame):
    N=x+y; B=p+e-d; H=N+d+p+e-1; J=2*d-H; tau=J-d
    assert tau>0
    vals={"b196":2*d-F(1,2)+F(".196")/2,
          "b1":2*d-F(1,2)+tau/2,
          "signed j170":2*d-F(1,2)+(tau+F(".170"))/2}
    for k,v in vals.items():worst[k]=max(worst.get(k,v),v)
for k,v in worst.items():
    assert v<0
    print(k,f"{float(v):.12f}",v)

Ms={}
for w,n,c,z in product(range(1,7),range(1,7),range(-5,6),range(-5,6)):
    if gcd(w,n)!=1:continue
    A=w*z-n*c
    if 1<=A<=27:Ms.setdefault(A,[]).append((w,n,c,z))
relative=comp=sgn=exact=lines=0
for A,M in Ms.items():
    for w,n,c,z in M:
        seen={}
        for W,N,C,Z in M:
            raw=(W*z-N*c,-W*n+N*w,C*z-Z*c,-C*n+Z*w)
            T=w*N-n*W
            for d in range(1,A+1):
                if A%d:continue
                assert all(r%d==0 for r in raw)==(T%d==0)
                comp+=1
            b=A//gcd(A,*raw)
            assert b==A//gcd(A,T)
            j=T//(A//b)
            assert T==(A//b)*j and gcd(b,j)==1
            if b>1:
                assert j!=0 and b*abs(T)>=A
                sgn+=j<0;exact+=1
            if T==0:assert (w,n)==(W,N) and b==1
            if T in seen:
                W0,N0=seen[T]
                assert (W-W0)%w==0 and (N-N0)%n==0
                assert (W-W0)//w==(N-N0)//n
                lines+=1
            else:seen[T]=(W,N)
            relative+=1
assert sgn and exact>sgn
print("relative pairs",relative,"composite divisor tests",comp,
      "nonzero exact b>1",exact,"negative j",sgn,"grid checks",lines)
