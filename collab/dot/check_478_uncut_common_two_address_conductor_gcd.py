from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

rng=Random(478928)
P,L=5*7,5*7*11*13
r,s,t1,t2=5,7,11,13
cases=crt=nontr=zero=marks=0
for _ in range(25000):
    k=rng.choice((-6,-4,-3,-2,-1,1,2,3,4,6))
    J=rng.randint(-40,40)
    kap=rng.choice([i for i in range(-10,11) if i])
    Jp=J+k*kap
    if not J*Jp or J%r==0 or Jp%s==0 or J%t1==0 or Jp%t2==0: continue
    W=t1*rng.choice([i for i in range(-20,21) if i])
    Wp=t2*rng.choice([i for i in range(-20,21) if i])
    if (Wp-W)%k: continue
    A=((Wp-W)//k)*J-kap*W
    if A<=0 or gcd(A,L)>1:continue
    b,delta=rng.choice((1,2,3)),rng.choice((1,2,3))
    g=gcd(J,Jp); e=gcd(g,kap); J1,J1p=J//g,Jp//g
    D=delta*g
    beta=0 if D==1 else (pow(P,-1,D)+D//2)%D-D//2
    lam=(1-P*beta)//D
    d=rng.choice([i for i in range(1,min(A,30)+1) if A%i==0])
    for h in (-4,-1,1,4):
        for ell in (-3,-1,1,3,d*h*b*t1*t2*beta//(delta*e)):
            La=delta*e*ell-d*t1*t2*h*b*beta
            R=(La*P+d*h*b*t1*t2)//(delta*e)
            assert (delta*e)*R==La*P+d*h*b*t1*t2 and gcd(R,P)==1
            B=gcd(J1,k*A*R)
            assert B>=1 and (k*A*R)%B==0 and J1%B==0 and k*A*R!=0
            marks+=int(B>1)
            if not La:
                assert R%(t1*t2)==0 and abs(R)>=t1*t2
                zero+=1
            cases+=1
            nontr+=int(e<g)
            if e==g:
                assert R==d*h*b*lam*t1*t2+ell*P
                if A%(d*g): continue
                common=k*(A//(d*g))
                # Signed-modulus comparison of the two exact inverse fractions.
                den=s*t2*J1
                z1=F(-h*b*lam*(k*A//g)*pow(r*J1p,-1,abs(s*J1)),s*J1)
                z2=F(-ell*common*pow(t1*J1p,-1,abs(t2*J1)),t2*J1)
                z3=F(-common*R*pow(r*t1*J1p,-1,abs(den)),den)
                assert (z1+z2-z3).denominator==1
                crt+=1
assert cases>5000 and nontr>200 and crt>200 and zero>200
assert F(1492,10**6)-F(6000,2*10**6)==F(-1508,10**6)
ep=0
for M,B,p in product(range(1,35),range(1,17),range(1,15)):
    first=[J for J in range(-M,M+1) if J and J%B==0]
    assert len(first)==2*(M//B)
    for J in first:
        adj=[Jp for Jp in range(-M,M+1) if Jp!=J and (Jp-J)%p==0]
        assert len(adj)<=2*((2*M)//p)
        ep+=1
assert marks>100
assert F(1492,10**6)-F(6345,2*10**6)==F(-3361,2*10**6)
print(cases,nontr,crt,zero,marks,ep)
