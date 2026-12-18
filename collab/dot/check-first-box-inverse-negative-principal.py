from fractions import Fraction as F
from itertools import product
from math import gcd
from collections import Counter

def digits(H):
    return [h for h in range(-H,H+1) if h]

h_tests=prod_tests=0
for s,t,a,b,H,v in product((43,47),(53,59),(3,5),(7,11),(1,3,7),(80,100,121,125,157)):
    if gcd(v,b*s)>1: continue
    Hs=digits(H); Js=[a*h*t-b*hp*s for h,hp in product(Hs,repeat=2)]
    assert 0 not in Js and len(set(Js))==len(Js)
    JW=H*(a*t+b*s)
    for k in range(1,v+1):
        if v%k: continue
        kept=[J//k for J in Js if J%k==0]
        assert len(kept)<=len(Hs)*(1+2*H//k)
        for f in range(1,v//k+1):
            if v%(k*f): continue
            found=Counter(j%f for j in kept)
            assert sum(n*n for n in found.values())<=(1+2*JW//(k*f))*len(kept)
            h_tests+=1

for X,D,f,Q,r in product((13,24,35),(12,23),(5,7,11,13,15),(1,3,7),range(6)):
    if r>=Q: continue
    p=[n for n in range(X,2*X) if n%Q==r and gcd(n,f)==1]
    d=[n for n in range(D,2*D) if gcd(n,f)==1]
    B=Counter(x*y for x,y in product(p,d))
    R=Counter()
    for z,w in B.items(): R[z%f]+=w
    assert sum(n*n for n in R.values()) <=(1+3*X*D//f)*sum(n*n for n in B.values())
    if B: assert sum(n*n for n in B.values())<=max(B.values())*len(p)*len(d)
    prod_tests+=1

A=F('.018'); C=[]
for x,y,d,q in product(*[map(F,I) for I in [('.14995','.15005'),
        ('.25995','.26005'),('.199815','.20006'),('.5624','.5625')]]):
    nu=x+y; h=x+y+d+q-1; f=nu+d-q
    left=h-2*d+(nu+f+A-x)/2+max(F(0),A+h-x)/2
    assert A+h-x>0
    assert left==F('1.5')*x+F('2.5')*y+q-F('1.5')+A
    C.append((left,2*h-nu-d))
assert max(x[0] for x in C)==F('-.044300')
assert max(x[1] for x in C)==F('-.264840')
print(h_tests,prod_tests,'digit and product column energy checks')
print(len(C),'exact corners', [max(z) for z in zip(*C)])
