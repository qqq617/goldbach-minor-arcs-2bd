"""Exact q pooling, active CRT, resonance and shared-p lifted modulus checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

def ds(n):
    return [d for d in range(1,n+1) if n%d==0]
def mu(n):
    s=1
    p=2
    while p*p<=n:
        if n%p==0:
            n//=p
            if n%p==0:
                return 0
            s=-s
        p+=1
    return -s if n>1 else s
def ram(d,q):
    return sum(f*mu(d//f) for f in ds(gcd(d,q)))
ps=(5,7,11,13)
pool=crt=spec=raised=raised_shared=0
for p,P in product(ps,repeat=2):
    for j,k in product(range(1,min(p,P)),repeat=2):
        a=lcm(p,P)
        for u in range(1,17):
            q=a*u
            assert (q//p)%j==0 if u%j==0 else (q//p)%j!=0
            assert (q//P)%k==0 if u%k==0 else (q//P)%k!=0
            pool+=1
        c=lcm(j,k); period=a*c
        v=sum((p*int(q%p==0)-1)*(P*int(q%P==0)-1)
              for q in range(0,period,c))
        assert v==(p*(p-1) if p==P else 0)
        crt+=1
for p,j,q in product(ps,range(1,5),range(0,150)):
    lhs=F(ram(p,q),p)*int(q%j==0)
    rhs=sum(F(ram(p*d,q),p*j) for d in ds(j))
    assert lhs==rhs
    spec+=1
for A,U,m,c,p in product(range(7,41),range(2,12),range(1,9),range(1,9),ps):
    if A%p==0 or gcd(U,A)!=1 or A<=U*m or (A-U*m)%c:
        continue
    q=(A-U*m)//c
    if not q or q%p!=0:
        continue
    h=gcd(m,c)
    assert A%h==0 and gcd(m//h,p*c//h)==1
    assert (U*(m//h)-A//h)%(p*c//h)==0
    raised+=1
    if c%p==0:
        raised_shared+=1
assert raised_shared>0
assert F(".589900")-F(".500050")==F(".089850")
assert F(".589900")-F(".500000")-F(".062500")==F(".027400")
assert F(".059800")/2==F(".029900")
print(f"{pool} pooled divisibilities; {crt} CRT means; {spec} spectra; "
      f"{raised} raised-modulus rows, including {raised_shared} shared c/p")
