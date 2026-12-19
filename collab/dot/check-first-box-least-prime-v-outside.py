from fractions import Fraction as Q
from itertools import product
from math import gcd

def F(x):
    return Q(str(x))

ranges = [
    (" .25995", ".26005"),
    (".49995", ".50000"),
    (".06245", ".06250"),
    (".199815", ".200060"),
    (".046750", ".084700"),
]
rows = []
for y, pi, eta, d, omega in product(*(tuple(F(v) for v in rr) for rr in ranges)):
    q, l, rho, nu = pi + eta, pi - d, d + eta, y + omega
    f, h = nu - l, 2*q + (nu-l) - 1
    i417 = q + f + Q(3,2)*y - 1 + max(0,Q(1,4)+f/4-y) + max(
        0, (10*y-27*h)/134, (20*y-67*h)/134)
    rows.append(dict(f=f, gap=l-y, mixed_size=nu+rho, Hmark=h-y,
                     diag=2*f+h-y, zero=2*h-q,
                     same=3*q+Q(13,4)*f-Q(7,4)-y/2, different=i417,
                     second=q+Q(5,4)*f+y/2-Q(3,4), a1=10*y-27*h, a2=20*y-67*h))
expected = dict(mixed_size=".607310", Hmark="-.090240", f=".044860",
                diag="-.000570", zero="-.222880", same="-.046880",
                different="-.001450", second="-.001450")
assert min(r["f"] for r in rows) == F(".006515")
assert min(r["gap"] for r in rows) == F(".039840")
for field, result in expected.items():
    assert max(r[field] for r in rows) == F(result), (field, max(r[field] for r in rows))
assert max(r["a1"] for r in rows) < 0 and max(r["a2"] for r in rows) < 0

def coprimes(values, modulus):
    return all(gcd(x, modulus) == 1 for x in values)

# Finite b=1 offzero readback. Distinct genuine prime types intentionally
# occur in disjoint ranges; the right t slots include non-prime labels.
count = composite = small_g = 0
for yu, yd, pu, pd in product((31,37,41,43,47), (31,37,41,43,47),
                             (7,11,13,17,19), (7,11,13,17,19)):
    u,d = yu*pu, yd*pd
    if not (u>d and gcd(u,d)==1):
        continue
    for l in (5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61):
        if (u-d)%l:
            continue
        for t1,t2 in product((6,10,14,18,22,26,34,38,35,39,46), repeat=2):
            delta=gcd(t1,t2)
            if (u-d)%(l*delta) or not coprimes((u,),l*t1) or not coprimes((d,),l*t2):
                continue
            s,R,g=t1//delta,t2//delta,(u-d)//(l*delta)
            L=l*delta*s*R
            for A in (1,53,59):
                if gcd(A,L)!=1:
                    continue
                i=pow(d*s,-1,u*R)
                num=A*(1+l*delta*g*s*i)
                assert num%u==0
                m=num//u
                assert (m*u-A)%(l*t1)==0
                assert (m*d-A)%(l*t2)==0
                assert Q(m,L)==Q(A,u*L)+Q(A*g*i,u*R)
                count+=1
                composite+= t1>1 and t2>1
                small_g+=g<min(yu,yd,pu,pd)
print(len(rows), "exact corners", count, "readbacks", composite, "composite slots",
      small_g, "readbacks with g below both prime types")