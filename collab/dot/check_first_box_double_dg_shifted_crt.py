from itertools import product
from fractions import Fraction as F
from collections import Counter
from math import gcd

def units(p): return range(1,p)
def add(C, p, k, x=1): C[k%p]+=x
def f2(p,c,w):
    return Counter((v+c*pow(w*v,-1,p))%p for v in units(p)) if w else Counter()
def f3(p,a):
    return Counter((v+w+a*pow(v*w,-1,p))%p for v,w in product(units(p),repeat=2))
def mul(C,D,p,sgn=1):
    R=Counter()
    for a,x in C.items():
        for b,y in D.items(): add(R,p,a+sgn*b,x*y)
    return R
def reduce(C,p): return tuple(C[i]-C[p-1] for i in range(p-1))

n=0
for p in [3,5,7,11]:
 for c,cc,j in product(units(p),units(p),range(p)):
    lhs=Counter();rhs=Counter()
    for w in range(p):
        a=mul(f2(p,c,w),f2(p,cc,(w-j)%p),p,-1)
        for k,v in a.items(): add(lhs,p,k,p*v)
    for h in range(p):
        a=mul(f3(p,c*h),f3(p,cc*h),p,-1)
        for k,v in a.items(): add(rhs,p,k-h*j,v)
    assert reduce(lhs,p)==reduce(rhs,p),(p,c,cc,j)
    n+=1
print('Local exact identities:',n)

n=0
for d,dd,s,t,g,gg in [(11,13,3,5,7,17),(17,19,3,5,7,11)]:
    B=s*t;D=d*dd
    for v,vv,w,j in product(units(d),units(dd),range(B),range(B)):
        a=(v*pow(B,-1,d))%d
        aa=(vv*pow(B,-1,dd))%dd
        l=(a*dd-aa*d)%D
        z=(l*B+j*D)%(B*D)
        shift=F(pow(B,-1,g),g)-F(pow(B,-1,gg),gg)
        assert (F(a,d)-F(aa,dd)+F(j,B)+shift-F(z,B*D)-shift).denominator==1
        assert (z*pow(D,-1,B))%B==j
        assert ((z*pow(B,-1,d))*pow(dd,-1,d)*B)%d==v
        assert ((-z*pow(B,-1,dd))*pow(d,-1,dd)*B)%dd==vv
        n+=1
print('CRT residue identities:',n)

mx1=-99;mx2=-99;mn=99
for z,sig,q,h in product([.28995,.29005],[.29989,.300185],[.5624,.5625],[0]):
    h=z+sig+q-1;g=z+sig-q
    mx1=max(mx1,2*h+g/2+sig-z/2)
    mx2=max(mx2,2*h+z/4+3*g/4+5*sig/8)
    mn=min(mn,(z-g-sig/2)/2)
assert abs(mx1-.4744975)<1e-10 and abs(mx2-.586399375)<1e-10 and abs(mn-.05606125)<1e-10
print('Corner exponents:',mx1,mx2,mn)
