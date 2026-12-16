"""Finite checks: positive Fourier coefficients, nonuniform left kernel, locks, exact budgets."""
from collections import Counter, defaultdict
from cmath import exp, pi
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

def phase(a,q): return exp(2j*pi*(a%q)/q)

u,v0,p0=11,17,5
r=v0*p0
S=r
sset=(19*3,23*7,29*3,31*7)
aa=[(a,s) for s in sset for a in range(1,10) if gcd(a,s)==1]
tab=defaultdict(Counter)
for (a,s),(b,t) in product(aa,repeat=2):
    g=F(a,s)-F(b,t)
    d,q=g.numerator,g.denominator
    if gcd(d,r)>1: continue
    tab[d*pow(q,-1,r)%r][d*pow(q,-1,u)%u]+=1
A=Counter()
for bb in tab.values():
    for (b,m),(c,n) in product(bb.items(),repeat=2):
        A[(b-c)%u]+=S*m*n
assert all(z>=0 for z in A.values())
J=lambda x:S*sum(abs(sum(m*phase(b*x,u) for b,m in bb.items()))**2 for bb in tab.values())
assert sum(A.values())==J(0)
assert abs(A[0]-sum(J(x) for x in range(u))/u)<2e-6
for x in range(u):
    assert abs(J(x)-sum(z*phase(b*x,u) for b,z in A.items()))<2e-6
print("positive exact full right bucket / auxiliary x=0 identity",len(aa),len(tab),len(A))

rng=Random(4718)
checks=0
for u in (29,41,53,61):
    weights=[float(F(rng.randrange(1,21),20)) for _ in range(1,u)]
    W=sum(weights)
    assert W>6
    hats=[sum(w*phase(b*x,u) for x,w in enumerate(weights,1)) for b in range(u)]
    def LK(b,c): return hats[(b-c)%u]-hats[b]*hats[c].conjugate()/W
    for b in range(1,u):
        assert LK(b,b).real>W**3/(500*u*u)
        assert abs(sum(LK(b,c) for c in range(1,u)))<1e-10
        assert abs(sum(LK(c,b) for c in range(1,u)))<1e-10
        checks+=1
    aa=[complex(rng.randrange(-2,3),rng.randrange(-2,3)) for _ in range(u-1)]
    bb=[complex(rng.randrange(-2,3),rng.randrange(-2,3)) for _ in range(u-1)]
    AB=lambda aa,bb:sum(a*b.conjugate()*LK(i,j)
                        for (i,a),(j,b) in product(enumerate(aa,1),enumerate(bb,1)))
    a0,b0=sum(aa)/(u-1),sum(bb)/(u-1)
    assert abs(AB(aa,bb)-AB([a-a0 for a in aa],[b-b0 for b in bb]))<1e-8
print("nonuniform diagonal lower, both kernel row sums, exact escape",checks)

# Check that a singleton inner prime survives the side's reduced denominator,
# even after division by a fixed external denominator coprime to all inner.
slist=(3*19,5*23,3*29,7*31,11*37,5*41,7*43,11*47)
pv=[3,5,7,11,19,23,29,31,37,41,43,47]
checks=0
for _ in range(300):
    rs=[rng.choice((13,17)),rng.choice((13,17))]
    signs=(1,-1,-1,1)*2
    num=[rng.choice([a for a in range(1,20) if gcd(a,s)==1]) for s in slist]
    etas=[sum(F(signs[i]*num[i],slist[i]) for i in range(4*j,4*j+4))/rs[j]
          for j in range(2)]
    for p0 in pv:
        occur=[i for i,s in enumerate(slist) if s%p0==0]
        if len(occur)!=1: continue
        k=occur[0]//4
        assert etas[k].denominator%p0==0 and etas[1-k].denominator%p0!=0
        assert etas[0]!=etas[1]
        checks+=1
print("exact isolated-prime denominator obstruction to rational equality",checks)

bounds=[(".266975",".267177"),(".498325",".498527"),(".061649",".061851"),
        (".211499",".215501"),("0",".001965")]
rows=[]
for y,pi,eta,d,j in product(*[map(F,z) for z in bounds]):
    q=pi+eta;s=q-d-j;rho=eta-j;v=s-rho;h=y+s+q-1;f=y-d-j;m=2*h-s
    rows.append((8*h-y-f-rho,-v,y+rho+s-8*h,y-4*s,rho-h,s-4*h,m-f+F(".014")))
vals=list(map(max,zip(*rows)))
assert vals==list(map(F,("1.026766","-.282824","-.686489","-1.102855","-.109773","-.33532","-.037689")))
assert min(x[0] for x in rows)==F(".979488")
print("nonzero diagonal lower range + all overlap / reciprocal-weight gates",
      [float(v) for v in vals])
