from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt

def test_arch():
    count = 0
    S, N, D, M = 11, 7, 11**4, 4
    for a,d,s,h in product((-80,-61,51,76), (1,3,6),
                            map(F, ("-3/2","-1/4","0","5/4")), (-7,-3,1,5)):
        assert abs(a) > M*d
        X, u = max(abs(a),d), 6
        G = F(S**3,X)
        t = F(D*h,u*S)/(a+d*s)
        assert (t > 0) == (h*a > 0)
        assert -F(a,d)+F(D*h,u*S*d)/t == s
        assert F(D,S*abs(a+d*s)) == F(D,S*abs(a))/abs(1+F(d,a)*s)
        normalized = F(D,S**4)*F(X,d)*F(N,u)*(F(h,N)*G)/t
        assert normalized == F(D*h,u*S*d)/t
        count += 1
    return count

def test_center():
    count = 0
    A,D = 31, 17*19*23*29
    for u,ell,d,h in product(range(2,17),(-3,-1,1,2,3),range(1,15),range(-12,13)):
        if gcd(A*D*ell,u) != 1:
            continue
        q = gcd(u,d)
        v = u//q
        xs = [x for x in range(u) if gcd(x,u) == 1]
        hit = sum((h-d*x) % u == 0 for x in xs)
        phiv = sum(gcd(x,v) == 1 for x in range(v))
        assert F(hit,len(xs)) == F(int(gcd(h,u) == q),phiv)
        k = int((ell*D*h-A*d) % u == 0)
        if h%q == 0:
            assert k == int((ell*D*(h//q)-A*(d//q)) % v == 0)
        else:
            assert not k
        if v == 1:
            assert F(k)-F(hit,len(xs)) == 0
        count += 1
    return count

def tau(n):
    return sum(1 if j*j == n else 2 for j in range(1,isqrt(n)+1)
               if n%j == 0)

def test_sparse_divisors():
    qs = [31*37,31*41,37*43,41*47,43*53]
    b = [F(1,3),-F(5,4),F(2),-F(1,7),F(9,4)]
    count = 0
    for d,q in product(range(1,31),repeat=2):
        if d%q:
            continue
        vs = [u//q for u in range(9,31) if gcd(u,d) == q and u//q>1]
        assert len(vs) == len(set(vs))
        assert all(gcd(Q,v) == 1 for Q in qs for v in vs)
        val = sum(b[i]*b[j] for v in vs for i,j in product(range(len(qs)),repeat=2)
                  if (qs[i]-qs[j]) % v == 0)
        diag = len(vs)*sum(x*x for x in b)
        off = sum(abs(b[i]*b[j])*tau(abs(qs[i]-qs[j]))
                  for i,j in product(range(len(qs)),repeat=2) if i != j)
        assert val >= 0 and abs(val-diag) <= off
        count += 1
    return count

def test_corner():
    A,D,S,N,P = 561,123,19,11,7
    G=F(S**3,A)
    U=A*D
    assert (P*G/N)*F(U,S**4)**2 == F(P*D*D,N*S*S)/G
    corners = [2-3*z-2*q
               for z,q in product(map(F,(".28995",".29005")),
                                  map(F,(".5624",".5625")))]
    assert max(corners) == F(".00535")
    assert max(corners)-F(".0115") == F("-.00615")

print("arch sign/relabel:", test_arch(), "signed quotient masks:", test_center(),
      "sparse divisor classes:", test_sparse_divisors())
test_corner()
print("closed-frame maximum: -.006150")
