"""Rational endpoint and finite arithmetic checks for 297."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from check_296 import run_lean

twotheta = F(7, 32)


def affine():
    t = twotheta
    first = []
    for y, w, q in product(map(F, (".256", ".270")), map(F, (".572", ".586")),
                           map(F, (".538", ".542"))):
        base = -1+w+3*y/2
        first.append(base+max(0,F(1,4)+(w-q)/4-y)+max(0,y/4+(1-t)*(1-2*q))/2)
        assert 2*y/5 <= w+q-1 <= 2*y/3
        assert 3*w-q-1-y <= F("-.036")
    assert max(first) == -F(79,16000)
    print("first spectrum:", max(first))

    second, same, strict = [], [], []
    for a,b,e,z,fg in product(*[map(F,row) for row in
            ((".199",".201"),(".479",".481"),(".059",".061"),(".3355",".344"))],(0,1)):
        q = b+e
        g = fg*e
        S,H = a+e,q-z
        T = S-g
        J = S+q+z-1-g
        assert 0 < J < min(T, H) and T <= S and H < S
        assert (H+T)*t < H
        assert J-H+t*max(0,J+H-S) < 0
        loss = max(0,F(1,2)-2*S+g)
        extra = max(0,H-T)
        base = 3*S+q-z-1
        assert -g+loss+extra <= 0
        second.append(base-3*g+loss+extra)
        same.append(-a+H/2-g/2+loss/2+max(0,2*q-1-g)/2)
        strict.append(J-H+t*max(0,J+H-S))
        d = 1-a-z
        assert 2*((2*S-g)+d+a+J/2+H-(d+b+2*S)) == base-3*g
    assert max(second) == -F(3,400) and max(same) <= F("-.053")
    print("second spectrum, equal primes (extra), frequency absorption:",
          max(second),max(same),max(strict))


def small_primes():
    def prime(n):
        return n > 1 and all(n % d for d in range(2,int(n**.5)+1))
    count = correction = 0
    for R in range(2,12):
        for n in range(R+1,(R+1)**3):
            rough = all(n % d for d in range(2,R+1))
            pairs = [(p,n//p) for p in range(R+1,int(n**.5)+1)
                     if n%p == 0 and prime(p) and prime(n//p)]
            assert int(prime(n)) == int(rough)-len(pairs)
            count += 1
            correction += len(pairs)
    print("rough indicator, two-prime corrections:",count,correction)


def gcd_counts():
    pairs = diagonals = 0
    for u1,u2,e1,e2 in product((11,13,17),(11,13,17),range(1,11),range(1,11)):
        if any(n%4 == 0 or n%9 == 0 for n in (e1,e2)):
            continue
        g = gcd(e1,e2)
        t1,t2 = u1*e1//g,u2*e2//g
        q = u1*u2*e1*e2//g
        assert q == g*t1*t2
        if u1 != u2:
            assert gcd(t1,t2) == gcd(g,t1*t2) == 1
            assert all(q % (p*p) for p in (2,3,5,7,11,13,17))
        for H in (3,13,21):
            sols = {}
            for i,j in product(range(-H,H+1),repeat=2):
                if not (i and j):
                    continue
                k = i*t2-j*t1
                assert g*k == i*u2*e2-j*u1*e1
                pairs += 1
                diagonals += not k
                sols[k] = 1+sols.get(k,0)
            step = max(t1,t2)//gcd(t1,t2)
            assert max(sols.values()) <= 1+2*H//step
            assert sols.get(0,0) == 2*(H//step)
    print("frequency pairs, zero differences:",pairs,diagonals)


if __name__ == "__main__":
    affine()
    small_primes()
    gcd_counts()
    run_lean(297, "ShortDualColumn", "TwoRemainingBands")
