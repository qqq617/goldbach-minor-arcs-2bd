"""Finite moment/color, mask and arithmetic checks for the adaptive weighted Gram."""
from fractions import Fraction as F
from itertools import product,combinations
from math import gcd
from random import Random

# Finite exact sample weight and compensation identity, with two choices of r.
n=0
for u,L in product((11,13,17),(3,5,7)):
    R=[F((l%3)+1,3) for l in range(1,L+1)]
    keys=[(-19*pow(l,-1,u))%u for l in range(1,L+1)]
    assert len(set(keys))==L and 0 not in keys
    k=[F((x*x+5*x)%23,3) for x in range(1,u)]
    j=[F((x*x*x-9*x)%31,7) for x in range(1,u)]
    K0=F(5,3)
    alpha=[1+B/K0 for B in k]
    nu=[1/b for b in alpha]
    m=[sum((w for w,key in zip(R,keys) if key==x),F(0))-sum(R)/(u-1)
       for x in range(1,u)]
    assert sum(m)==0
    assert sum(a*b for a,b in zip(m,j))==sum(w*j[key-1] for w,key in zip(R,keys))-sum(R)*sum(j)/(u-1)
    assert sum(a*B*B for a,B in zip(nu,k))<=K0*sum(k)
    assert sum(a*b*b for a,b in zip(alpha,m))<=2*sum(w*w*alpha[key-1] for w,key in zip(R,keys))+2*(sum(R)/(u-1))**2*sum(alpha)
    n+=1
print("weighted centered sample identities",n)

# Check the two independent colorings' internal selection, and exact cross masks.
assert sum(c==(0,1,2,3) for c in product(range(4),repeat=4))==1
masks=[frozenset(c) for k in range(9) for c in combinations(range(8),k)]
for m in masks:
    assert sum((-1)**(len(J)+1) for J in masks if J and J<=m)==int(bool(m))
print("eight-bit cross masks",len(masks))

# Compare exact matrix at-least identity with a norm in an adaptive, fixed weight.
rng=Random(4718)
B={(x,r,i,v,p):rng.randint(-3,3) for x,r,i,v,p in product(range(3),range(2),range(2),range(2),range(2))}
def T(x,r,i,v,p):
    return sum(B[x,r,i,V,P] for V,P in product(range(2),repeat=2)
               if (v is None or V==v) and (p is None or P==p))
weights=[1/(1+sum(F(sum(T(x,r,i,None,p)**2 for p in range(2))**2,17)
                   for r,i in product(range(2),repeat=2))) for x in range(3)]
X=list(product(range(2),repeat=4))
for mask in range(16):
    idx=[i for i in range(4) if mask>>i&1]
    left=sum(weights[x]*sum((sum(T(x,r,0,a[0],a[1])*T(x,r,1,a[2],a[3])
                               for r in range(2)))*
                           (sum(T(x,r,0,b[0],b[1])*T(x,r,1,b[2],b[3])
                               for r in range(2)))
                           for a,b in product(X,repeat=2) if all(a[i]==b[i] for i in idx))
             for x in range(3))
    right=0
    for q in product(range(2),repeat=len(idx)):
        a=[None]*4
        for i,v in zip(idx,q):a[i]=v
        right+=sum(weights[x]*sum(T(x,r,0,a[0],a[1])*T(x,r,1,a[2],a[3])
                                  for r in range(2))**2 for x in range(3))
    assert left==right
print("weighted fixed-profile identities",16)

rows=[]
for y,pi,eta,d,j in product(*[[F(a),F(b)] for a,b in [
    (".266975",".267177"),(".498325",".498527"),(".061649",".061851"),
    (".211499",".215501"),("0",".001965")]]):
    sig=pi+eta-d-j; h=y+sig+pi+eta-1; f=y-d-j
    m=2*h-sig
    rows.append((m-F(".014"),2*m-2*f,2*m-f,m-f))
z=[max(a[i] for a in rows) for i in range(4)]
print("true sampled, full comp, natural, same r",z,[float(a) for a in z])
assert z==list(map(F,("-.010011","-.103378","-.047700","-.051689")))

