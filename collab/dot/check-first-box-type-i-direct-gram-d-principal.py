#!/usr/bin/env python3
"""Exact finite/corner audit of the direct positive Gram identities."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from random import Random


def inv(a, m):
    return pow(a, -1, m)


def integral(x):
    assert x.denominator == 1, x


def factors(n):
    out = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def ramanujan(m, z):
    ans = 1
    for p,e in factors(m).items():
        lo = p**(e-1)
        hi = lo*p
        ans *= hi*(z % hi == 0) - lo*(z % lo == 0)
    return ans


rng = Random(0xD0212)
recip = crt = shifted = inflated = projection = 0
for _ in range(6500):
    u,d = rng.sample((5,7,11,13,17,19), 2)
    s,t = (rng.randrange(8,60) for _ in range(2))
    Q = s*t
    if gcd(u*d,Q)>1:
        continue
    A,g = rng.randrange(1,70),rng.randrange(1,d)
    if gcd(A*g,d)>1:
        continue
    R = rng.randrange(7,80)
    if gcd(R,d*Q)>1:
        continue
    h,hp = (rng.randrange(1,d)*rng.choice((-1,1)) for _ in range(2))
    k = h*t-hp*s
    c = u*R
    m = -A*g*inv(c,d)%d + d*rng.randrange(-6,7)
    x = (A*g+c*m)//d
    assert d*x == A*g+c*m
    old = F(k*x*inv(Q,c),c)
    new = -F(k*inv(d,Q)*(m+A*g*inv(c,Q)),Q) + F(k*m,d*Q) + F(A*g*k,d*c*Q)
    integral(old-new)
    recip += 1

    a = rng.randrange(-2*d*Q,2*d*Q)
    z = rng.randrange(1,d*Q)
    if gcd(z,d*Q)==1:
        n = -A*g*k*inv(u,d*Q)
        full = F(a*z+n*inv(z,d*Q),d*Q)
        steps = F((a*z+n*inv(z,d))*inv(Q,d),d)
        steps += F((a*z+n*inv(z,Q))*inv(d,Q),Q)
        integral(full-steps)
        crt += 1
    for j in (-2,-1,0,1,2):
        b = k+j*Q
        assert ((b-k) % Q == 0 and abs(F(b-k,Q)*F(13,5))<F(1,2)) == (b==k)

    for b0 in range(d):
        a0 = b0*Q % d
        integral(F(a0*inv(d,Q)*R,Q)-F(a0*R,d*Q)+F(b0*R,d))
        shifted += 1
    lam = (h*inv(s,d)-hp*inv(t,d))%d
    assert (lam==0)==(k%d==0)
    spectrum = {-A*g*lam*inv(u*v,d)%d for v in range(1,d)}
    assert spectrum == ({0} if lam==0 else set(range(1,d)))
    assert F(ramanujan(d,lam),d)==int(k%d==0)-F(1,d)
    projection += 1
    for v in range(1,d):
        mv = -A*g*inv(u*v,d)%d
        wv = A*g+c*mv
        full = F(h*wv*inv(s,d*c),d*c)
        wave = -F(A*g*h*inv(d*c,s),s)-F(A*g*h*inv(u*v*s,d),d)
        wave += F(A*g*h,d*c*s)
        integral(full-wave)
        if v==R%d:
            assert wv%d==0
            integral(full-F(h*x*inv(s,c),c))
        inflated += 1

lifts = 0
for p in (2,3,5,7,11):
    for e in (2,3,4):
        Q = p**e
        base = Q//p
        for z0 in range(base):
            if z0%p==0:
                continue
            for a in (1,-1,1+p):
                roots = {a*inv(z0+j*base,Q)%Q for j in range(p)}
                z = next(iter(roots))
                assert roots == {(z+j*base)%Q for j in range(p)}
                lifts += 1

means = 0
for q,qp in product(range(1,86), repeat=2):
    fq,fqp = factors(q),factors(qp)
    D,L = gcd(q,qp),lcm(q,qp)
    r,rp = q//D,qp//D
    unmatched_high = any(
        max(fq.get(p,0),fqp.get(p,0)) >= 2 and fq.get(p,0)!=fqp.get(p,0)
        for p in set(fq)|set(fqp)
    )
    for _ in range(3):
        a = rng.choice([a for a in range(max(1,q)) if gcd(a,q)==1])
        ap = rng.choice([a for a in range(max(1,qp)) if gcd(a,qp)==1])
        B = (L//q)*a-(L//qp)*ap
        val = F(ramanujan(L,B),L)
        if unmatched_high:
            assert val == 0
        else:
            assert gcd(D,r*rp)==1 and gcd(r,rp)==1
            assert all(e==1 for e in factors(r*rp).values())
            assert abs(val) <= F(1,r*rp)
        means += 1

def ff(x):
    return tuple(map(F,x))

maxima = [F(-5)]*3
corners = 0
for q,n,p in product(ff((".5624",".5625")),ff((".28995",".29005")),
                     ff((".262265",".26306"))):
    v,f,h = q-p,n-p,2*q+n-p-1
    assert v>n>h and h+f<v and n>f>=0
    for w in (F(0),f):
        vals = (h-p-w,h-p-w+F(".105"),2*h-2*n-2*w)
        maxima = [max(a,b) for a,b in zip(maxima,vals)]
        corners += 1
assert maxima == list(ff(("-.109480","-.004480","-.274530"))), maxima
print("reciprocity",recip,"CRT",crt,"shifted reversal",shifted,
      "unit projectors",projection,"inflated operator",inflated)
print("prime-power lifts",lifts,"complete pair means",means,
      "corners",corners,"maxima",list(map(float,maxima)))
