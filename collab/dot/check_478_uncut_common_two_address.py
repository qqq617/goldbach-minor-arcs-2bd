from fractions import Fraction
from math import gcd
from random import Random

rng = Random(478118)
r,s,rp,t = 5,7,11,13
p,po,D,L = r*s,r*rp,s*rp,r*s*rp*t
checks = roots = 0
for _ in range(3200):
    f = rng.choice((1,2,3,17))
    C,w = r*t*f,t*f
    delta,b,Ab = rng.choice((1,2,3,17)),rng.choice((1,2,3,17)),rng.choice((1,2,3,17,19,34))
    g,eps = rng.choice((1,2,3,4,6,7,8)),rng.choice((-1,1))
    v = rng.choice([a for a in range(1,p) if gcd(a,p)==1])
    z = rng.choice([a for a in range(1,C) if gcd(a,C)==1])
    h1 = (s*Ab*pow(D,-1,C)*pow(z,-1,C)-w*b*pow(delta*v,-1,p))%(C*s)
    h2 = (rp*z-w*eps*pow(g,-1,po))%(C*rp)
    h1 += rng.randrange(-2,3)*C*s; h2 += rng.randrange(-2,3)*C*rp
    if _%3==0: h1 += w*rng.randrange(-3,4)
    if _%7==0: h2 += w*rng.randrange(-3,4)
    if h2==0 or (h1*h2-Ab)%w: continue
    kap = (h1*h2-Ab)//w
    if not kap: continue
    # Active geometric integer all-unit scope for f,h1,h2,kappa.
    if gcd(f*h1*h2*kap,L)>1: continue
    d0 = gcd(h2,kap)
    assert Ab%d0==0
    hbar,kbar = h2//d0,kap//d0
    assert gcd(hbar,kbar)==1
    l,w0 = divmod(w,abs(hbar))
    if hbar<0: l=-l
    h10 = h1-kbar*l
    j = l+eps*d0*g
    wj,hj = w0+hbar*j,h10+kbar*j
    assert h2*h10-kap*w0==Ab
    assert eps*wj==g*h2+eps*w
    assert h1*wj-hj*w==eps*g*Ab
    for u in (-4,-1,0,1,3,5,7):
        P=delta*u*g*kap+eps*delta*u*h1+b*g*h2+eps*w*b
        assert P==eps*(delta*u*hj+b*wj)
        c=0
        ginv=pow(g,-1,po)
        zz=(h2+w*eps*ginv)//rp%C if (h2+w*eps*ginv)%rp==0 else None
        for e,sgn in ((1,1),(r,-1),(s,-1),(p,1)):
            count=0
            if zz is not None and gcd(zz,C)==1:
                for v in range(1,p):
                    if gcd(v,p)>1 or (v-u)%(p//e): continue
                    if (h1-s*Ab*pow(D,-1,C)*pow(zz,-1,C)+w*b*pow(delta*v,-1,p))%(C*s)==0:
                        count+=1
            actual = Fraction(sgn*count,e)
            sr = int(gcd(h1*w,s)==1)
            rr = int(gcd(hj*wj,r)==1)
            cs = sr*(Fraction(-1,s) if e%s==0 else int((delta*u*h1+b*w)%s==0))
            cr = rr*(Fraction(-1,r) if e%r==0 else int((delta*u*hj+b*wj)%r==0))
            assert actual == int(wj%rp==0 and gcd(h2,w)==1)*cs*cr
            roots += count
            checks += 1
assert checks > 17000 and roots > 1500
print(checks,roots)
