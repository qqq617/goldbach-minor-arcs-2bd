from fractions import Fraction as F
from itertools import product
from math import gcd
from collections import Counter, defaultdict

def primes(X,Y):
    return [p for p in range(X,Y+1)
        if p>1 and all(p%d for d in range(2,int(p**.5)+1))]

plain=lin=ranktwo=fold=crt=0
for a,b,s,t,H,D,k in product((3,5),(7,11),(43,47),(53,59),(4,8,13),(17,27,39),(1,4,17,19)):
    digits=[h for h in range(-H,H+1) if h]
    Js={a*h*t-b*hp*s:(h,hp) for h,hp in product(digits,repeat=2)}
    assert len(Js)==len(digits)**2 and 0 not in Js
    counts=defaultdict(list)
    D2s=primes(D,2*D)
    for J,(h,hp) in Js.items():
        if J%k: continue
        for p in D2s:
            if p==s or p==t or gcd(p,k)!=1 or J%p: continue
            assert abs(h)<p and gcd(h,p)==1
            u=J//(k*p)
            assert u!=0 and a*t*h-k*u*p==b*s*hp
            assert (a*t*h-k*u*p)%(b*s)==0
            # Unlike the exact quotient equality, the lattice index
            # also follows just from surjectivity of y -> at*y.
            assert gcd(a*t,b*s)==1
            counts[u].append((p,h))
            crt+=1
    for u,V in counts.items():
        assert len(V)==len(set(V))
        rank1=all(p*h1-p1*h==0 for (p,h),(p1,h1) in product(V,repeat=2))
        if rank1:
            assert len(V)<=1
            lin+=1
        else:
            assert len(V)<=24*(1+F(D*H,b*s))
            ranktwo+=1
        plain+=1
    JW=H*(a*t+b*s)
    for f in (17,23,31,37,43,47,53,67,71,87,91):
        C=Counter()
        for u,V in counts.items(): C[u%f]+=len(V)
        n=sum(C.values())
        if C:
            assert sum(z*z for z in C.values())<=(1+2*JW//(k*D*f))*max(map(len,counts.values()))*n
        fold+=1

A=F('.018'); tau=F('.302')
vals=[]
for x,y,d,q in product(*[map(F,I) for I in [('.14995','.15005'),
        ('.25995','.26005'),('.199815','.20006'),('.5624','.5625')]]):
    nu=x+y; h=nu+d+q-1; f=nu+d-q
    assert tau<x+d and h<d
    B0=d+h-A-y
    B1=h+tau-nu
    assert min(B0,B1)>0 and A+h+y-nu-d<0
    v=(f+A)/2-d+(h+B0+B1)/2
    assert v==F('1.5')*x+y+F('1.5')*d+q-F('1.5')+tau/2
    vals.append(v)
assert max(vals)==F('-.001285')
print(crt,plain,lin,ranktwo,fold,'actual records, quotient fibres, primitive rank1, rank2, folds')
print(len(vals),'exact corners',max(vals))
