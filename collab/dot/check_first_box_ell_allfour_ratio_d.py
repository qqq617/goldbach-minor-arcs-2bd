"""Finite algebra, orbit multiplicities, and rational corners for RatioD.
This checks identities and endpoint exponent bookkeeping, not analytic inputs.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd

def units(n):
    return [x for x in range(n) if gcd(x,n)==1]

def divisors(n):
    return [x for x in range(1,n+1) if n%x==0]

def residues(x,n):
    return [x%n]

local=grouped=diff=colors=0
for d,p,A in [(3,10,7),(5,12,7),(5,9,2),(7,10,3)]:
    j=d*p
    right=[r for r in (11,13,17,19,23,29,31,37) if gcd(r,j)==1]
    for eta in units(d):
        for r,s in product(right,repeat=2):
            assert ((s-eta*r)%d==0)==((r-pow(eta,-1,d)*s)%d==0)
            for t in right:
                if (s-eta*r)%d==0:
                    assert ((t-eta*r)%d==0)==((s-t)%d==0)
                    grouped+=1
    for k in divisors(j):
        q=j//k
        assert (q%d!=0)==(k%d==0)
        for s,s1 in product(right,repeat=2):
            for z,z1 in product([v for v in range(-4,5) if gcd(v,j)==1],repeat=2):
                X,Y=s*z,s1*z1
                x,x1=A*pow(X,-1,j)%j,A*pow(Y,-1,j)%j
                for a in range(-5,6):
                    D=A*(X-Y)-a*X*Y
                    Delta=A*(z-z1)-a*s*z*z1
                    assert (a*X+A)*(a*Y-A)==-A*A-a*D
                    assert (a*s*z+A)*(a*s*z1-A)==-A*A-a*s*Delta
                    if (s-s1)%d==0:
                        assert (D-s*Delta)%d==0
                    m=[m for m in range(k) if (x+a+m*q-x1)%j==0]
                    assert len(m)==int(D%q==0)
                    if D==a==0:
                        assert X==Y and m==[0]
                        if s!=s1:
                            assert X%(s*s1)==0
                    local+=1
        for delta in divisors(p):
            H=[a for a in range(-4,6) if a%delta==0]
            lhs={}
            for a,a1,m,m1 in product(H,H,range(k),range(k)):
                key=a1-a,(m1-m)%k
                lhs[key]=lhs.get(key,0)+1
            for (a,m),count in lhs.items():
                assert a%delta==0
                assert F(count,k*k)==F(sum(a0+a in H for a0 in H),k)
                diff+=1

for labels in product(range(4),repeat=4):
    hit=sum(all(assign[labels[i]]==i for i in range(4))
            for assign in product(range(4),repeat=4))
    assert hit==int(len(set(labels))==4)
    colors+=1

corners=list(product(map(F,(".28995",".29005")),
                     map(F,(".29989",".300185")),
                     map(F,(".5624",".5625"))))
bounds=[max(vals) for vals in zip(*[
    (F(3,2)*h-z,F(3,2)*h-z+F(".0608"),2*h-c,h-P,z-2*Z,f+F(".10")-Z)
    for z,s,q in corners
    for h,c,f,P in [(z+s+q-1,z+s,z+s-q,q-s)]
    for Z in [c-h]
])]
assert bounds==list(map(F,("-.0609475","-.0001475","-.284765","-.109580",
                           "-.584950","-.309765")))
print(local,grouped,diff,colors, [str(v) for v in bounds])
