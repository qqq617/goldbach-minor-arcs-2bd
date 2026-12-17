from fractions import Fraction as F
from itertools import product
alpha=F('.018')
theta=F(7,64)
cs=list(product((F('.14995'),F('.15005')),(F('.25995'),F('.26005')),
    (F('.49995'),F('.5')),(F('.06245'),F('.0625')),
    (F('.199815'),F('.20006')),(F(0),F('.01801'))))
o={}
for x,y,pi,eta,d,xi in cs:
    q=pi+eta
    f=x+y+d-q
    h=2*q+f-1-xi
    b=x+F(5,2)*y+d-1-xi
    vals={
      'merged support over level':h+alpha-y,
      'smallest dyad square term':2*theta*(y+h)-h,
      'smallest dyad beats P^-1':2*theta*(y+h)-h+alpha,
      'main normalized W':b-alpha/2,
      'correction I normalized W':b-alpha,
      'correction II normalized W':b-alpha/2,
    }
    for k,v in vals.items(): o[k]=max(o.get(k,v),v)
assert o['main normalized W']==F('-.008765')
assert o['correction I normalized W']==F('-.017765')
assert o['correction II normalized W']==F('-.008765')
assert o['merged support over level']==F('-.069390')
assert o['smallest dyad square term']==F('-.06353046875')
assert all(v<0 for v in o.values())

# Exact gcd profile and signed sparse k0 uniqueness for both nonzero digits.
from collections import Counter
from math import gcd
tested=0
s,t=503,509
H=160
A=37*17
for a in (7,11,13):
    for g in (1,7,11,13,14,22,39,43):
        for h0,h1 in ((1,-23),(11,13),(-7,-14),(25,20),(-114,111),(15,1)):
            k=h0*t-h1*s
            assert k!=0 and gcd(k,s*t)==1
            for e in range(1,100):
                if A*g%e: continue
                if g%a==0 and (A*g//a)%e==0 and k%e==0:
                    assert (A*g//a)*k//e== A*g*k//(a*e)
                    tested+=1
                if g%a and k%(a*e)==0:
                    assert (A*g)*k//(a*e)==(A*g)*(k//(a*e))
                    tested+=1
rows=Counter(h*t-j*s for h in range(-H,H+1) if h for j in range(-H,H+1) if j)
assert len(rows)==(2*H)**2 and max(rows.values())==1 and 0 not in rows
print(f'{len(cs)} exact corners; {len(rows)} genuine signed difference records; {tested} exact correction-index checks')
for k,v in o.items():print(f'{k:33s} {float(v):+.10f}')
