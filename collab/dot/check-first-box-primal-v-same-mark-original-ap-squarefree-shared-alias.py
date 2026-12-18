from fractions import Fraction as F
from itertools import product
from cmath import exp, pi
from math import gcd

corners=[(".14995",".15005"),(".25995",".26005"),(".199815",".20006"),
         (".49995",".50000"),(".06245",".06250")]
mx={}
for x,y,d,p,e0 in product(*(tuple(map(F,a)) for a in corners)):
    N=x+y; B=p+e0-d; f=N-B; h=N+d+p+e0-1; g=f-F(".018")
    K=B+3*d-N; Y=h+2*d
    base=F(".018")/2+h+d+(B+f)/2-3*N/2
    arch=F(".153")*F(7,64)
    for name,v in {
       "constant":base+(g-d)/2,
       "plateau-constant":base+(g-d-h)/2+arch,
       "length":base+(Y-K)/2+arch,
       "plateau-length":base+(2*d-K)/2+arch,
       "first alias cap":g-d,
       "second aliases above one prime":h-d,
    }.items():
        mx[name]=max(mx.get(name,v),v)
for name,v in mx.items():
    assert v<0
    print(name,f"{float(v):.12f}",v)
assert mx["length"]==F(-97,64000)

def e(n,p): return exp(2j*pi*(n%p)/p)
cells=periods=0
for p,d in ((5,7),(7,5),(11,13),(13,11)):
    q=p*d
    J=list(range(-min(3,(p-1)//2),0))+list(range(1,min(3,(p-1)//2)+1))
    T=[t for t in range(-q//2+3,q//2-2) if gcd(t,q)==1]
    assert len(T)>p
    for sc in (1,-1,2):
        tau={j:(sc*j)%p for j in J}
        bins={j:[t for t in T if t%p==tau[j]] for j in J}
        assert len(tau)==len(set(tau.values()))
        for aA in (1,2):
         for m in range(-3,4):
          for w in (1,p):
           L=0
           R=0
           for n0 in range(q):
            z=0j
            for j in J:
              u=complex(1+j/10,j/4)
              z+=u*(e(m*pow(j,-1,p),p) if w==1 else 1)*sum(
                  complex(1+t%3/10,t%6/20)*e(aA*t*n0,q) for t in bins[j])
            L+=abs(z)**2
            cells+=1
           for j in J:
            R+=abs(complex(1+j/10,j/4))**2*sum(abs(complex(1+t%3/10,t%6/20))**2 for t in bins[j])
           assert abs(L-q*R)<1e-6
           periods+=1
print("32 corners;",cells,"graph-period cells;",periods,"whole norms")
