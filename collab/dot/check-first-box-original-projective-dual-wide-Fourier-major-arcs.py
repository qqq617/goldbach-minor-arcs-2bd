"""Finite conductor checks and exact corner ledger for the .335 Fourier arcs."""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod

def inv(x, b):
    return pow(x, -1, b) if b > 1 else 0

def distance(x, b):
    y = x % b
    return min(y, b-y)

shorts, longs, pstar = (2,3,5,7), (29,31,37,41), 11
svalues = tuple(p*v for p,v in zip(shorts,longs))
M = prod(svalues)
rows = repeated = degenerate = lp = long = short_lock = cancelled = 0
for b in [*range(1,105),121,125,132,143,175,218,220,231,343]:
    delta = gcd(b,M)
    l = b//delta
    m0 = M//delta
    assert gcd(m0,b)==1
    lp += l==pstar
    long += l==1 and b==29
    for rho in {0,1,2,3,5,7,b-1,b//2}:
        if not 0<=rho<b or gcd(rho,b)!=1:
            continue
        w = rho*m0 % b
        assert gcd(w,b)==1
        for p,s in zip(shorts,svalues):
            di = gcd(b,s)
            s0 = s//di
            bi = l*di
            for own,fr in product((1,p),(1,pstar)):
                d = own*fr
                g = gcd(bi,d)
                L = bi//g
                assert gcd(s0,L)==gcd(d//g,L)==1
                residue = w*(d//g)*inv(s0,L)
                assert distance(rho*d*(M//s),b)==distance(residue,L)*(delta//di)*g
                rows += 1
                repeated += gcd(delta,l)>1
                degenerate += L==1
                if L==1:
                    assert l in (1,pstar)
                if L>1 and l==pstar:
                    assert L*d<=p*pstar
                if l==1 and di==p and own==1:
                    assert L==p and L*d<=p*pstar
                    short_lock += 1
                if own==p and gcd(b,p)==1:
                    assert (residue-w*(fr//g)*inv(s0//p,L))%L==0
                    cancelled += 1
assert (rows,repeated,degenerate,lp,long,short_lock,cancelled)==(9280,3280,1503,7,1,216,3492)

# Explicitly count nonzero centered unit intervals without a +1.
ap = 0
for L in range(2,40):
    for z2 in range(2*L):
        ns = sum(gcd(x,L)==1 and 2*distance(x,L)<=z2 for x in range(L))
        assert ns <= z2
        if z2<2:
            assert ns==0
        ap+=1
assert ap==1558

corners = list(product(*(tuple(map(F,x)) for x in (
    (".259950",".260050"),(".199815",".200060"),("0",".002620"),
    (".499950",".500000"),(".499950",".500000"),
    (".062450",".062500"),(".062450",".062500")
))))
B=F(".335000")
maxima=[-1]*3
minH=minR=minY=minX=1
for n,d,j,pi,po,ei,eo in corners:
    P=d+j; J=eo-j; R=pi-d; I=ei-j+R; S=J+po-d
    H=P+I+S+n-1; C=n+S; target=2*n+2*I+S
    x=3*I+H-C  # M/(CV), with V=I/H on this exponent frame.
    base=(C+n)/2+2*I-target
    terms=[base+B+2*max(0,B-R)+J/2,base+2*H,base+(R+3*H)/2]
    maxima=[max(a,b) for a,b in zip(maxima,terms)]
    minH=min(minH,H); minR=min(minR,R); minY=min(minY,C); minX=min(minX,x)
assert len(corners)==128
assert maxima==list(map(F,("-.00467500","-.07092250","-.01344750")))
assert (minH,minR,min(minX,minY)-B-F(".046000"))==tuple(map(F,(".182070",".299890",".238670")))
assert minH>F(".125000") and minR+F(".059830")>B
print(rows,repeated,degenerate,cancelled,ap,len(corners),*(str(x) for x in maxima))
