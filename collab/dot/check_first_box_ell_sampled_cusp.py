"""Finite checks for the reduced sampled-fourth cusp; no analytic mixed-cusp estimate."""
from cmath import exp,pi
from fractions import Fraction as F
from itertools import product
from math import gcd

def e(a,n):return exp(2j*pi*(a%n)/n)
def units(n):return [x for x in range(n) if gcd(x,n)==1]
def inv(a,n):return pow(a,-1,n)

fibers=means=cusps=0
m=11*13*17*19
for A,b,d,q in [(7,5,4,6),(7,5,8,12),(5,7,9,6),(7,3,8,18),(11,1,10,9),(5,1,12,16)]:
    if gcd(A*b,d)!=1 or gcd(m,d*q)!=1:continue
    c=d*q
    Ys=[]
    for h in units(d):
        y0=(-A*inv(b*h,d))%d
        group=[(y0+d*t)%c for t in range(q)]
        assert len(set(group))==q and 0 not in group
        Ys+=group
        for B in range(-2*q,2*q+1):
            left=sum(e(-B*Y*inv(m,c),c) for Y in group)
            expected=q*e(A*(B//q)*inv(b*m*h,d),d) if B%q==0 else 0
            assert abs(left-expected)<2e-8
            fibers+=1
    assert sorted(Ys)==[Y for Y in range(c) if gcd(Y,d)==1]
    for B in range(-2*q,2*q+1):
        left=sum(e(-B*Y*inv(m,c),c) for Y in Ys)
        mean=(q*sum(e(A*(B//q)*inv(b*m*h,d),d) for h in units(d))
              if B%q==0 else 0)
        assert abs(left-mean)<2e-8
        means+=1

for M,d in [(12,5),(15,7),(28,9),(65,12),(45,14)]:
    for beta in units(d):
        zeta=(-inv(M*beta,d))%d
        alpha=(1+beta*M*zeta)//d
        assert alpha*d-beta*M*zeta==1
        for n,k in product(range(-3,4),repeat=2):
            assert (n*beta-k*zeta-n*beta-k*inv(M*beta,d))%d==0
            cusps+=1

corners=list(product(map(F,(".28995",".29005")),
                     map(F,(".29989",".300185")),
                     map(F,(".5624",".5625"))))
assert max(q-z-s for z,s,q in corners)==F("-.027340")
assert max(F(".0054")+q-2*z for z,s,q in corners)==F("-.012000")
assert max((z+s+q-1)+s-(z+s-F(".0054")) for z,s,q in corners)<0
print(fibers,means,cusps)
