from fractions import Fraction as F
from itertools import product
from math import gcd
from collections import Counter

def prime(x):
    return x>1 and all(x%j for j in range(2,int(x**.5)+1))

total=0
types=[0,0,0]
for X,D,Q,f in product((7,11,17),(12,23,35),(1,2,3,4,5),(13,17,19,23,29,41,50)):
    for z in range(Q):
        pp=[p for p in range(X,2*X) if prime(p) and p%Q==z and gcd(p,f)==1]
        dd=list(range(D,2*D))
        coeff=Counter(x*d for x,d in product(pp,dd))
        rms=sum(n*n for n in Counter({r:sum(m for z,m in coeff.items() if z%f==r) for r in range(f)}).values())
        d0=d1=d2=0
        for p,p1 in product(pp,repeat=2):
            for d,d1q in product(dd,repeat=2):
                diff=p*d-p1*d1q
                if diff%f: continue
                j=diff//f
                if not j:
                    d0+=1
                elif p==p1:
                    assert (d-d1q)%f==0
                    d1+=1
                else:
                    assert 0<abs(j)<=4*X*D//f
                    assert d%p1==(f*j*pow(p,-1,p1))%p1
                    d2+=1
        assert d0==sum(n*n for n in coeff.values())
        assert d0+d1+d2==rms
        assert d1<=len(pp)*len(dd)*(2*D//f)
        assert d2<=len(pp)*(max(0,len(pp)-1))*(2*(4*X*D//f))*(1+D//X)
        total+=1
        types=[x+y for x,y in zip(types,(d0,d1,d2))]
A=F('.018'); L=[]
for x,y,d,q in product(*[map(F,I) for I in [('.14995','.15005'),('.25995','.26005'),
                                           ('.199815','.20006'),('.5624','.5625')]]):
    nu=x+y; h=nu+d+q-1; f=nu+d-q
    for rho in map(F,('.302','.326')):
        assert min(rho-d,h+rho-nu,d+h-A-y)>0
        assert f+A+rho-x-d>=F('.017450')
        exp=(f+A+rho-x-d)/2-d+(h+d+h-A-y+h+rho-nu)/2
        assert exp==h-F('.5')+rho
        L.append(exp)
assert max(L)==F('-.001340')
assert all(n>0 for n in types)
print(total,types,'coefficient arrays and equality/same-prime/distinct prime collisions')
print(len(L),'exact corners',max(L))
