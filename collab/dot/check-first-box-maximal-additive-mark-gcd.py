from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt

def primes(n):
    return [p for p in range(2,n+1) if all(p%j for j in range(2,isqrt(p)+1))]

def divisors(n):
    return [j for j in range(1,n+1) if n%j==0]

# Both exact inverse-return cases with signed first and second peaks.
checks=[0,0]
opposite=[0,0]
for v,p,a,b,s,t,A,g,pX in [
        (451,17,2,3,13,19,2,2,23),(437,13,2,3,17,29,2,2,11),
        (647,13,2,3,17,19,4,2,23),(919,17,2,3,19,23,2,2,29)]:
    c=v*p
    ks=(v-pX*s)//g
    if not (gcd(A*g*a*b*s*t*pX,c)==1 and c>0 and ks>0
            and g*ks==v-pX*s and gcd(s,a*A*v)==1):
        continue
    for e in divisors(v):
        v0=v//e
        for branch in (0,1):
            ell=e*(p if branch else 1)
            for z0 in range(1,120):
                if gcd(z0,c)>1:
                    continue
                D1=z0%(c//ell)+(c//ell)
                assert D1>0 and D1%v0==z0%v0
                for i,j in product((-1,0),repeat=2):
                    y1=-A*g*a*pow(pX*s*z0,-1,c)%c+i*c
                    y2=-A*g*b*pow(pX*t*z0,-1,c)%c+j*c
                    num=ks*D1*y1-a*A
                    assert y1 and y2 and num%v0==0
                    mm=num//v0
                    K=pX*s*mm+a*A*e
                    assert K!=0 and gcd(v0,p)==1
                    if branch==0:
                        assert (pX*s*D1*y1+A*g*a)%p==0
                        assert K%p==0
                    if ks%a==0 and gcd(v0,a)==1:
                        assert mm%a==0
                    xi,rem=divmod(b*s*y1-a*t*y2,c)
                    assert rem==0 and (c*xi-b*s*y1)%t==0
                    assert b*s*y1-c*xi==a*t*y2
                    checks[branch]+=1
                    opposite[branch]+=int(xi!=0)

# Exact nonzero AP count and finite prime residue check, including empty rays.
n_ap=n_empty=n_hit=0
small_primes=primes(79)
for s,g,w,L in product(small_primes,(1,2,3,4,7),(1,2,3,5,11,17),
                        (1,2,4,8,14,27,70)):
    if gcd(g,w)>1:
        continue
    actual=[t for t in small_primes if 0<abs(t-s)<=L and
            (t-s)%g==0 and (t-s)%w==0]
    assert len(actual)<=2*(L//(g*w))
    n_ap+=1
    n_hit+=bool(actual)
    if L<g*w:
        assert not actual
        n_empty+=1

# For each opposite t, the congruence contains at most one integer in a
# signed aperture of total length < t, also when the right-hand side is 0.
n_res=0
for t in small_primes[1:]:
    R=(t-1)//2
    for c,rhs in product((1,6,17,55,102),range(t)):
        if gcd(t,c)>1:
            continue
        assert sum((c*xi-rhs)%t==0 for xi in range(-R,R+1))==1
        n_res+=1

# True bc congruences on one fixed a,t row. The same integer signed
# aperture is used for every b; b changes its phase, not the row index.
n_full=n_rays=n_units=0
amps=[11,13,17,19]
for a,t,c,carrier in product(amps,(53,59,61,67,71,73),(23,29,34,55,102),
                             range(0,91)):
    if gcd(c,a*t)>1:
        continue
    R=7
    assert 2*max(amps)*R<a*t
    records=[]
    for b in amps:
        if a==b:
            continue
        row=[xi for xi in range(-R,R+1) if (c*xi-b*carrier)%(a*t)==0]
        assert len(row)<=1
        records.extend((b,xi) for xi in row)
        n_full+=1
    for (b,xi),(bp,xip) in product(records,repeat=2):
        if b==bp:
            continue
        assert b*xip==bp*xi and xi%b==xip%bp==0
        n_rays+=1
    n_units+=any(xi%b for b,xi in records)
    assert sum(xi%b!=0 for b,xi in records)<=1

margins=[]
for x,y,d,q in product(*[map(F,I) for I in [('.14995','.15005'),
        ('.25995','.26005'),('.199815','.20006'),('.5624','.5625')]]):
    h=x+y+d+q-1
    alpha=F('.018')
    assert alpha<h
    margins.append((alpha+h-F('.192'),alpha+h-d,h-F('.174'),
                    h-d,h-alpha-F('.156'),h-alpha-d))
assert len(margins)==16
mx=tuple(max(z[i] for z in margins) for i in range(6))
assert mx==tuple(map(F,('-.001340','-.009400','-.001340',
                       '-.027400','-.001340','-.045400')))
assert min(checks)>0 and min(opposite)>0 and n_empty>0 and n_hit>0
assert n_rays>0 and n_units>0
print('main first returns, nonzero opposite quotient',checks,opposite)
print('AP cells, empty no-endpoint cells, hit cells, opposite residues',
      n_ap,n_empty,n_hit,n_res)
print('full at congruences, ordered coincident rays, nondividing rays',
      n_full,n_rays,n_units)
print('exact corner pairs (basic, weighted, inactive nondividing)',
      ' '.join('%.6f'%m for m in mx))
