from cmath import exp, pi
from fractions import Fraction as F
from itertools import product
from math import gcd, prod

P = (11, 13, 17, 19)
D = prod(P)

def modcrt(vals, primes):
    den = prod(primes)
    return sum(v*(den//p)*pow(den//p, -1, p)
               for v,p in zip(vals,primes)) % den

def crt_modes():
    n = 0
    for u,r,l in product(range(2,11), range(2,21), (-3,-2,-1,1,2,3)):
        if gcd(r,D) != 1 or gcd(l*23,u) != 1:
            continue
        for tags in product(range(3), repeat=4):
            # 0 inactive unmarked, 1 inactive marked (p|k), 2 active.
            qs = [p for p,t in zip(P,tags) if t == 2]
            U = prod(qs)
            R = prod(p for p,t in zip(P,tags) if t == 1)
            B = D//(U*R)
            vs = [p//2-1 for p in qs]
            z = modcrt([v*r*pow(B,-1,p) for v,p in zip(vs,qs)],qs)
            alpha = (-23*R*pow(l*D,-1,u)) % u
            Z = u*z+U*alpha
            assert (l*B*Z+23) % u == 0
            assert all((Z*B*pow(u*r,-1,p)-v) % p == 0
                       for v,p in zip(vs,qs))
            assert F(D,r)*r == D
            n += 1
    return n

def centered_projection():
    n = legal_zero_J = 0
    for p in P:
        B = [p-1]+[-1]*(p-1)
        for J,y in product(range(p), repeat=2):
            local = sum(B[v] for v in range(p) if (J-y*v) % p == 0)
            if y == 0:
                assert local == 0
            else:
                assert local == B[J*pow(y,-1,p) % p]
                if J == 0:
                    assert local != 0
                    legal_zero_J += 1
            n += 1
    return n, legal_zero_J

def signed_angular():
    n = 0
    for J,y in product(range(-10,11), range(-10,11)):
        if y == 0:
            continue
        g = gcd(J,y)*(1 if y > 0 else -1)
        a,d = J//g,y//g
        assert d > 0 and gcd(a,d) == 1 and (g*a,g*d) == (J,y)
        if J == 0:
            assert (a,d) == (0,1)
        for p in P:
            dstar = D//p
            for m in (-5,-1,1,5):
                u = 10
                assert F(p*m*a,D) == F(m*a,dstar)
                assert F(p*m*d,D) == F(m*d,dstar)
                assert (23*p*m*d*pow(3*D,-1,u)
                        - 23*m*d*pow(3*dstar,-1,u)) % u == 0
                n += 1
    # A short common integer with one marked right prime: the whole m line is gapped.
    N,S,M = 10**5,10**6,24
    for a in range(-10**4,10**4+1,137):
        assert F(2*(abs(a)+M//2),S*S) < F(1,2*N)
    return n

def sinc_alias():
    n = 0
    M = 12
    for t,j in product((F(k,101) for k in range(-20,21)),range(-12,13)):
        if not j:
            continue
        # sin(pi*(j+t))=(-1)^j sin(pi*t), and M is even.
        ratio = (t/(j+t))**M
        assert 0 <= ratio <= (2*abs(t)/abs(j))**M
        n += 1
    return n

def chars(v):
    units = [a for a in range(1,v) if gcd(a,v)==1]
    order = len(units)
    def extend(old):
        if len(old) == order:
            yield old
            return
        a = next(x for x in units if x not in old)
        powers = [1]
        y = a
        while y not in old:
            powers.append(y)
            y = y*a % v
        for k in range(order):
            if (len(powers)*k-old[y]) % order:
                continue
            new = {x*b % v:(e+i*k) % order
                   for x,e in old.items() for i,b in enumerate(powers)}
            yield from extend(new)
    yield from extend({1:0})

def mu(v):
    out = 1
    for p in range(2, v+1):
        if v%p == 0:
            v //= p
            if v%p == 0:
                return 0
            out = -out
    return out

def gauss_check():
    n = 0
    for v in range(2,30):
        cs = list(chars(v))
        order = len(cs)
        assert order == sum(gcd(a,v)==1 for a in range(1,v))
        def e(t):
            return exp(2j*pi*t)
        tau = [sum(e(a/v-b/order) for a,b in c.items()) for c in cs]
        assert abs(tau[0]-mu(v)) < 1e-9
        assert abs(sum(abs(t)**2 for t in tau)-order**2) < 1e-8
        for z in cs[0]:
            assert abs(sum(t*e(c[z]/order) for t,c in zip(tau,cs))/order
                       -e(z/v)) < 1e-9
            n += 1
    r = 0
    for u, m, d in product(range(2,32),range(-4,5),range(1,17)):
        if m == 0:
            continue
        q = gcd(u,m*d)
        v = u//q
        assert gcd(m*d//q,v) == 1
        imgs = {a%v for a in range(u) if gcd(a,u)==1}
        assert imgs == {a for a in range(v) if gcd(a,v)==1}
        r += 1
    return n,r

def corners():
    rows = []
    for z,s,q in product(map(F,(".28995",".29005")),
                         map(F,(".29989",".300185")),
                         map(F,(".5624",".5625"))):
        rows.append((z+s+2*q-2, 2-3*z-2*s-q, q-z-s, (s+q-1)/2,
                     q+s-3*z, q-2*z, (q-s-z)/2, 2-3*z-3*s-q,
                     z+3*q-2, 2*q-s-1, 2-4*z-2*s-q))
    maxima = [max(xs) for xs in zip(*rows)]
    expected = ("-.284765","-.032030","-.027340","-.0686575",
                "-.007165","-.017400","-.013670","-.331920",
                "-.022450","-.174890","-.321980")
    assert maxima == list(map(F,expected))
    return expected

print("k CRT modes:", crt_modes(), "centered/J=0:", centered_projection())
print("signed angular:", signed_angular(), "sinc aliases:", sinc_alias(),
      "Gauss/quotient:", gauss_check())
print("corners:", corners())

def centered_frequency_cells():
    n = 0
    for u,l,d in product(range(2,35),(-3,-1,1,2,5),range(1,38)):
        A = 37
        if gcd(A*l*D,u) != 1:
            continue
        units = [x for x in range(u) if gcd(x,u)==1]
        target = (A*d*pow(l*D,-1,u))%u
        q = gcd(u,d)
        supported = [(A*d*pow(x*D,-1,u))%u for x in units]
        uniq = set(supported)
        assert len(uniq) == sum(gcd(x,u//q)==1 for x in range(u//q))
        for h in range(u):
            actual = int(h==target)-F(supported.count(h),len(units))
            claimed = int((l*D*h-A*d)%u==0)-F(gcd(h,u)==q,len(uniq))
            assert actual == claimed
            if q==u:
                assert actual == 0
            n += 1
    return n

print("exact centered frequency cells:",centered_frequency_cells())
