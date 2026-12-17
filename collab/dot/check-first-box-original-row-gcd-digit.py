from fractions import Fraction as Q
from math import gcd
from itertools import product

def divisors(n):
    return [d for d in range(1,n+1) if n%d == 0]

def mu(n):
    s,p = 1,2
    while p*p <= n:
        if n%p == 0:
            n //= p
            if n%p == 0:
                return 0
            s = -s
        p += 1
    return -s if n > 1 else s

mobius_tests = 0
for n,y in product(range(1,81),range(1,21)):
    cc = {b: sum(mu(b//a) for a in divisors(b) if a >= y)
          for b in divisors(n)}
    assert all(b >= y or w == 0 for b,w in cc.items())
    assert sum(map(abs,cc.values())) <= len(divisors(n))**2
    for k in list(range(-28,0))+list(range(1,29)):
        assert sum(w for b,w in cc.items() if k%b == 0) == int(gcd(k,n) >= y)
        mobius_tests += 1

pools, quotient_tests, phase_tests, nondividing_ell = 0,0,0,0
for u,r,A in product([43,47,53,59,61,67],[103,107,109],[2,3,5]):
    c = u*r
    images = {}
    for d in [19,23,29,31,37,41,43,47,53,59,61]:
        if d >= u:
            continue
        for g in divisors(u-d):
            ell = (u-d)//g
            for row_Q in [A*(u-d), A+2*u+d+g+r, g]:
                for b in divisors(row_Q):
                    gp = g*b
                    if gp >= d:
                        continue
                    x = A*gp*pow(d,-1,c)%c
                    assert 0 < x < c
                    assert gp%b == 0
                    if x in images:
                        assert images[x] == (d,gp)
                    images[x] = (d,gp)
                    pools += 1
                    if ell%b:
                        nondividing_ell += 1
                    for j in [-3,-1,1,3]:
                        k = b*j
                        assert k != 0
                        assert Q(k,ell) == Q(b*j,ell)
                        for p in [83,89,97,101]:
                            assert gcd(d*p,c)==1
                            assert (A*g*k*pow(d*p,-1,c)
                                    -A*gp*j*pow(d*p,-1,c))%c == 0
                            phase_tests += 1
                        quotient_tests += 1
assert nondividing_ell > 0

Z0,Z1,S0,S1,Q0,Q1 = map(Q,[".28995",".29005",".29989",".300185",".5624",".5625"])
cs,cn,fx,fs = [],[],[],[]
for z,s,q in product([Z0,Z1],[S0,S1],[Q0,Q1]):
    h = z+s+q-1
    f = z+s-q
    cs.append(2*h-s)
    cn.append(2*h-z)
    fx.append(f+h)
    fs.append(f+h-s)
assert max(cs) == Q(".005285")
assert max(cn) == Q(".015420")
assert max(fx) == Q(".180470")
assert max(fs) == Q("-.119715")
assert (max(cn)-2*Q(".0079"))/4 == Q("-.000095")
assert (max(cs)-2*Q(".0079"))/4 == Q("-.00262875")
print(f"{mobius_tests} exact signed gcd selections, {pools} projective records, "
      f"{nondividing_ell} with b not dividing ell, {quotient_tests} quotients, "
      f"{phase_tests} exact phases and six rational exponent checks passed")
