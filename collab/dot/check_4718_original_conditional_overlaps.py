"""Exact paired-peak arithmetic, conditional overlaps and independent corners."""
from itertools import product, combinations
from fractions import Fraction as F
from math import gcd
from collections import Counter

# At-least/exact matching for independently colored long and short slots.
allsets = [frozenset(c) for k in range(9) for c in combinations(range(8), k)]
ie=0
for mask in allsets:
    for chosen in allsets:
        assert sum((-1)**(len(a)-len(chosen)) for a in allsets
                   if chosen<=a<=mask)==int(mask==chosen)
        ie+=1
print("exact label IE",ie)
# Each of 8 separate physical primes has its own type-specific map; the
# number of assignments to these eight variables is 4^8 and 1 survives.
assert sum(all(k==i%4 for i,k in enumerate(c)) for c in product(range(4),repeat=8))==1

# Both full and short-corrected denominators; same types between slots
# have distinct primes, and no denominator shares a factor of u.
peaks=zero=0
for u,xu,(s,t), (B1,B2) in product([23,29],[1,3,7],
    [(11*3,13*5),(11,13*5),(11*3,13),(11,13)],
    [(3,3),(5,2),(2,6)]):
    equality=Counter()
    for r in range(31,61):
        c=u*r
        if gcd(c,s*t)>1: continue
        cent = lambda a: (a+c//2)%c-c//2
        for z in range(r):
            x=xu+u*z
            y1=cent(x*pow(s,-1,c))
            y2=cent(x*pow(t,-1,c))
            if abs(y1)>u*B1 or abs(y2)>u*B2: continue
            assert (y1-xu*pow(s,-1,u))%u==0
            assert (y2-xu*pow(t,-1,u))%u==0
            D=s*y1-t*y2
            assert D%c==0
            assert (s*y1-x)%c==0
            peaks+=1
            if D==0:
                assert y1%t==y2%s==0 and y1//t==y2//s
                j=y1//t
                assert (s*t*j-xu)%u==0
                equality[r]+=1
                zero+=1
    assert max(equality.values(),default=0)<=1 # actual short |j| range < u
print("paired CRT peaks",peaks, "exact integer zero",zero)

corners=[]
for y,pi,eta,d,j in product(*[[F(a),F(b)] for a,b in
    [(".266975",".267177"),(".498325",".498527"),(".061649",".061851"),
     (".211499",".215501"),("0",".001965")]]):
    s=pi+eta-d-j
    v=pi-d
    h=y+s+pi+eta-1
    f=y-d-j
    rho=eta-j
    m=2*h-s
    corners.append({
        "full shared slot or same outer r":m-f,
        "mixed long+short":m-f+max(0,m),
        "at least two long, no short":2*m-f,
        "lone long (unpaid)":rho+m-f,
        "integer-zero peak lift relative u":2*rho-h,
        "fixed-p fourth volume over C^2":3*v+h-2*(y+s),
    })
for k in corners[0]:
    a,b=min(v[k] for v in corners),max(v[k] for v in corners)
    print(k,a,b,f"[{float(a):.9f},{float(b):.9f}]")
assert max(v["full shared slot or same outer r"] for v in corners)==F("-.051689")
assert max(v["mixed long+short"] for v in corners)==F("-.047700")
assert max(v["lone long (unpaid)"] for v in corners)==F(".010162")
assert max(v["integer-zero peak lift relative u"] for v in corners)<0
assert max(v["fixed-p fourth volume over C^2"] for v in corners)==F("-.192427")

