"""Finite unit-center readback and exact exponent checks; no analytic certificate."""
from fractions import Fraction as F
from math import gcd
from itertools import product

def divisors(n):
    return [j for j in range(1,n+1) if n%j==0]
def mu(n):
    v=n
    sign=1
    p=2
    while p*p<=v:
        if v%p==0:
            v//=p
            if v%p==0:
                return 0
            sign=-sign
        p+=1
    return -sign if v>1 else sign
def phi(n):
    return sum(gcd(n,k)==1 for k in range(n))
def ram(d,v):
    return sum(r*mu(d//r) for r in divisors(gcd(d,v)))

nram=0
for d in range(1,61):
    for v in range(-30,31):
        g=gcd(d,v)
        assert ram(d,v)==mu(d//g)*(phi(d)//phi(d//g))
        nram+=1

# Use both original complete center and hit with exact rational arithmetic.
# Test variable scales/weights later only analytically; this is the local identity.
def centered(C,A,v,w):
    return F(int((v*w-A)%C==0))-F(int(gcd(v*w,C)==1),phi(C))

nlocal=0
for C in range(2,21):
    for A in range(2,26):
        if gcd(A,C)!=1:
            continue
        for d,e,v,w in product((1,2,3,4,6,10),(1,2,3,6),(1,2,5,6,9),
                               (1,2,4,6,11)):
            lhs=ram(d,v)*ram(e,w)*centered(C,A,v,w)
            rhs=F(0)
            for f,g in product(divisors(gcd(d,v)),divisors(gcd(e,w))):
                if gcd(f*g,C)>1:
                    assert centered(C,A,v,w)==0
                    continue
                rr=A*pow(f*g,-1,C)%C
                rhs+=f*g*mu(d//f)*mu(e//g)*centered(C,rr,v//f,w//g)
            assert lhs==rhs
            nlocal+=1

for B,J in ((F(".559900"),F(".485000")),
            (F(".439900"),F(".381000")),
            (F(".589900"),F(".511000"))):
    assert B*F(13,15)-J == F(37,150000)
    assert 2*B-J*F(30,13) == F(37,65000)
    assert 2*B-J*F(25,11) > F(".0138")
    assert J-5*F(".139380") < F("-.1858")
    assert J<B
assert F(".020000")-5*F(".139380")==F("-.676900")
print(f"{nram} Ramanujan folds; {nlocal} full hit/center simultaneous dilations; 3 exact frames")
