from fractions import Fraction as F
from itertools import product
from math import gcd

frame=tuple(tuple(map(F,s.split())) for s in (
    ".14995 .15005",".25995 .26005",".199815 .20006",".49995 .50000",".06245 .06250"))
th=F(7,64); best={}
def add(label,val):best[label]=max(best.get(label,val),val)
for x,y,d,p,e in product(*frame):
    N=x+y;B=p+e-d;J=1-N-B;H=2*d-J;F0=N-B;K=F0+2*d;Y=H+2*d
    base=2*d+H+F0/2-N
    assert 0<F0<H<d and K<3*d and Y<3*d
    for s,r in product(range(3),repeat=2):
        lev=(4-s-r)*d
        raw=base+th-r*d-s*(F(3,2)-th)*d+(max(F(0),K-lev)+max(F(0),Y-lev))/2
        add(f"raw {s} missing S, {r} missing R",raw)
    add("one S common-level pooled",base+th-F(3,2)*d+(H-d)/2)
    add("one S p-multiple restoration",base+th-(F(3,2)-th)*d-d/2)
    add("one S denominator error",base+th-(F(3,2)-th)*d-(1-2*th)*d)
    add("two R genuine g-pool",(F(".018")+F0)/2+3*H/2+th-N)
    add("small arch plateau",th*Y-H/2)
assert tuple(best.values())==tuple(map(F,(
    ".295885",".095825",".005925",".0176765625","-.0722234375","-.0722234375",
    "-.150371875","-.150371875","-.150371875","-.017905","-.0823534375",
    "-.1386203125","-.008905","-.023522890625")))
for k,v in best.items():print(k,f"{float(v):.12f}",v)

# Scale the old f(pz) basis by sqrt(p), making every finite Gram check rational.
# This basis has column (lambda,p) for left pk and (1,0) on the true unit right.
grams=0
for p,j in product((3,5,7,11,13,17,19,23),range(-14,15)):
    lam=F(j,7)
    a,b,c=F(p+1),p*lam,F(p*(p+1))
    det=a*c-b*b
    if det<=0:continue
    expected=lam/((p+1)**2-p*lam**2)
    got=lam*c/det-p*b/det
    assert got==expected
    assert c/det==F(p+1,(p+1)**2-p*lam**2)
    grams+=1

# Folding the absent prime into the genuine right digit label is divisor-level.
right={}
for p in (13,17,19,23,29):
    r,rp,pp=7,11,31
    q1,q2=p*r,pp*rp
    loc=set()
    for h1,h2 in product((-5,-3,-1,1,2,4),repeat=2):
        n=h1*q2-h2*q1
        assert n not in loc and gcd(n,p)==1
        loc.add(n)
        z=p*n
        assert z%p==0
        right.setdefault(z,[]).append((p,h1,h2))
assert max(len(seq) for seq in right.values()) <= 5
assert all(len(set(p for p,_,_ in seq))==len(seq) for seq in right.values())

# Finite g inverse Parseval frequency injection on each auxiliary divisor.
ginj=0
for R,a,d,shift in product((13*17,17*19,19*23),(1,2,3,5),(1,2,3,5,6),(1,2,3,5,7)):
    if gcd(a*shift,R)!=1:continue
    gs=[g for g in range(1,12) if (a*g)%d==0 and gcd(g,R)==1]
    vals=[shift*pow(a*g,-1,R)%R for g in gs]
    assert len(set(vals))==len(gs)
    ginj+=len(vals)

# First exceptional plateau inequality, exact after taking a convenient
# rational power 128. This checks a model z=d1/F, while proof is piecewise.
plateau=0
for G,F0,m,zN,xN in product((1,2,4,8), (8,12,16), (1,2,3), (1,2,3,4),(1,2,3,4,6,8)):
    if G>F0:continue
    z=F(zN,F0);x=F(xN,8)
    factor2=min(G*x,x+z)*(1+x/(z*m))
    # Bound O(sqrt(F)) with an explicit factor 2, and x^-2 theta.
    assert factor2**32<= (4*F0)**32*x**7
    plateau+=1
print("exact rational old packets",grams,"folded labels",len(right),
      "g frequencies",ginj,"exceptional plateau checks",plateau)
