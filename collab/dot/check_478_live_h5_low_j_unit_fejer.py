"""Exact scale, source injection, and centered unit CRT checks."""
from itertools import product
from math import gcd
from random import Random
Z=[]
for n,p,e,j in product((264738,264748),(499174,499184),(60764,60774),(147645,147655)):
    q=p+e;s=p-j;f=n-j-e;h=2*q+f-10**6
    Z.append((f,s,h,2*h-s,s+h-2*n,n+s,h-n,f-s,2*h-n,2*n-s,3*s-2*h))
lo,hi=tuple(map(min,zip(*Z))),tuple(map(max,zip(*Z)))
assert lo[0]==56309 and hi[3]==951 and hi[3]+55300-lo[0]==-58
assert hi[4]==-1702 and min(lo[1],*lo[8:])==87652
us=(31,37,41,43,47); rs=(53,59,61,67); ss=(71,73,79,83,89,97,101); A=2
inject=0
for u,r in product(us,rs):
    c=u*r; seen=set()
    for d in us:
        if d>=u: continue
        for g in range(1,9):
            if (u-d)%g: continue
            l=(u-d)//g; X=A*g*pow(d,-1,c)%c
            assert gcd(X,c)==1 and (A*pow(X,-1,u)+l)%u==0 and X not in seen
            seen.add(X);inject+=1
rng=Random(584586);yes=no=nonunit=negative=0
for _ in range(4000):
    u,r=rng.choice(us),rng.choice(rs);c=u*r;x=rng.randrange(1,u);h=rng.randrange(-13,14)
    w=rng.sample(ss,4);a,b,d,e=w;Q=a*b*d*e
    tau=[rng.choice(tuple(range(-17,0))+tuple(range(1,18))) for _ in w]
    k=sum(t*(Q//s) for s,t in zip(w,tau));assert gcd(k,Q)==1 and k!=0
    ap=h*A*pow(x,-1,u); base=(k*x*pow(r*Q,-1,u)+ap)*r%c
    vals=[]
    for y in range(r):
        X=(x*r*pow(r,-1,u)+y*u*pow(u,-1,r))%c
        assert gcd(X,c)==(1 if y else r)
        vals.append((k*X*pow(Q,-1,c)+ap*r)%c)
    assert vals[0]==base
    if k%r==0:
        assert set(vals)=={base} and base==(k//r*x*pow(Q,-1,u)+ap)*r%c
        yes+=1
    else:
        assert set(vals[1:])=={(base+u*i)%c for i in range(1,r)}
        no+=1
    nonunit+=k%u==0;negative+=h<0
assert (inject,yes,no,nonunit,negative)==(140,64,3936,96,1912)
print("injection samples",inject,"CRT samples",yes+no,"nonunit k at u",nonunit,"negative frequency",negative)
