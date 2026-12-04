from fractions import Fraction as F
from math import gcd
def mu(n):
    r=1;p=2
    while p*p<=n:
        if n%p==0:
            n//=p
            if n%p==0: return 0
            r=-r
        p+=1
    return -r if n>1 else r
def lam(n,U): return -sum(mu(d) for d in range(1,U+1) if n%d==0)
bad=0;cnt=0
for U in (3,5,8):
  for g in range(1,U+1):
    if mu(g)==0: continue
    for r in range(1,13):
      if gcd(g,r)>1: continue
      for X in (U,2*U+1,37,61):
        T=sum(F(lam(n,U),n) for n in range(U+1,X+1) if n%g==0 and gcd(n,r)==1)
        S=0
        for s in range(1,g+1):
          if g%s or mu(s)==0: continue
          for k in range(1,X//g+1):
            if gcd(k,r)>1: continue
            for h in range(1,min(U//s,X//(g*k))+1):
              if gcd(h,g*r)==1: S+=F(mu(s)*mu(h),k*h)
        rhs=(1 if g==1 else 0)-S/g
        cnt+=1; bad+= (T!=rhs)
print(cnt,bad)
