from fractions import Fraction as F
from itertools import product
from cmath import exp,pi

edges=[(".14995",".15005"),(".25995",".26005"),(".199815",".20006"),
       (".49995",".50000"),(".06245",".06250")]
worst={}
for x,y,d,p,e0 in product(*(tuple(map(F,t)) for t in edges)):
    N=x+y; B=p+e0-d; h=N+d+p+e0-1; f=N-B
    K=B+3*d-N; Y=h+2*d
    b=F(".018")/2+h+d+(B+f)/2-3*N/2
    theta=F(7,64); cut=F(".040"); step=F(".027")/2
    for key,val in {
       "constant":b+step,
       "plateau-constant":b-h/2+cut*theta+step,
       "product":b+(Y-K)/2+cut*theta+step,
       "plateau-product":b+(2*d-K)/2+cut*theta+step,
    }.items():
        worst[key]=max(worst.get(key,val),val)
for key,val in worst.items():
    assert val<0
    print(key,f"{float(val):.12f}",val)

def e(n,d): return exp(2j*pi*(n%d)/d)
cells=moments=sums=0
for p,d,g in ((5,7,2),(7,5,3),(11,7,2),(13,5,2)):
    q=p*d
    logs={pow(g,i,p):i for i in range(p-1)}
    assert len(logs)==p-1
    def chi(c,n):
        return e(c*logs[n%p],p-1)
    tau=[sum(chi(-c,z)*e(z,p) for z in range(1,p)) for c in range(p-1)]
    T=[t for t in range(-(q//2)+2,-(q//2)+2+q-4) if t%p and t%d]
    assert len(T)==len({t%q for t in T}) and len(T)>p
    w={t:complex(1+(t%3)/8,(t%4)/7) for t in T}
    mass=sum(abs(x)**2 for x in w.values())
    Bc=[[sum(w[t]*chi(c,t) for t in T if t%d==r)
         for r in range(d)] for c in range(p-1)]
    for ratios in ((0,), (1,(p-1)//2), (0,1,2)):
        lhs_sum=0
        for c in range(p-1):
            lhs=rhs=0
            for n in range(q):
                if not n%p: continue
                z=0j
                for a in ratios:
                    k=(c+a)%(p-1)
                    z+=tau[k]*chi(a,n)*sum(Bc[k][r]*e(2*r*n,d) for r in range(d))
                lhs+=abs(z/(p-1))**2
                cells+=1
            for a in ratios:
                k=(c+a)%(p-1)
                rhs+=d/(p-1)*abs(tau[k])**2*sum(abs(b)**2 for b in Bc[k])
            assert abs(lhs-rhs)<1e-7
            lhs_sum+=lhs
            moments+=1
        assert lhs_sum<=d*p*len(ratios)*mass+1e-6
        sums+=1
print("32 corners;",cells,"finite cells,",moments,"period norms,",sums,"aggregate bounds")
