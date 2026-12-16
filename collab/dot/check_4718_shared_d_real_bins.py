"""Exact phase and corner checks for active resonance, real-bin incidence."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random
from collections import Counter

rng=Random(4718_109)
poisson=crt=weighted=0
for d,i in [(19,3*17),(23,7*13),(29,11*17)]:
    for _ in range(300):
        lam,m,Y=rng.randrange(i),rng.randrange(-6,7),rng.randrange(d)
        a=m*i+lam*d
        assert F(-lam*Y,i)+(F(m)+F(lam*d,i))*F(Y,d)==F(m*Y,d)
        assert (a*pow(i,-1,d)-m)%d==0 and (a*pow(d,-1,i)-lam)%i==0
        poisson+=1
for d,Q,P in [(23,3*7*17*19,5*11*29*31),(13,11*17,3*7)]:
    for _ in range(500):
        h,x,xp=rng.randrange(d),rng.randrange(Q),rng.randrange(P)
        z=x*pow(Q,-1,d)%d
        zp=xp*pow(P,-1,d)%d
        old=F(h,d)+F(x*pow(d,-1,Q),Q)+F(xp*pow(d,-1,P),P)
        new=(F(h-z-zp)+F(x,Q)+F(xp,P))/d
        assert (old-new).denominator==1
        # Exact integer selection after clearing d in a b-Poisson term.
        for m in range(-2,4):
            assert ((m+h-z-zp)%d==0)==(F(m+h-z-zp,d).denominator==1)
        crt+=1
for d,scale in [(7,27),(11,31),(17,43)]:
    for gs,gt,a in product(range(1,2*scale),range(1,2*scale),range(1,d)):
        if gcd(gs*gt,d)>1: continue
        pairs=sum(1 for s in range(scale,2*scale) if s%gs==0
                    for t in range(scale,2*scale) if t%gt==0 and (t-a*s)%d==0)
        a1=(F(scale,gs)+1)*(F(scale,gt*d)+1)
        a2=(F(scale,gt)+1)*(F(scale,gs*d)+1)
        assert pairs<=min(a1,a2)
        weighted+=1
print("exact shifted Poisson phases",poisson,"real CRT phases",crt,"weighted-count inputs",weighted)
for d in (5,7,11):
    def det(x,y):return x[0]*y[1]-x[1]*y[0]
    def sym(x,y):return x[0]*y[1]+x[1]*y[0]
    for form,x,y,lamb in product((det,sym),product(range(d),repeat=2),product(range(d),repeat=2),range(d)):
        r=Counter((form(x,y)-z-zp-lamb)%d for z,zp in product(range(d),repeat=2))
        assert len(r)==d and all(c==d for c in r.values())
        # Nonzero z-Fourier blocks are full nondegenerate bilinear Fourier.
        assert not all(form((1,0),v)%d==0 for v in ((1,0),(0,1)))
        assert not all(form((0,1),v)%d==0 for v in ((1,0),(0,1)))
print("finite mean and nondegenerate centered incidence checked")

corners=[]
for y,pi,eta,d,j in product(*[[F(a),F(b)] for a,b in
    [(".266975",".267177"),(".498325",".498527"),(".061649",".061851"),
     (".211499",".215501"),("0",".001965")]]):
    s=pi+eta-d-j
    h=y+s+pi+eta-1
    h0=h-F(".005")
    f=y-d-j
    mu=s-y-f
    X=(2*(s-y)-f)/3
    g=X+y-s
    e=4*h0-3*y-X
    corners.append({
        "occupancy threshold":X,
        "threshold over natural occupancy":X-mu,
        "row and principal bad-tail factor":g,
        "other bad-tail factor":e,
        "other tail vs main":e-g,
        "remaining full Gram loss":2*y+4*h+4*(s-2*h0)+g,
        "zero-mode short tuple count over S²":4*h0-2*s,
    })
for k in corners[0]:
    vals=[c[k] for c in corners]
    print(k,min(vals),max(vals),f"[{float(min(vals)):.10f},{float(max(vals)):.10f}]")
assert max(c["row and principal bad-tail factor"] for c in corners)==F(-125042,3*10**6)
assert max(c["remaining full Gram loss"] for c in corners)==F(3673420,3*10**6)
assert min(c["threshold over natural occupancy"] for c in corners)>0
assert max(c["other tail vs main"] for c in corners)<0
assert max(c["zero-mode short tuple count over S²"] for c in corners)<0

