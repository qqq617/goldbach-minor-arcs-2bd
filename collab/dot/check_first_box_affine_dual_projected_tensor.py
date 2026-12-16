"""Finite projection and Gauss identities for the first-box affine chart."""
from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import gcd, pi, prod
from random import Random

rng = Random(20261216)
primes=(2,3,5,7)
D=prod(primes)
u=11
log={pow(2,j,u):j for j in range(u-1)}
assert len(log)==u-1

def e(q,n):
    return exp(2j*pi*(n%q)/q)

def rat_complex_close(a,b):
    assert abs(a-b)<2e-9*max(1,abs(a),abs(b)),(a,b)

pts=list(product(*(range(p) for p in primes)))
cent=lambda x,p:(x+p//2)%p-p//2
psi = [{v:F((7*v+3*i)%11-3,3) for v in range(p)} for i,p in enumerate(primes)]
for i,p in enumerate(primes):
    mean=sum(psi[i].values())/p
    psi[i]={v:w-mean for v,w in psi[i].items()}
    assert sum(psi[i].values())==0

def separated(v):
    return all(v) and len(set(v))==len(v)

raw={v:prod(psi[i][x] for i,x in enumerate(v)) if
     separated(tuple(cent(x,p) for x,p in zip(v,primes))) else F(0) for v in pts}
assert any(raw.values())

def average(table,i):
    result={}
    for v in pts:
        result[v]=sum(table[v[:i]+(t,)+v[i+1:]] for t in range(primes[i]))/primes[i]
    return result

proj=raw
for i in range(4):
    av=average(proj,i)
    proj={v:proj[v]-av[v] for v in pts}
assert any(proj.values())
mean_checks=0
for i,p in enumerate(primes):
    for v in pts:
        assert sum(proj[v[:i]+(j,)+v[i+1:]] for j in range(p))==0
        mean_checks+=1

# Affine-zero projection may survive on a real collinear ray, but only if
# at least three coordinates were averaged, regardless of their replacements.
coll_checks=0
for vi in range(-2,3):
    if any(cent(vi % p,p)!=vi for p in primes):
        continue
    ww=tuple(vi%p for p in primes)
    for mask in range(16):
        table=raw
        for i in range(4):
            if mask>>i&1:
                table=average(table,i)
        if mask.bit_count()<3:
            assert table[ww]==0
            coll_checks+=1

def f(d,a):
    if any(d%p==0 for p in primes):
        return F(0)  # finite chart, zero at infinity or nonprimitive
    return proj[tuple(a*pow(d,-1,p)%p for p in primes)]

torus=[(d,a,float(f(d,a))) for d in range(D) for a in range(D) if f(d,a)]
ft_checks=0
for xi,eta in [(0,0),(1,0),(0,1),(1,1),(2,3),(5,9),(11,11),(23,11)]:
    val=sum(w*e(D,pow(u,-1,D)*(xi*d+eta*a)) for d,a,w in torus)
    rat_complex_close(val,D*float(f(eta,-xi)))
    ft_checks+=1
for m in (2,3,4,5,7,11,13,17,19,44):
    for d,a,w in torus[::50]:
        assert f(m*d,m*a)==(f(d,a) if gcd(m,D)==1 else 0)

def char(j,x):
    return e(u-1,j*log[x%u]) if x%u else 0j
tau={j:sum(char(j,t).conjugate()*e(u,t) for t in range(u)) for j in range(u-1)}
cg=0
for j in range(1,u-1):
    for xi,eta in product(range(u),repeat=2):
        g=sum(char(j,d).conjugate()*e(u,pow(D,-1,u)*(xi*d+eta*a))
              for d,a in product(range(u),repeat=2))
        expected=(u*tau[j]*char(j,xi)*char(j,D).conjugate()
                  if eta%u==0 and xi%u else 0j)
        rat_complex_close(g,expected)
        cg+=1

lock_check=0
for d,h,A,ell in product(range(1,u),repeat=4):
    ratio=ell*D*h*pow(A*d,-1,u)%u
    nonprincipal=sum(char(j,ratio) for j in range(1,u-1))/(u-1)
    rat_complex_close(nonprincipal,int((ell*D*h-A*d)%u==0)-1/(u-1))
    lock_check+=1

additive=0
for _ in range(1000):
    h,xi,A,m,ell=(rng.randrange(1,u) for i in range(5))
    z=ell*h*xi*pow(A*m,-1,u) % u
    val=sum(tau[j]*char(j,z) for j in range(1,u-1))/(u-1)
    rat_complex_close(val,e(u,z)+1/(u-1))
    t=h*xi*pow(A*m,-1,u)%u
    assert (h*xi-A*m*t)%u==0 and t
    additive+=1

corners=product((F(".28995"),F(".29005")),(F(".29989"),F(".300185")),
                (F(".5624"),F(".5625")))
lo,hi,delta=F(".2895"),F(".29010"),F(".0025")
worst=[F(-1)]*4
for z,s,q in corners:
    h,f,v=z+s+q-1,z+s-q,1-z-q
    d0_lo=h+2*s-hi
    assert d0_lo>F(".15")+s+F(".0027")
    nonprin=F(3,2)*q+F(7,2)*s-z-1-2*lo
    Mmid=nonprin-F(".032")
    Mtail=1+s-2*z-2*lo-F(".15")
    collinear=v-f-lo
    avg_error=s-z+q+delta-2*lo-F(".032")
    worst=[max(a,b) for a,b in zip(worst,(Mmid,Mtail,collinear,avg_error))]
assert worst==[F("-.0065525"),F("-.008715"),F("-.16929"),F("-.035765")]
print(f"{mean_checks} coordinate-mean audits; {coll_checks} artificial-collinear cancellations")
print(f"{ft_checks} finite projective FT; {cg} local Gauss checks; {additive} exact additive masks")
print(f"{lock_check} nonprincipal lock-minus-mean checks")
print("Worst tail and collinear exponents: "+", ".join(str(float(x)) for x in worst))
