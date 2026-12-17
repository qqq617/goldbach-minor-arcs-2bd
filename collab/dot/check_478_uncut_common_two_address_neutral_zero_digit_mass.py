from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

rng=Random(119037)
passed=nonunit_k=neg_j=0
for _ in range(24000):
    J=rng.choice([-1,1])*rng.randint(2,150)
    k=rng.choice([-1,1])*rng.randint(1,11)
    kap=rng.randint(-28,28)
    Jp=J+k*kap
    t1,t2=rng.sample((17,19,23,29,31,37),2)
    if not Jp or gcd(J,Jp)>1 or J%t1==0 or Jp%t2==0:
        continue
    assert gcd(J,k)==1
    d=rng.randint(1,60)
    a0=rng.randint(1,600)
    Ab=d*a0
    if gcd(Ab*k,t1*t2)>1:
        continue
    Q=t2*abs(J)
    assert gcd(Jp*t1,Q)==1
    ff=(-k*a0*pow(Jp*t1,-1,Q))%Q
    for t in [-2,-1,0,1,2]:
        f=ff+t*Q
        assert (a0+kap*t1*f)%J==0
        h20=(a0+kap*t1*f)//J
        W=d*t1*f
        Wp=W+d*k*h20
        assert Wp%t2==0 and J*Wp-Jp*W==k*Ab
        assert J*h20-kap*t1*f==a0
    for j in range(4):
        f=rng.randint(-3*Q,3*Q)
        c1=(a0+kap*t1*f)%J==0
        c2=(Jp*t1*f+k*a0)%Q==0
        assert (c1 and c2)==((f-ff)%Q==0)
    passed+=1
    nonunit_k+=gcd(k,Ab)>1
    neg_j+=J<0

for S,G,J0,d in product((17,53,113),(2,3,5,7),(700,1250),(1,2,17,37)):
    W0=S*J0
    B=F(J0,G)
    digit=F(S,S*S)
    neutral=F(W0,d*S*S*J0)
    comp=S*W0*B
    assert digit*neutral*S**4*J0*B/comp==F(1,d*S)

wedge=[(0,0),(24500,0),(0,3100),(24500,27600)]
assert all(0<=d<=h+3100 and 2*h+d<=76600 and d<=44000 for h,d in wedge)
m=max(2984+24500-s for s in (147645,147655))
assert m==-120161
assert passed>10000 and nonunit_k>1000 and neg_j>5000
print("true passing progressions",passed,"including k nonunit A_b",nonunit_k,"and signed J",neg_j)
print("native maximum",m,"/2000000")
