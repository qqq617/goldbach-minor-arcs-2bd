from fractions import Fraction as F
from itertools import product
from math import gcd,prod

def ephase(num,mod): return F(num,mod)%1
def divs(pp):
    return tuple(prod(p for p,f in zip(pp,bs) if f) for bs in product((0,1),repeat=len(pp)))

# Exact relative clock, coset line step, and signed reduced y congruence.
steps=tests=shifts=0
for pp,qq in (((3,5),(7,11)),((5,7),(11,13)),((7,11),(13,17))):
    Q,Qp=prod(pp),prod(qq)
    N=Q*Qp
    C=Qp*pow(Qp,-1,Q)
    for d,A0,Xb in product((2,4,19),(-3,-2,-1,1,2,3),range(-50,51)):
        if gcd(d,N)!=1 or gcd(A0,d)!=1 or not Xb or Xb%d or gcd(Xb,N)!=1:
            continue
        for u,up,g1,g2 in product(range(-4,5),range(-3,4),divs(pp),divs(qq)):
            l=u-up
            g=g1*g2
            Q1,Q2=Q//g1,Qp//g2
            Y=(Xb*l*pow(Q2,-1,Q1))%Q1 if Q1>1 else 0
            assert ephase(Xb*(u*C+up*(1-C)),N)==(ephase(Xb*up,N)+ephase(l*Xb*pow(Qp,-1,Q),Q))%1
            assert ephase(g*A0*Xb*pow(N,-1,d),d)==0
            assert ephase(g*l*Xb*pow(Qp,-1,Q),Q)==ephase(Y,Q1)
            shifts+=1
            for yy in (Y,Y-Q1,Y+Q1,0,-1,1):
                if (Xb*l-Q2*yy)%Q1==0:
                    k=(Xb*l-Q2*yy)//Q1
                    assert Xb*l==Q2*yy+Q1*k
                    if yy:
                        assert F(Xb*l-Q1*k,yy)==Q2
                    elif l:
                        assert l%Q1==0
                    if k==0 and l:
                        assert l%Q2==0
                    tests+=1
            steps+=1

# Relative l multiplicities are actual ordered pairs before any conditioning.
lag_counts=0
for U in range(1,80):
    d={}
    for a,b in product(range(-U,1),repeat=2):
        d[a-b]=d.get(a-b,0)+1
    assert sum(d.values())==(U+1)**2
    for l,w in d.items():
        assert w==U+1-abs(l)
        assert F(w,(U+1)**2)<=F(1,U+1)
        lag_counts+=1

D,S0,S1,Es=map(F,(".290050",".299890",".300185","-.001090"))
T0=4*S0-F(".468605")
lam1=F("1.350")+D-8*S0
gamma=D+Es-2*S0
L0=S0-(D+F(".562500")+S1-1)
Lq0=L0-F(".0720")
# Width losses x_i and their actual common q maximum: original rho^(1/2)
# pays the inverse fourth root of any three recovered slots uniformly.
wc=0
for xx in product(range(0,9),repeat=3):
    slots=(max(xx),)+xx
    for deleted in range(4):
        assert sum(slots)-slots[deleted] <= 2*sum(xx)
        wc+=1
P3=3*L0
assert (T0,lam1,gamma,L0,Lq0,P3)==tuple(map(F,(".730955","-.759070","-.310820",".147155",".075155",".441465")))
assert lam1+2*S1==F("-.158700")
assert (D-3*S0,D+lam1,D-T0)==tuple(map(F,("-.609620","-.469020","-.440905")))
assert gamma+F(".0650")<0
assert gamma+S1+F(".0650")==F(".054365")<F(".0544")
assert gamma+2*S1+F(".0650")==F(".354550")
assert gamma+F(".0650")==F("-.245820")
assert gamma+2*S1+F(".0650")-2*S0==F("-.245230")
high=D-2*S0-F(".0650")
mixed=D-2*S0+F(".0650")+2*F(".0544")-P3
assert (high,mixed)==(F("-.374730"),F("-.577395"))
final=(F(".0085")-F(".1340"))/2+F(".1500925")+high/4
assert final==F("-.0063400")<F("-.0054")
print(dict(clock_shifts=shifts,crt_steps=steps,readbacks=tests,ordered_lag_counts=lag_counts,width_corners=wc,
           largest_ratio=str(high),mixed_ratio=str(mixed),linear=str(final)))
