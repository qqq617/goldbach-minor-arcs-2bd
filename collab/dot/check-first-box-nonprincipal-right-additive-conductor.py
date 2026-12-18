from fractions import Fraction as F
from itertools import product
from math import gcd

def val(x,p,e):
    v=0
    while v<e and x%p==0:
        x//=p;v+=1
    return v

def kl_poly(q,a,b):
    L=[0]*q
    for x in range(q):
        if gcd(x,q)==1:
            L[(a*x+b*pow(x,-1,q))%q]+=1
    return L

def cyclo_zero(L,p):
    q=len(L); step=q//p
    return all(all(L[r+j*step]==L[r] for j in range(p)) for r in range(step))

def rama(p,e,b):
    q=p**e
    if b%q==0: return q-q//p
    if b%(q//p)==0: return -q//p
    return 0

proj=kill=lift=axis=crt=cap=0
for p in (2,3,5,7,11,13):
    for a,b in product(range(p),repeat=2):
        V=[(p-1)*x for x in kl_poly(p,a,b)]
        V[0]-=rama(p,1,a)*rama(p,1,b)
        proj+=1
        if not a or not b:
            assert cyclo_zero(V,p)
            kill+=1
        # Exact CRT exponential (we need both arguments scaled).
        for q in (8,9,12,21,23):
            if gcd(q,p)>1: continue
            m=q*p
            for x in range(min(24,m)):
                if gcd(x,m)>1: continue
                lhs=(a*x+b*pow(x,-1,m))%m
                v=(p*pow(p,-1,q)*(a*x+b*pow(x,-1,q))+
                   q*pow(q,-1,p)*(a*x+b*pow(x,-1,p)))%m
                assert v==lhs
                crt+=1
for p,e in product((2,3,5,7),(1,2,3)):
    q=p**e
    for a,b in product(range(0,q,max(1,q//37)),repeat=2):
        u,w=val(a,p,e),val(b,p,e)
        R=kl_poly(q,a,b)
        if u==e:
            R[0]-=rama(p,e,b)
            assert cyclo_zero(R,p)
            axis+=1
            continue
        m=min(u,w)
        d=p**m
        S=kl_poly(q//d,a//d,b//d)
        B=[0]*q
        for j,c in enumerate(S): B[j*d]=d*c
        assert cyclo_zero([x-y for x,y in zip(R,B)],p)
        lift+=1
        if w<u:
            assert cyclo_zero(R,p)
            axis+=1
for v,T in product(range(2,91),range(0,62)):
    counts={}
    for n in range(-T,T+1):
        if n:
            q=v//gcd(v,n)
            counts[q]=counts.get(q,0)+1
    for q,num in counts.items():
        assert num<=2*(T*q//v)<=2*F(T*q,v)
        cap+=1
vals=[]
for x,y,d,q in product(*[map(F,I) for I in [('.14995','.15005'),
        ('.25995','.26005'),('.199815','.20006'),('.5624','.5625')]]):
    h=x+y+d+q-1
    vals.append((2*h-x-y-d/2,2*h-x-y-d/2+F('.1635')))
assert list(map(max,zip(*vals)))==list(map(F,['-.164810','-.001310']))
print(proj,kill,crt,lift,axis,cap,'local projections, exact kills, CRT, reductions, axes, caps')
print(len(vals),'exact corners',list(map(max,zip(*vals))))
