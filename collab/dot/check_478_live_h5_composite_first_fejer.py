"""Cyclotomic Gauss induction and composite top Fejer checks."""
from math import gcd,lcm
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
def ds(n):return [d for d in range(1,n+1) if n%d==0]
def red(a,b,quo=False):
    a=list(a);w=[0]*max(1,len(a)-len(b)+1)
    for i in range(len(a)-len(b),-1,-1):
        x=a[i+len(b)-1];w[i]=x
        for j,v in enumerate(b):a[i+j]-=x*v
    if quo:
        assert not any(a);return tuple(w)
    return tuple(a[:len(b)-1])
@lru_cache(None)
def cyc(n):
    a=[-1]+[0]*(n-1)+[1]
    for d in ds(n)[:-1]:a=red(a,cyc(d),True)
    return tuple(a)
def mu(n):
    if n==1:return 1
    p=next(p for p in range(2,n+1) if n%p==0)
    return 0 if n%(p*p)==0 else -mu(n//p)
def chars(q,g,k,o):return {pow(g,t,q):k*t%o for t in range(o)}
C=[(1,1,{0:0}),(3,2,chars(3,2,1,2)),(4,2,chars(4,3,1,2))]
C +=[(5,4,chars(5,2,k,4)) for k in range(1,4)]
C +=[(7,6,chars(7,3,k,6)) for k in range(1,6)]
C +=[(8,2,{n:((n*n-1)//8)%2 for n in (1,3,5,7)})]
C +=[(9,6,chars(9,2,k,6)) for k in (1,2,4,5)]
ng=n0=0
for (q,o,chi),m in product(C,range(1,23)):
    u=q*m; L=lcm(u,o); v=[0]*L
    for a in range(u):
        if gcd(a,u)==1:v[(L//o*chi[a%q]+L//u*a)%L]+=1
    if gcd(q,m)==1 and mu(m):
        for a in chi:v[(L//o*(chi[a]+chi[m%q])+L//q*a)%L]-=mu(m)
    else:n0+=1
    assert not any(red(v,cyc(L)));ng+=1
assert (ng,n0)==(352,166)
for u,J in product(range(21,96),range(2,20)):
    z=sum((F(J-abs(h),J*J)*sum(ds(gcd(h,u))) for h in range(-J+1,J) if h),F(0))
    assert z<=len(ds(u))
G=[]
for n,p,e,j in product((264738,264748),(499174,499184),(60764,60774),(147645,147655)):
    s=p-j;h=2*(p+e)+n-j-e-10**6
    G.append((s-n-h,n-2*h,s-2*n,2*h-3*s,-s))
mx=tuple(map(max,zip(*G)))
assert mx[0]==-89414 and max(mx)==-87652
print("Gauss, predicted zeros, Fejer weights",ng,n0,75*18,"stripe powers",mx)
