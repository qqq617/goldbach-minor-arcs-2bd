#!/usr/bin/env python3
"""Exact linked md,m finite kernels, signed copy identity and n=0 corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd

count=[0]*9
mvals=(5,15,35,77)
ds=(4,8,9,11,13)
for m,d,n,ell,b,nu,h in product(mvals,ds,(-7,0,4),(0,1,2,5,9),
                               (-12,1,19),(0,1,3,8),(1,2,17)):
    if gcd(m,d)>1 or gcd(b,m*d)>1 or gcd(h,d)>1: continue
    # Exact geometric a sum, followed by recording exponent numerators
    # modulo md (no evaluation of roots of unity needed).
    actual=[]
    for eta in range(m*d):
        if gcd(eta,m*d)>1: continue
        if (-b*pow(eta,-1,m)-ell)%m: continue
        ex=(-n*eta + m*(nu*h*b*pow(m*eta,-1,d)))%(m*d)
        actual.append(ex)
    target=[]
    if gcd(ell,m)==1:
        a=n*b*pow(d*ell,-1,m)
        for z in range(d):
            if gcd(z,d)>1: continue
            q=(-n*z+nu*h*b*pow(z,-1,d))*pow(m,-1,d)
            target.append((d*a+m*q)%(m*d))
    assert sorted(actual)==sorted(target)
    count[0]+=1
    if gcd(ell,m)>1:
        assert not actual
        count[1]+=1
    if n==0 and gcd(ell,m)==1:
        assert sorted(actual)==sorted((m*nu*z)%(m*d) for z in range(d) if gcd(z,d)==1)
        count[2]+=1
        if nu%d==0:
            assert all(z==0 for z in actual)
            count[3]+=1

def tent(t): return max(F(0),1-abs(t))
for eta,R in product((-31,-17,-1,1,17,31),(1,2,5,9)):
    q=abs(eta)
    for a0 in range(q):
        line=sum(tent(F(a0+j*q,R*eta)) for j in range(-2*R,2*R+1))
        assert line==R
        count[4]+=1
        if eta<0: count[5]+=1

for m,d,eta,H,lam in product((15,77),(8,13),range(-13,14),(1,7),(-4,2)):
    if not eta or gcd(m,d)>1 or gcd(eta,m*d)>1 or gcd(H,d)>1 or gcd(lam,m*d)>1:
        continue
    c1=lam
    b=eta*c1
    assert gcd(b,m*d)==1
    c=H*c1
    for nu in (-3,1,5):
        left=F(nu*c*pow(m,-1,d),d)
        lifted=F(nu*H*b*pow(m*eta,-1,d),d)
        assert (left-lifted).denominator==1
        count[6]+=1
        if eta<0: count[7]+=1

out=[]
for n,s,q,b in product(*[(F(a),F(b)) for a,b in (
        ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'),
        ('.2899','.2903'))]):
    k = n+q+s-1
    out.append(3*k/2-n/2-b/2)
    count[8]+=1
assert max(out)==F('-.0608725') and max(out)+F('.0550')==F('-.0058725')
assert all(count)
print("linked exact finite and signed-copy counts",count)
print("relative n=0 power",float(max(out)+F('.0550')))
