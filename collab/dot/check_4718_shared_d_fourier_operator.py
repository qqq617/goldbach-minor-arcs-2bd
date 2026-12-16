"""Exact local graph and normalization checks for the shared-d Fourier operator."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

total = zero_mode = nonzero_mode = reconstructed = 0
for p in (5,7,11,13):
    unit=range(1,p)
    rho_unit=range(2,p)
    inv=lambda x:pow(x%p,-1,p)
    forward={}
    for q1,q2,h,r,rp in product(unit,unit,unit,rho_unit,rho_unit):
        k=(-inv(r)+inv(rp))*inv(h)*q2%p
        l=(1-inv(rp))*inv(h)*q2%p
        kp=(rp-r)*inv(h)*q1%p
        lp=(1-rp)*inv(h)*q1%p
        assert l and lp
        key=q1,k,l,q2,kp,lp
        assert key not in forward
        forward[key]=(h,r,rp)
        if k==0:
            assert kp==0 and r==rp==-q2*lp*inv(q1*l)%p
            assert (q1*l+q2*lp)%p!=0
            assert h==(q2*inv(l)+q1*inv(lp))%p
            zero_mode+=1
        else:
            assert kp!=0
            a,ap=k*inv(l)%p,kp*inv(lp)%p
            assert a not in (0,p-1) and ap not in (0,p-1) and a!=ap
            assert r==ap*inv(a)%p
            assert rp==ap*(1+a)*inv(a*(1+ap))%p
            I=q1*l*(1+a)*inv(a)%p
            Ip=q2*lp*(1+ap)*inv(ap)%p
            assert I and (I+Ip)%p==0
            assert h==q1*q2*(inv(a)-inv(ap))*inv(I)%p
            nonzero_mode+=1
        total+=1
    for q1,l,q2,lp in product(unit,repeat=4):
        key=(q1,0,l,q2,0,lp)
        allowed=(q1*l+q2*lp)%p!=0
        assert (key in forward)==allowed
        if allowed: reconstructed+=1
    missing_zero=Counter()
    missing_nonzero=Counter()
    seen=Counter()
    for q1,q2,a,ap,I in product(unit,unit,range(1,p-1),range(1,p-1),unit):
        l=I*a*inv(q1*(1+a))%p
        lp=-I*ap*inv(q2*(1+ap))%p
        key=q1,a*l%p,l,q2,ap*lp%p,lp
        assert (key in forward)==(a!=ap)
        if a!=ap:
            reconstructed+=1
            seen[key]+=1
        else:
            missing_nonzero[key[:3]]+=1
    for q1,l,q2,lp in product(unit,repeat=4):
        if (q1*l+q2*lp)%p==0:
            missing_zero[(q1,l)]+=1
    assert max(missing_nonzero.values())==max(missing_zero.values())==p-1
    assert max(seen.values())==1
    # Full two-dimensional bilinear Fourier orthogonality follows because
    # every nonzero difference induces a nontrivial linear homomorphism.
    for a,b in product(range(p),repeat=2):
        v=Counter((a*r+b*s)%p for r,s in product(range(p),repeat=2))
        assert (v[0]==p*p) if (a,b)==(0,0) else set(v.values())=={p} and len(v)==p
assert reconstructed==total
print("exact invertible graph edges",total, "k=0", zero_mode, "k!=0", nonzero_mode)

rng=Random(471800)
exclusive=0
for d,Q,P,u,up,A in [(29,3*11,7*13,23,31,17),(31,5*11,7*17,23,29,3)]:
    L=d*Q*P
    for _ in range(200):
        b,k,kp,h0 = (rng.randrange(1,5*L) for _ in range(4))
        if gcd(h0,Q)>1:continue
        unitinv=lambda x,m:pow(x,-1,m)
        delta=(k*unitinv(u,Q)-kp*unitinv(up,Q))%Q
        h=P*h0%Q
        raw=(b*h*unitinv(d*P,Q)+A*P*delta*unitinv(d*h,Q))%Q
        normalized=(b*h0*unitinv(d,Q)+A*delta*unitinv(d*h0,Q))%Q
        assert raw==normalized
        exclusive+=1
print("exclusive neighbor cancels",exclusive)

corners=[]
for y,pi,eta,d,j in product(*[[F(a),F(b)] for a,b in
    [(".266975",".267177"),(".498325",".498527"),(".061649",".061851"),
     (".211499",".215501"),("0",".001965")]]):
    s=pi+eta-d-j
    h=y+s+pi+eta-1
    f=y-d-j
    corners.append({
        "b0 over new budget":2*y-f-s-2*h,
        "d below H^2": y-2*h,
        "H below both left primes":h-y,
        "full Gram residual loss":2*s+4*h,
        "relative gain":3*y/2,
        "K below Q":y+f-s,
    })
for k in corners[0]:
    vals=[c[k] for c in corners]
    print(k, min(vals), max(vals), f"[{float(min(vals)):.9f},{float(max(vals)):.9f}]")
for k in ("b0 over new budget","d below H^2","H below both left primes","K below Q"):
    assert max(c[k] for c in corners)<0
assert min(c["relative gain"] for c in corners)==F(".4004625")

