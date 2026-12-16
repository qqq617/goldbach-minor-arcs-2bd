from fractions import Fraction as F
from math import gcd
from itertools import product
for K,X,p,t in product(range(-29,30),range(-35,36),(5,7,11,13),(2,3,5,7,11)):
    if not K or X%p or K%p==0 or X%K==0: continue
    g=gcd(K,X); k0=K//g; x0=X//g
    assert g>0 and gcd(k0,x0)==1 and x0%p==0 and abs(x0)>=p
    if K%t:
        assert (X*pow(K,-1,t)-x0*pow(k0,-1,t))%t==0
rows=[]
for z,s,q in product(map(F,(".28995",".29005")),map(F,(".29989",".300185")),map(F,(".5624",".5625"))):
    h=z+s+q-1
    rows.append((2*h+s-2*z-F(".026"),h-z+F(".0027"),s-z))
cols=tuple(zip(*rows))
assert tuple((max(cols[0]),max(cols[1]),min(cols[2])))==tuple(map(F,("-.000445","-.134615",".00984")))
print("complete noninteger windows: gcd/outer-prime lock and corners",*[float(x) for x in (max(cols[0]),max(cols[1]),min(cols[2]))])
