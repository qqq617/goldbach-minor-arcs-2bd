"""Check the finite algebra behind the integer-r active-slot separation.

The finite Fourier comparisons are numerical; CRT, incidence locks and
the analytic budget's corner arithmetic are checked as exact integers/rationals.
"""
from cmath import exp, pi
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod


def e(q,a):
    return exp(2j*pi*((a % q)/q))


def close(a,b,scale=1):
    assert abs(a-b) <= 2e-8*max(1,abs(a),abs(b),scale), (a,b,scale)


ps=(5,7,11,13)
D=prod(ps)
psi={p:[F(0)]+[F((2*a+3*p)%9-2,8) if min(a,p-a)<=2 else F(0)
                  for a in range(1,p)] for p in ps}
means={p:sum(psi[p])/(p-1) for p in ps}
f={p:[x-means[p]*(a!=0) for a,x in enumerate(psi[p])] for p in ps}
fhat={p:[sum(float(x)*e(p,-a*v) for a,x in enumerate(f[p]))/p
         for v in range(p)] for p in ps}
for p in ps:
    assert f[p][0]==sum(f[p])==0
    close(fhat[p][0],0)
    for v in range(p):
        raw=sum(float(x)*e(p,-a*v) for a,x in enumerate(psi[p]))/p
        close(fhat[p][v],raw-float(means[p])/p*(p*(v==0)-1))

comp=locks=zeros=0
for u,r,A,ell in ((2,4,3,1),(3,9,2,1),(4,8,3,1),(4,6,1,3)):
    assert gcd(u,r)>1 and gcd(u*r,D)==1 and gcd(A*ell,u)==1
    data={-3:F(2,3),-1:F(-1,3),0:F(3,5),2:F(1,4)}
    for j in range(5):
        for active in combinations(ps,j):
            U=prod(active)
            inactive=[p for p in ps if p not in active]
            # All inactive Mobius choices, including those whose dual window is short.
            for bits in product((0,1),repeat=len(inactive)):
                a=prod(p for p,b in zip(inactive,bits) if b)
                B=D//(U*a)
                al=(-A*a*pow(ell*D,-1,u))%u
                q=u*U
                rr=pow(r,-1,U) if U>1 else 0
                lhs=sum(float(w)*e(u,al*m)*prod(
                    f[p][r*a*m*pow(D//p,-1,p)%p] for p in active)
                        for m,w in data.items())
                rhs=0j
                for y in range(q):
                    if (ell*B*y+A)%u: continue
                    assert (y-U*al)%u==0 and gcd(y,u)==1 and y!=0
                    z=(y*pow(u,-1,U))%U if U>1 else 0
                    assert (u*z+U*al-y)%q==0
                    vloc=[(z*B*rr)%p for p in active]
                    coeff=prod(fhat[p][v] for p,v in zip(active,vloc))
                    if abs(coeff)>1e-14:
                        for p,v in zip(active,vloc):
                            assert (u*r*v-y*B)%p==0 and u*r*v-y*B!=0
                            locks+=1
                    if not active:
                        assert coeff==1
                    assert (ell*B*(y+q)+A)%u==0
                    rhs+=coeff*sum(float(w)*e(q,y*m) for m,w in data.items())
                close(lhs,rhs,1)
                comp+=1

# Exact regroup by Z, for one inactive prime in each possible position.
regroups=0
for u,r,A,ell in ((4,8,3,1),(4,6,1,3),(3,9,2,1)):
    for p0 in ps:
        U=D//p0
        for a in (1,p0):
            B=p0//a
            old={}
            for y in range(-30,31):
                if (ell*B*y+A)%u: continue
                Z=B*y
                assert Z and gcd(Z,u)==1
                if ell*Z+A==0:
                    assert B==1 or A%p0==0
                    zeros+=1
                assert F(y,a*u*U)==F(Z,u*D)
                assert all((y*B*pow(u*r,-1,p)-Z*pow(u*r,-1,p))%p==0
                           for p in ps if p!=p0)
                old[Z]=F(1,a)*means[p0]
            new={Z:F(1,a)*means[p0] for Z in range(-30*B,30*B+1)
                 if Z%B==0 and (ell*Z+A)%u==0}
            assert old==new
            regroups+=len(old)

corners=list(product((F('.28995'),F('.29005')),
                     (F('.29989'),F('.300185')),
                     (F('.5624'),F('.5625'))))
for z,s,q in corners:
    f0=z+s-q
    h=z+s+q-1
    V=s-h
    K=h+2*s
    L=z+2*s-h
    for j in range(3):
        for i in range(5-j):
            Y=z+(i+j)*s-K
            estimate=(z-f0)+(4-j)*s+Y+2*s+j*V+K-i*s+4*(h-s)
            assert estimate-(2*z+4*s+2*h)==-f0+(j-2)*V
            assert -f0+(j-2)*V<=F('-.02734')
    assert K+L==z+4*s
    second=2*(z+s)+2*V
    fourth=2*(z+s)+3*V+max(0,s-z)
    third=(second+fourth)/2
    estimate=K+s+4*(h-s)+third-(2*z+4*s+2*h)
    assert estimate==(h-z)/2<=F('-.0686575')
    assert K+s+4*(h-s)+fourth-(2*z+4*s+2*h)==s-z
print(f'{comp} finite paired Poisson checks (all gcd(u,r)>1), {locks} active prime locks, '
      f'{regroups} exact Z-regrouped terms, {zeros} zero-u-lock checks, {len(corners)} corners')
