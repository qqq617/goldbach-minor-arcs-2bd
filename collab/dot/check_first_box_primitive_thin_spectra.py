from collections import Counter
from itertools import product
from math import gcd

def units(q):
    return [x for x in range(q) if gcd(x, q) == 1]

def canon(v, q):
    # Exact group-algebra comparison, after prime cyclotomic reduction.
    shift = v[q - 1]
    return tuple(v[i] - shift for i in range(q - 1))

def local(q, h, c, r):
    left, right = [0]*q, [0]*q
    for n in units(q):
        left[-r*n % q] += 1
        for v,w in product(units(q), repeat=2):
            left[(h*v+n*w+c*pow(v*w,-1,q)-r*n)%q] += q-1
    if r:
        right[0] -= q
        for v in units(q):
            right[(h*v+c*pow(r*v,-1,q))%q] += q*(q-1)
    assert canon(left,q) == canon(right,q), (q,h,c,r)

def cyclic(v,w,q):
    o=Counter()
    for a,x in v.items():
        for b,y in w.items():
            o[(a+b)%q] += x*y
    return o

def coeff_local(q,h,n,c,d):
    o=Counter({0:1})
    for v,w in product(units(q),repeat=2):
        o[(d*(h*v+n*w+c*pow(v*w,-1,q)))%q] += q-1
    return o

def coeff_rank2_local(q,h,c,r,d):
    o=Counter({0:-1})
    for v in units(q):
        o[(d*(h*v+c*pow(r*v,-1,q)))%q] += q-1
    return o

def reduce30(o):
    # Phi_30=X^8+X^7-X^5-X^4-X^3+X+1.
    phi=[1,1,0,-1,-1,-1,0,1,1]
    v=[o[i] for i in range(30)]
    for i in range(29,7,-1):
        c=v[i]
        for j,k in enumerate(phi):
            v[i-8+j] -= c*k
    return v[:8]

def crt(h,c,r,swapped):
    q=30
    if gcd(h*c,q)!=1:
        return
    left,right=Counter(),Counter()
    for n in units(q):
        v=Counter({(-r*n)%q:1})
        for p in [2,3,5]:
            d=q//p
            hp,np,cp=((h,n,c) if not swapped else (n,h,c))
            w=coeff_local(p,hp,np,cp,pow(d,-1,p))
            v=cyclic(v,Counter({a*d:x for a,x in w.items()}),q)
        left.update(v)
    if gcd(r,q)==1:
        right=Counter({0:q})
        for p in [2,3,5]:
            d=q//p
            w=coeff_rank2_local(p,h,c,r,pow(d,-1,p))
            right=cyclic(right,Counter({a*d:x for a,x in w.items()}),q)
    assert reduce30(left) == reduce30(right),(h,c,r,swapped)

local_checks=0
for p in [2,3,5,7,11,13]:
    for h,c,r in product(units(p),units(p),range(p)):
        local(p,h,c,r)
        local_checks+=1
crt_checks=0
for h,c,r,swapped in product(units(30)[:4],units(30)[2:5],range(30),[False,True]):
    crt(h,c,r,swapped)
    crt_checks+=1
print(f'PASS: {local_checks} local checks, {crt_checks} CRT checks in both thin-coordinate orientations')
