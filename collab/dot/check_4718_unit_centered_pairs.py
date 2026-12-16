"""Finite unit CRT means, exact signed couplings, and independent corners."""
from cmath import exp, pi
from fractions import Fraction as F
from itertools import product
from math import isclose
from random import Random

rng=Random(4718065)
count=0
for v,p in ((5,3),(7,5),(11,7)):
    Vr,Pr=range(1,v),range(1,p)
    ys=list(product(Vr,Pr))
    B={(a,b):F(rng.randrange(-10,10),9) for a,b in product(range(v),range(p))}
    Up={a:sum(B[a,b] for b in Pr)/(p-1) for a in Vr}
    Uv={b:sum(B[a,b] for a in Vr)/(v-1) for b in Pr}
    fUp={a:sum(B[a,b] for b in range(p))/p for a in Vr}
    fUv={b:sum(B[a,b] for a in range(v))/v for b in Pr}
    assert all(Up[a] == (p*fUp[a]-B[a,0])/(p-1) for a in Vr)
    assert all(Uv[b] == (v*fUv[b]-B[0,b])/(v-1) for b in Pr)
    E=sum(B[y] for y in ys)/len(ys)
    Q={y:B[y]-Up[y[0]]-Uv[y[1]]+E for y in ys}
    qq=sum(a*a for a in Q.values())
    alln=sum(B[y]**2 for y in ys)
    assert qq+(p-1)*sum(vv**2 for vv in Up.values())+(v-1)*sum(vv**2 for vv in Uv.values())-len(ys)*E**2==alln

    def coupling(a,b,mask):
        w=F(1)
        for i,size in enumerate((v-1,p-1)):
            if mask>>i&1: w/=size
            elif a[i]!=b[i]: return F(0)
        return w

    # Different conditioning rows have different signed tests; as in the Gram
    # their coupling expansions need not share either Markov coordinate.
    contributions=[]
    for run in range(2):
        F1,F2=[{y:F(rng.randrange(-9,10),7) for y in ys} for _ in range(2)]
        F3,F4=[{y:F(rng.randrange(-8,9),9) for y in ys} for _ in range(2)]
        f={y:F1[y]*F2[y] for y in ys}
        g={y:F3[y]*F4[y] for y in ys}
        Qg={y:g[y]-sum(g[y[0],b] for b in Pr)/(p-1)
                 -sum(g[a,y[1]] for a in Vr)/(v-1)+sum(g.values())/len(ys) for y in ys}
        raw=[sum(coupling(a,b,mask)*f[a]*g[b] for a,b in product(ys,repeat=2)) for mask in range(4)]
        val=sum(f[y]*Qg[y] for y in ys)
        assert val==sum((-1)**mask.bit_count()*raw[mask] for mask in range(4))
        contributions.append((val,raw))
    (a,x),(b,y)=contributions
    assert a*b==sum((-1)**(i.bit_count()+j.bit_count())*x[i]*y[j] for i,j in product(range(4),repeat=2))
    for mask in range(4):
        assert all(sum(coupling(a,b,mask) for b in ys)==1 for a in ys)
        assert all(sum(coupling(a,b,mask) for a in ys)==1 for b in ys)
        count+=1
    # A long label repeated in slots 1 and 3, straddling the two pairs
    # at possibly different y,y': apply the row Cauchy to that fixed mass.
    X={a:{tag:F(rng.randrange(-6,7),7) for tag in range(3)} for a in ys}
    for a,b in product(ys,repeat=2):
        pair=sum(X[a][tag]*X[b][tag] for tag in range(3))
        assert pair**2<=sum(x*x for x in X[a].values())*sum(x*x for x in X[b].values())

print("unit Markov kernels and full 16-term product tests",count)

n=0
for p in (3,5,7,11):
    def e(a): return exp(2j*pi*(a%p)/p)
    for k,l in product(range(p),repeat=2):
        x=[e(k*y)+(1/(p-1) if k else -1) for y in range(1,p)]
        yy=[e(l*y)+(1/(p-1) if l else -1) for y in range(1,p)]
        val=sum(a*b.conjugate() for a,b in zip(x,yy))
        assert abs(val-(p*(k==l)-p/(p-1) if k and l else 0))<1e-11
        n+=1
print("exact expected principal deletion and local centered Ramanujan checks",n)

box=[(".266975",".267177"),(".498325",".498527"),(".061649",".061851"),
     (".211499",".215501"),("0",".001965")]
rows=[]
for y,pi,eta,d,j in product(*[map(F,b) for b in box]):
    q=pi+eta; sig=q-d-j; h=y+sig+q-1; rho=eta-j
    v=sig-rho; m=2*h-sig
    rows.append((2*m-rho,2*m-v,2*m+sig+h-2*y,2*m+rho-v-h))
peaks=list(map(max,zip(*rows)))
assert peaks==list(map(F,("-.053873","-.279050","-.001063","-.393633")))
print("unit projector exact corners",[str(p) for p in peaks],[float(p) for p in peaks])
