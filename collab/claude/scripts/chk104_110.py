# Claude 048: checks for codex 104-110
import math, random
from math import gcd, log
print('104 sqrt-error exponent: sum_b b^.5 (b<=A^.5) * sum_d d^.5 (d<=A^(1/8)) ->', .5*1.5+(1/8)*1.5, '(=15/16)')
# 104 (2): brute force modular hyperbola count, intervals longer than q
def count(I,J,a,q): return sum(1 for x in range(*I) for y in range(*J) if (x*y-a)%q==0)
random.seed(1); worst=0
for q in (97,101,221,256,385):
    for _ in range(4):
        a=random.randrange(1,q)
        while gcd(a,q)>1: a=random.randrange(1,q)
        R=random.randrange(q//3,3*q); V=random.randrange(q//3,3*q); x0=random.randrange(1,500); y0=random.randrange(1,500)
        phi=sum(1 for t in range(1,q+1) if gcd(t,q)==1)
        err=abs(count((x0,x0+R),(y0,y0+V),a,q)-R*V*phi/q**2)
        worst=max(worst,err/(math.sqrt(q)*math.log(q)**2+(R+V)/q))
print('104 (2) brute force: max |err|/(sqrt q log^2 q+(R+V)/q) =',round(worst,3))
eta=1/4000; t0=.75
print('105 low-count exponent', round(1/32+2*(1-eta)*(t0-1)-1.5*log(t0),5),'< -1/40; delta/2=%.5f'%((1-(1+log(log(2)))/log(2))/2))
eps=0.02
print('105 needs eps*log(eps/(2e eta)) > J: eps=.02 ->', round(eps*log(eps/(2*math.e*eta)),3),' sigma=eps*log100=',round(eps*log(100),4))
t0=.70;a=1.36;e=.001
print('109 high-count', round(a*log(a)-a+1,5),' third', round(.045+(.94+1-e)*(t0-1)-a*log(t0),5),' Cauchy', round(-1+e-(.045-e)/2,5),'vs -1-1/60=',round(-1-1/60,5),' 1/70<1/60:',1/70<1/60)
s=1/8
print('110: sigma/80=',s/80,'>1/1000;  L^{2s}/G ~ L^(',2*s-.5,') ; check 1/640 =',1/640)
# 110 (1): reverse divisor identity
def fac(n):
    f={};p=2
    while p*p<=n:
        while n%p==0: f[p]=f.get(p,0)+1; n//=p
        p+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def mu(n):
    f=fac(n); return 0 if any(v>1 for v in f.values()) else (-1)**len(f)
def Pplus(n): return max(fac(n)) if n>1 else 1
bad=0;tests=0
for A in (2,30,42,210):
  for y0 in (3,7,17):
    for T in range(1,400):
      f=fac(T); BT=1
      for p,v in f.items():
          if A%p==0: BT*=p**v
      T1=T//BT; N=1
      for p in fac(T1): N*=p
      v0=T//N
      for R in (1,2,3,5,8,13,30,77,200,400):
        tests+=1
        lhs=sum(mu(T//s) for s in range(1,T+1) if T%s==0 and s<=R and Pplus(s)<=y0 and gcd(T//s,A)==1)
        if Pplus(v0)>y0: rhs=0
        else: rhs=mu(N)*sum(mu(d) for d in range(1,N+1) if N%d==0 and d<=R/v0 and Pplus(d)<=y0)
        bad+= (lhs!=rhs)
print('110 (1) identity: tests',tests,'mismatches',bad)
# 108 interpolation: B_r(t) = -t + log r, F(rP1P2) = -log(P1P2)
r,P1,P2=101,7919,7927; n=r*P1*P2
print('108: F(rP1P2)=B_r(log n)=',round(-log(n)+log(r),6),' -log(P1P2)=',round(-log(P1*P2),6))
