from fractions import Fraction as F
from itertools import product
from math import gcd

frame=tuple(tuple(map(F,s.split())) for s in (
    ".14995 .15005",".25995 .26005",".199815 .20006",
    ".49995 .50000",".06245 .06250"))
worst={}; minimum={}
for x,y,d,p,e in product(*frame):
    N=x+y; B=p+e-d; J=1-N-B; H=2*d-J; F0=N-B; X=F0+d; Y=H+2*d
    th=F(7,64)
    vals={
       "unraised no fixed index":H-B+d/2,
       "fixed-index interpolation including auxiliary":H-B+d/2+th/2+F(".0005"),
       "tiny arch second plateau":th*Y-H/2,
       "overwritten crude fixed fourth":H-B+d/2+(1-3*d)/4+F(".0005"),
    }
    gaps={"fixed good-index second moment":3*d-F(1,2),
          "first-array product sieve":3*d-2*X,
          "right genuine length sieve":3*d-Y,
          "amp-prime L packing":2*d-(d+H)}
    for k,v in vals.items():worst[k]=max(worst.get(k,v),v)
    for k,v in gaps.items():minimum[k]=min(minimum.get(k,v),v)
assert tuple(worst.values())==tuple(map(F,(
    "-.089750","-.0345625","-.023522890625",".010705")))
assert min(minimum.values())>0
for k,v in worst.items(): print(k,f"{float(v):.12f}",v)
for k,v in minimum.items(): print(k,f"{float(v):.12f}",v)

# Positive pointwise/second moment interpolation at an exact finite measure.
moment_checks=0
for vals,wts in product(product(range(-3,4),repeat=3),product(range(1,5),repeat=3)):
    sq=sum(w*l*l for w,l in zip(wts,vals))
    fourth=sum(w*l**4 for w,l in zip(wts,vals))
    assert fourth<=max(abs(l) for l in vals)**2*sq
    moment_checks+=1

# Local product expansion used in the first spectral fourth, including the
# ramified geometric factor where the Hecke gcd-divisor is restricted away.
hecke_checks=0
for t,ram in product((-3,-2,-1,0,1,2,3),(0,1)):
    u=[1,t]
    for j in range(2,19):
        u.append(t*u[-1]-(0 if ram else u[-2]))
    for i,j in product(range(10),repeat=2):
        stop=0 if ram else min(i,j)
        assert u[i]*u[j]==sum(u[i+j-2*d] for d in range(stop+1))
        hecke_checks+=1

# Coprime old shift and fixed-Hecke divisor preserve uniqueness of amp label.
r,rp,pp=7,17,19;q=rp*pp
L_table={}
for p in (11,13):
    for ell,n in product(range(-12,13),(-5,-4,-3,-2,-1,1,2,3,4,5)):
        assert 2*abs(p*n)<q and 0<abs(n)<11
        L=ell*q+p*n*r
        assert L not in L_table and L
        L_table[L]=(p,ell,n)
shift_checks=0
for d1,a0 in product((1,2,3,5),(1,2,3,7)):
    old_second_indices={}
    for L,label in L_table.items():
        if L%(d1*a0):continue
        L0=L//(d1*a0)
        assert L0 not in old_second_indices
        old_second_indices[L0]=label
        shift_checks+=1

# Exact reciprocity used in p pooling (ag,rr')=1, including nonprime ag.
reciprocity=0
for M,ag,p,xi in product((5*7,7*11,11*13),(2,3,4,6,9,12),(17,19,23),range(-7,8)):
    if gcd(M,ag)>1:continue
    phase= -F(xi*p*pow(ag,-1,M),M)
    split= F(xi*(p%ag)*pow(M,-1,ag),ag)-F(xi*p,ag*M)
    assert (phase-split).denominator==1
    reciprocity+=1
print("positive moment cases",moment_checks,"exact Hecke local products",hecke_checks,
      "L labels",len(L_table),"shortened-array labels",shift_checks,"real reciprocity rows",reciprocity)
