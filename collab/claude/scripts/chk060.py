from fractions import Fraction as Fr
from math import gcd, log
import random
def fac(n):
    f={};p=2
    while p*p<=n:
        while n%p==0: f[p]=f.get(p,0)+1; n//=p
        p+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def phi(n):
    r=n
    for p in fac(n): r=r//p*(p-1)
    return r
def mu(n):
    f=fac(n)
    return 0 if any(e>1 for e in f.values()) else (-1)**len(f)
def divs(n): return [d for d in range(1,n+1) if n%d==0]
# Euler identity: v*phi(Q)/phi(Qv)*1[(v,D)=1] = sum_{h|v,(h,Q)=1} mu^2(h)/phi(h) * sum_{m|(D,v)} mu(m)
bad=0;N=0
for _ in range(3000):
    v=random.randint(1,400);Q=random.randint(1,200);D=random.randint(1,300)
    lhs=Fr(v*phi(Q),phi(Q*v))*(1 if gcd(v,D)==1 else 0)
    rhs=sum(Fr(mu(h)**2,phi(h)) for h in divs(v) if gcd(h,Q)==1)*sum(mu(m) for m in divs(gcd(D,v)))
    N+=1; bad+= lhs!=rhs
print('Euler identity',N,'fail',bad)
# numeric (1): F = 1[V<v<=2V] (so k=Y/v in [Y/2V, Y/V))
def test(a,n,Q,V):
    Y=Fr(a-n,Q); an=a*n
    Cv=sum(Fr(1,phi(Q*v)) for v in range(V+1,2*V+1) if gcd(v,an)==1)
    lo=Y/(2*V); hi=Y/V
    Ck=sum(Fr(1,phi(Q*k)) for k in range(int(lo)+1,int(hi)+1) if gcd(k,an)==1 and lo<=k<hi)
    return float(Cv),float(Ck),float((Cv-Ck)*phi(Q))
for (a,n,Q,V) in [(10**6+3,17,7,300),(10**6+3,1001,11,900),(2*10**6+1,5,3,1200),(999983,12,13,250)]:
    if gcd(a,n)==1 and gcd(Q,a)==1 and gcd(n,Q)==1:
        cv,ck,d=test(a,n,Q,V); K=(a-n)/Q/V
        print(a,n,Q,V,'Cv %.5f Ck %.5f phi(Q)(Cv-Ck) %.5f  1/V+1/K %.5f'%(cv,ck,d,1/V+1/K))
