"""Exact reciprocity and paired-slope tests for AmbientFreePair."""
from math import gcd, lcm
from fractions import Fraction as F
from itertools import product, combinations

P=(5,7,11,13)
pairs=tuple(combinations(P,2))
f_set=(2,3,4,6)
xi_set=(-9,-8,-4,-3,-2,-1,1,2,3,4,8,9)
r_set=(-7,-2,-1,0,1,3,8)
j_set=(-2,-1,1,2)
n_recip=0
for N, f, xi, r, j in product(P+tuple(a*b for a,b in pairs),f_set,xi_set,r_set,j_set):
    if gcd(N,f*xi)!=1 or gcd(j,N)!=1:
        continue
    d=f*abs(xi)
    sig=1 if xi>0 else -1
    x=F(r*j*pow(f*xi,-1,N),N)
    y=F(-sig*r*j*pow(N,-1,d),d)+F(r*j,f*xi*N)
    assert (x-y).denominator==1
    n_recip+=1

n_slope=n_lift=n_nonzero=0
for pa,pb in product(pairs,repeat=2):
    qa=pa[0]*pa[1]
    qb=pb[0]*pb[1]
    d_den=lcm(qa,qb)
    for joined in (False,True):
        units_a=(qa,) if joined else pa
        units_b=(qb,) if joined else pb
        for ja,jb in product(product(j_set,repeat=len(units_a)),
                             product(j_set,repeat=len(units_b))):
            C=sum((d_den//u)*j for u,j in zip(units_a,ja))-sum((d_den//u)*j for u,j in zip(units_b,jb))
            if qa!=qb:
                assert C!=0
                n_nonzero+=1
            elif C==0:
                assert ja==jb
                n_lift+=1
            for f,xi in product(f_set,xi_set):
                m=f*abs(xi)
                if gcd(m,d_den)>1:
                    continue
                H = sum(j*pow(u,-1,m) for u,j in zip(units_a,ja))-sum(j*pow(u,-1,m) for u,j in zip(units_b,jb))
                assert bool(H%m)==bool(C%m)
                assert gcd(d_den//units_a[0],f)==1
                n_slope+=1

S,B,L,N,F_ext,F1,beta=map(F,(".300185",".289900",".14745",".289950",".027340",".1340",".0010"))
K=S-L
geo=S/2+K-B/2-F1/2
diag=S-B-L/2
extra=S/2-B/2-F1/2-L/2
spec=[
    (N/2,F('.1920'),F(1,4),('-.0055975', '-.063915','-.1355575')),
    (N/2+F_ext/4,F('.2190'),F(1,4),('-.0056825','-.050500','-.1221425')),
]
for shift,m,gain,expected in spec:
    got=(geo-shift+gain*m+beta/2,
         diag-shift+(gain+F(1,2))*m+beta/2,
         extra-shift+(gain+F(1,2))*m+beta)
    assert got == tuple(F(x) for x in expected)
    assert max(got)<F('-.0054')
print('reciprocity, slopes, matched equalities, nonzero unequal:',n_recip,n_slope,n_lift,n_nonzero)
