#!/usr/bin/env python3
import math, random, collections
rng=random.Random(478)
def divs(n):
    return [d for d in range(1,n+1) if n%d==0]
def mu(n):
    res=1;j=2
    while j*j<=n:
        if n%j==0:
            n//=j;res=-res
            if n%j==0:return 0
        j+=1
    return -res if n>1 else res

seen=0
for it in range(8000):
    p=11*13
    C=rng.randrange(1,501)
    if math.gcd(C,p)>1:continue
    nu=rng.randrange(-500,501)
    if not nu or math.gcd(nu,p)>1:continue
    ds=rng.choice((1,2,3,6))
    d1=ds*rng.choice((1,2))
    cA=rng.choice((1,2,3,5))
    Dstar=d1*cA//ds; sign=rng.choice((-1,1))
    b=sign*Dstar*C
    M=abs(b)*p//Dstar
    x=rng.randrange(1,M)
    while math.gcd(x,M)>1:x=rng.randrange(1,M)
    A2=rng.randrange(1,100)
    while math.gcd(A2,M)>1:A2=rng.randrange(1,100)
    bv=pow(x,-1,M)
    parent=(-A2*nu*bv)%M
    m=math.gcd(C,nu)
    Deltas=collections.Counter()
    for d in divs(m):
        qb=C//d;nu0=nu//d
        assert sum(mu(e) for e in divs(math.gcd(qb,nu0)))==int(d==m)
        for E in divs(math.gcd(qb,nu0)):
            D=d*E
            q1=sign*C//D;v=sign*nu//D
            assert Dstar*D*q1==b and D*v==sign*nu
            Nc=abs(q1)*p
            sub=(-A2*(nu//D)*pow(x,-1,Nc))%Nc
            assert (sub*D-parent)%M==0
            Deltas[(D,q1,v)]+=mu(E)
    assert Deltas[(1,sign*C,sign*nu)]==1
    assert all(v==0 for (D,qq,nn),v in Deltas.items() if D>1)
    seen+=m>1
assert seen>1000
print(seen,'nonprimitive physical b/ν witnesses to the surviving formal row')
