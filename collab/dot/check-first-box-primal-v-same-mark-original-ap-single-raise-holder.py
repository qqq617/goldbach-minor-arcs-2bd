from fractions import Fraction as F
from itertools import product
from math import gcd

edges=[(".14995",".15005"),(".25995",".26005"),(".199815",".20006"),
       (".49995",".50000"),(".06245",".06250")]
cap={}
for x,y,d,p,e in product(*(tuple(map(F,t)) for t in edges)):
    N=x+y; B=p+e-d; f=N-B; h=N+d+p+e-1
    K=B+3*d-N; Y=h+2*d
    base=F(".018")/2+h+d+(B+f)/2-3*N/2
    v={
        "raised fixed square cap":max(0,1-5*d),
        "raised ordinary square cap":max(0,2*K-5*d),
        "raised full Holder":base+(max(0,1-5*d)+max(0,2*K-5*d))/4,
        "squarefree full Holder":base+(max(0,1-4*d)+max(0,2*K-4*d))/4,
        "first small dyad postcharge":(2*d-K)*(F(1,2)-F(7,64))+(f-F(".018"))*F(7,64),
        "second small dyad postcharge":-h/2+2*d*F(7,64),
        "second length vs raised level":Y-5*d,
    }
    for k,a in v.items():
        cap[k]=max(cap.get(k,a),a)
assert cap["raised full Holder"]==F("-.002095")
assert cap["raised fixed square cap"]==F(".000925")
assert cap["squarefree full Holder"]==F(".097860")
for k,v in cap.items(): print(k,f"{float(v):.12f}",v)

# Recurrence check of the fixed-index square expansion and the general two-array Hecke grouping,
# using exact rational generic local parameters at three test primes.
Ps=(2,3,5)
val=tuple(map(F,("5/3","-7/8","2/5")))
seq={}
for q,Lq in zip(Ps,val):
    seq[q]=[F(1),Lq]
    for i in range(15):
        seq[q].append(Lq*seq[q][-1]-seq[q][-2])
def hecke(n):
    w=F(1)
    for q in Ps:
        r=0
        while n%q==0:
            n//=q;r+=1
        w*=seq[q][r]
    assert n==1
    return w
def divs(n):
    L=[1]
    for q in Ps:
        pref=L[:]
        while n%q==0:
            n//=q
            pref=[j*q for j in pref]
            L+=pref
    assert n==1
    return L
S=[2**i*3**j*5**k for i,j,k in product(range(4),repeat=3)]
fixed=general=0
for a in S:
    assert hecke(a)**2==sum(hecke(a*a//(d*d)) for d in divs(a))
    fixed+=1
    for b in S:
        assert hecke(a)*hecke(b)==sum(hecke(a*b//(d*d)) for d in divs(gcd(a,b)))
        general+=1
print("32 corners;",fixed,"fixed squares;",general,"two-array Hecke cells")
