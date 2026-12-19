"""Finite arithmetic and exact powers for native two-aligned rank-three."""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod

p = (101, 103, 107)
P = prod(p)
widths = range(-2, 3)
K0 = 24

def crt(delta):
    return sum(a*(P//q)*pow(P//q, -1, q) for a,q in zip(delta,p)) % P

def eligible(v,f):
    n,*delta = v
    return n!=0 and gcd(n,f*P)==1 and 0 not in delta and len(set(delta))==3

def row(delta,lift=0):
    return (crt(delta)+lift*P,*delta)

tests = 0
for f in [6,12,30,42,60,77,105,126,210]:
    seeds=[row(ds,lift) for ds in product(widths,repeat=3) for lift in (0,1)
           if eligible(row(ds,lift),f)][:10]
    assert len(seeds)==10
    for v in seeds:
        outputs={}
        for ds in product(widths, repeat=3):
            for lift in (-1,0,1):
                w=row(ds,lift)
                out=None
                for k in range(1,K0+1):
                    z=tuple(a+k*b for a,b in zip(v,w))
                    if eligible(z,f):
                        out=z
                        break
                assert out is not None
                n,*delta=out
                assert all(abs(x)<q and (n-x)%q==0 for x,q in zip(delta,p))
                outputs[out]=outputs.get(out,0)+1
                tests+=1
        assert max(outputs.values())<=K0
assert tests==33750

slo,shi=map(F,('.299890','.300185'))
zlo,zhi=map(F,('.289950','.290050'))
qlo,qhi=map(F,('.562400','.562500'))
blo,bhi=map(F,('.289900','.290300'))
jm=F('.027835')
xlo=F('.450925')
lmin=F('.147450')
f0=F('.1340')
pivot=F('.1600')
assert 6*zhi-5*f0==F('1.070300')
assert 4*slo==F('1.199560')
assert 3*jm-xlo/2==F('-.1419575')
bsum=F('.0054')/3
def low(s,z,q,B):
    return F(7,12)*pivot+F(29,24)*s-F(4,3)*B-(2*z+s-q)/4+bsum
top=max(low(s,z,q,B) for s,z,q,B in product((slo,shi),(zlo,zhi),(qlo,qhi),(blo,bhi)))
b4=pivot+3*lmin-F('.0085')-shi-bhi
assert b4==F('.003365') and top==-F(38749,4800000)
assert F(7,12)-F(3,4)==-F(1,6)
tail=top-F(3,4)*b4
assert tail==-F(50863,4800000)
assert max(top,tail)<F('-.0054')
print(tests, top, tail, b4)
