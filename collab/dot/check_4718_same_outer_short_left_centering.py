"""Scope checks: positive split, independent color expectation, exact rational gates."""
from cmath import exp, pi
from fractions import Fraction as F
from itertools import product
from random import Random

rng=Random(471818)
checks=0
for u in (7,11,13,17):
    nu=[F(1,rng.randint(2,12)) for x in range(1,u)]
    W=sum(nu)
    def ip(f,g):
        return sum(w*a*b for w,a,b in zip(nu,f,g))
    def mean(f):
        return sum(w*a for w,a in zip(nu,f))/W
    def proj(f):
        z=mean(f)
        return [a-z for a in f]
    for _ in range(18):
        J=[[F(rng.randrange(13),7) for x in range(1,u)] for p in range(4)]
        JJ=[sum(row) for row in zip(*J)]
        equal=sum(ip(proj(a),proj(a)) for a in J)
        coprime=sum(ip(a,b) for i,a in enumerate(J) for j,b in enumerate(J) if i!=j)
        sub=W*sum(mean(a)*mean(b) for i,a in enumerate(J) for j,b in enumerate(J) if i!=j)
        assert ip(proj(JJ),proj(JJ))==equal+coprime-sub
        assert sub>=0
        m=[F(rng.randrange(-8,9),13) for x in range(1,u)]
        m[-1]=-sum(m[:-1])
        assert sum(a*b for a,b in zip(m,JJ))==sum(a*b for a,b in zip(m,proj(JJ)))
        assert ip(proj(JJ),proj(JJ))<=ip(JJ,JJ)
        checks+=1
print("weighted orthogonality and positive equal-versus-unequal split",checks)

checks=0
for u in (5,7,11,13):
    nu=[F(1,rng.randint(2,15)) for x in range(1,u)]
    phase=lambda b:[exp(2j*pi*(b*x%u)/u) for x in range(1,u)]
    hats=[sum(float(w)*p for w,p in zip(nu,phase(b))) for b in range(u)]
    W=float(sum(nu))
    for b,bb in product(range(u),repeat=2):
        A,B=phase(b),phase(bb)
        val=sum(float(w)*(a-hats[b]/W)*(c-hats[bb]/W).conjugate() for w,a,c in zip(nu,A,B))
        explicit=hats[(b-bb)%u]-hats[b]*hats[bb].conjugate()/W
        assert abs(val-explicit)<1e-10
        if not b or not bb: assert abs(val)<1e-10
        if b==bb and b: assert 0<val.real<=W+1e-12 and abs(val.imag)<1e-10
        checks+=1
print("true weighted left kernel incl b=0 and surviving nonzero diagonal",checks)

# Exact color-factor extraction on independent copies: use two slots in each
# copy at random, distinct slot colours. The cross sign may be negative.
state=list(product(range(2),repeat=3))
AA={(i,j):F(rng.randrange(-8,10),9) for i,j in product(range(3),repeat=2)}
BB={(i,j):F(rng.randrange(-8,10),9) for i,j in product(range(3),repeat=2)}
def extract(C,F0):
    return sum(a for (i,j),a in F0.items() if C[i]==0 and C[j]==1)
direct=sum(a for (i,j),a in AA.items() if i!=j)*sum(b for (i,j),b in BB.items() if i!=j)
ev=sum(extract(c,AA)*extract(d,BB) for c,d in product(state,repeat=2))/len(state)**2
assert direct==16*ev
print("independent color bilinear extraction (exact, not Jensen)")

rs=[]
bounds=[(".266975",".267177"),(".498325",".498527"),(".061649",".061851"),
        (".211499",".215501"),("0",".001965")]
for y,pi,eta,d,j in product(*[map(F,z) for z in bounds]):
    q=pi+eta;s=q-d-j;h=y+s+q-1;f=y-d-j;rho=eta-j;m=2*h-s
    rs.append((2*m,F(3,2)*m-F(".007"),2*m-f/2,m-F(".014"),2*m-f,
               2*m-rho/4,2*m+(h-s)/4,8*h-y-f-rho))
maxima=list(map(max,zip(*rs)))
assert maxima==list(map(F,(".007978","-.0010165","-.019861","-.010011","-.047700",
                           "-.00748475","-.03513325","1.026766")))
assert min(r[-1] for r in rs)==F(".979488")
print("exact independent worst corners",maxima,list(map(float,maxima)))
