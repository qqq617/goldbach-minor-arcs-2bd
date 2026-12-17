from fractions import Fraction as Q
from math import gcd
from itertools import product

primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
          53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109,
          113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179]

def inv(x, p):
    return pow(x, -1, p)

def ds(n):
    return [j for j in range(1, n + 1) if n % j == 0]

def mobius(n):
    out = 1
    for p in primes:
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            out = -out
        if n == 1:
            return out
    assert n == 1
    return out

phase_tests = 0
injectivity_tests = 0
for u, r in product(primes[14:22], primes[25:30]):
    for A in [1, 3, 137]:
        if gcd(A, u*r) != 1:
            continue
        divers = primes[11:22]
        direct = [(A*(inv(d, r)-inv(u, r))) % r
                  for d in divers if d < u]
        assert len(direct) == len(set(direct))
        injectivity_tests += 1
        for d in divers:
            if d >= u:
                continue
            for v in ds(u-d):
                for b in ds((u-d)//v):
                    g = (u-d)//(b*v)
                    for p, j in product(primes[24:32], range(-4,5)):
                        if p == r or j == 0 or A % p == 0:
                            continue
                        c = u*r
                        old = A*g*b*j*inv(d*p,c)
                        middle = -A*j*inv(v*p,c)+u*A*j*inv(v*p*d,r)
                        new = (-r*A*j*inv(v*r*p,u)
                            + u*A*j*inv(v*p,r)*(inv(d,r)-inv(u,r)))
                        assert (old-middle) % c == (old-new) % c == 0
                        phase_tests += 1

collision_tests = 0
for u, r in product(primes[15:18], primes[25:31]):
    for p,p1,j,j1 in product(primes[24:34],primes[24:34],
                              range(-9,10),range(-9,10)):
        if p == r or p1 == r or j == 0 or j1 == 0:
            continue
        dif = j*p1-j1*p
        assert ((j*inv(p,r)-j1*inv(p1,r))%r == 0) == (dif%r == 0)
        if dif%r:
            continue
        n = dif//r
        assert (n == 0) == (p == p1 and j == j1)
        assert abs(n) < u
        for v,A in [(1,1),(7,9),(16,3)]:
            if gcd(A,u*r*p*p1) != 1:
                continue
            direct = -A*j*inv(v*r*p,u)+A*j1*inv(v*r*p1,u)
            reduced = -A*n*inv(v*p*p1,u)
            assert (direct-reduced)%u == 0
            assert (n != 0) == (reduced%u != 0)
            collision_tests += 1

mask_tests = 0
for b,v,j,j1 in product(range(1,13),range(1,26),range(1,13),range(1,13)):
    assert gcd(b*j,b*v) == b*gcd(j,v)
    ie = sum(mobius(s)*mobius(t)
             for s in ds(j) for t in ds(j1)
             if v % (s*t//gcd(s,t)) == 0)
    assert ie == int(gcd(j,v) == gcd(j1,v) == 1)
    mask_tests += 1

# Check the reverse multiplicity parameterization of (7), including signed n.
pool_tests = 0
for u,r,p,p1,j,j1 in product([53,61], [103,127], [107,109,113,131],
                              [107,109,113,131], range(-8,9),range(-8,9)):
    if p == r or p1 == r or j == 0 or j1 == 0:
        continue
    diff = j*p1-j1*p
    if diff == 0 or diff % r:
        continue
    n = diff//r
    A = 5
    B0 = (-A*n*inv(p*p1,u)) % u
    assert 0 < abs(n) < min(p,u) and B0 != 0
    assert p1 % u == (-A*n*inv(B0*p,u)) % u
    assert j1 % abs(n) == (j*p1*inv(p,abs(n))) % abs(n)
    assert (j*p1-j1*p)//n == r
    pool_tests += 1

# The finite half-integer log gate in §2, away from every product jump.
from math import log
log_gate_tests = 0
L0 = 1_000_000
for b,j,K in product(range(1,21),range(1,21),range(1,401)):
    a = int(L0*log(b)) + int(L0*log(j))
    assert (a <= int(L0*log(K+0.5))) == (b*j <= K)
    log_gate_tests += 1

zmin,zmax,fmin,emin,hmax = map(Q,[".28995",".29005",".02734",".06245",".152735"])
qmax,smin,smax,dmax,pimax = map(Q,[".5625",".29989",".300185",".20006",".5"])
ordinary,marked,relative = map(Q,[".0271",".0896",".0001"])
assert (ordinary-fmin)/2 == Q("-.000120")
assert ordinary+(qmax-smin)/4-zmin/2 == Q("-.0522225")
assert (marked-fmin-emin)/2 == Q("-.000095")
assert marked+dmax/4-zmin/2 == Q("-.00536")
assert zmax/2+3*smax/4+5*pimax/4-1 == Q("-.00483625")
assert pimax-Q(".5") == 0
assert pimax-Q(".5")-relative/2 == Q("-.00005")
assert ordinary < emin
assert Q(".199815") > hmax
print(f"{phase_tests} exact CRT splits, {injectivity_tests} inverse injections, "
      f"{collision_tests} wave collisions, {pool_tests} reverse pool checks, "
      f"{mask_tests} gcd/Mobius checks, {log_gate_tests} logarithmic gates; "
      "nine exact endpoint tests passed")
