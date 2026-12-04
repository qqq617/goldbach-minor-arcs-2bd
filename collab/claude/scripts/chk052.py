from fractions import Fraction as F
from math import gcd, cos, pi
from chk046 import mu
def rad(n):
    r=1;p=2
    while p*p<=n:
        if n%p==0:
            r*=p
            while n%p==0: n//=p
        p+=1
    return r*(n if n>1 else 1)
def T(n,U): return -sum(mu(d) for d in range(1,U+1) if n%d==0)
# 052 (3): exact triple sum, g arbitrary, (g,r) arbitrary
bad=cnt=0
for U in (3,6,8):
  for g in range(1,13):
    for r in range(1,10):
      for Z in (U+1,2*U+3,40):
        lhs=sum(F(T(c,U),c) for c in range(U+1,Z+1) if c%g==0 and gcd(c//g,r)==1)
        S=0
        for s in range(1,rad(g)+1):
          if rad(g)%s or mu(s)==0: continue
          for k in range(1,Z//g+1):
            if gcd(k,r)>1: continue
            for v in range(1,min(U//s,Z//(g*k))+1):
              if gcd(v,g*r)==1: S+=F(mu(s)*mu(v),k*v)
        rhs=(1 if g==1 else 0)-S/g
        cnt+=1; bad+=(lhs!=rhs)
print('052(3)',cnt,bad)
# 054: T(n) = -sum_{s<=U} k_s c_s(n), k_s = sum_{e<=U, s|e} mu(e)/e
def c(q,n):
    return round(sum(cos(2*pi*j*n/q) for j in range(1,q+1) if gcd(j,q)==1))
bad=cnt=0
for U in (4,7,10):
  k={s:sum(F(mu(e),e) for e in range(s,U+1,s)) for s in range(1,U+1)}
  for n in range(1,120):
    cnt+=1; bad+= (T(n,U) != -sum(k[s]*c(s,n) for s in range(1,U+1)))
print('054 T=sum k c',cnt,bad)
# 054 common prime rule
bad=cnt=0
for l in (2,3,5,7,11):
  for A in range(2,60,2):
    for n in range(1,40):
      lhs=c(l,n)*c(l,A-n)
      rhs=(-1-c(l,n)-c(l,A-n)) if A%l else (l-1)+(l-2)*c(l,n)
      cnt+=1; bad+=(lhs!=rhs)
print('054 c_l rule',cnt,bad)
