from fractions import Fraction as F
from itertools import product
from math import gcd, prod


def check_frame():
    frame = tuple(tuple(map(F, row)) for row in (
        (".14995", ".15005"), (".25995", ".26005"),
        (".199815", ".20006"), (".5624", ".5625")))
    rows = []
    for x, y, d, z in product(*frame):
        c = x+y+d
        f, h = c-z, c+z-1
        alpha = F(".018")
        assert y-h-alpha > 0
        rows.append((2*f, 2*f-x, 2*f-d, 2*f-y,
                     2*f-c+alpha+h, 2*f+h-y-3*alpha))
    m = tuple(map(max, zip(*rows)))
    assert m == tuple(map(F, (".095520", "-.054530", "-.104540",
                              "-.164530", "-.324080", "-.045970")))
    return len(rows), m


def indexed_subsets(tags):
    return [frozenset(p for j,p in enumerate(tags) if mask & (1 << j))
            for mask in range(1 << len(tags))]


def check_reassembly():
    proj = roles = zero = diagonal = 0
    for c, px, D1, s, t, a, b, A in (
        (29,5,7,11,13,2,3,17),
        (43,7,11,17,19,3,2,23),
    ):
        R, ST = px*D1, s*t
        assert gcd(A,c*R*ST) == gcd(c,R*ST) == gcd(a*b,c*R*ST) == gcd(a,b) == 1
        for delta in (1, px, D1):
            R0, Q = R//delta, (R//delta)*ST
            tags = tuple(p for p in (px,D1,s,t) if Q % p == 0)
            masks = indexed_subsets(tags)
            for m, js, jt in product(sorted({-R,0,1,2,R,*range(3,8)}),
                                      sorted({-a,-1,1,a}),
                                      sorted({-b,-1,1,b})):
                x = c*m-A
                vs, vt = a*m+R*js, b*m-R*jt
                us, ut = c*vs-a*A, c*vt-b*A
                assert b*us-a*ut == c*R*(b*js+a*jt)
                assert gcd(us,c) == gcd(ut,c) == 1 and us and ut and x
                if b*js+a*jt == 0:
                    assert js % a == jt % b == 0
                    u = js//a
                    assert jt == -b*u and us == a*(c*(m+R*u)-A)
                    assert ut == b*(c*(m+R*u)-A)
                    assert (us % s == 0) == ((c*(m+R*u)-A) % s == 0)
                    diagonal += 1
                Fs, Ps, Bs = {}, {}, {}
                for p in tags:
                    z = m if R0 % p == 0 else (vs if p == s else vt)
                    y = x if R0 % p == 0 else (us if p == s else ut)
                    Z, H = int(z % p == 0), int(y % p == 0)
                    assert H*Z == 0
                    Fs[p] = H-F(1,p)
                    Ps[p] = -(Z-F(1,p))/(p-1)
                    Bs[p] = H-F(1-Z,p-1)
                    assert Bs[p] == Fs[p]-Ps[p]
                    if R0 % p == 0 and (m == 0 or vs == 0 or vt == 0):
                        assert m % p == 0 and Bs[p] == 0 and Fs[p] == -F(1,p)
                        zero += 1
                all_m_proj = {}
                for MS in masks:
                    M, T = prod(MS), Q//prod(MS)
                    val = F(0)
                    for IS in masks:
                        I = prod(IS)
                        IB, IR = gcd(I,ST), gcd(I,R0)
                        ER = gcd(M,R0)//gcd(gcd(M,I),R0)
                        Mp = M//gcd(M,I)
                        L = c*(ST//IB)*ER
                        kap = R0//(ER*IR)
                        assert kap*L*I == c*ST*R0
                        if x % kap != 0:
                            continue
                        n = x//kap
                        Xi = (L//(c*Mp))*A*(I//gcd(I,M))*pow(T,-1,c*Mp)
                        if I % s:
                            Xi += (L//s)*delta*I*js*pow(a*t,-1,s)
                        if I % t:
                            Xi -= (L//t)*delta*I*jt*pow(b*s,-1,t)
                        if (n+Xi) % L == 0:
                            val += F((-1)**(len(IS)+len(MS)), I*prod(z-1 for z in MS))
                    assert val == prod(Ps[p] if p in MS else Fs[p] for p in tags)
                    all_m_proj[MS] = val
                    proj += 1
                for P in masks:
                    N = tuple(p for p in tags if p not in P)
                    calc = sum((-1)**len(J)*all_m_proj[P|J] for J in indexed_subsets(N))
                    assert calc == prod(Ps[p] if p in P else Bs[p] for p in tags)
                    roles += 1
    return proj, roles, zero, diagonal


if __name__ == "__main__":
    n, m = check_frame()
    print(f"{n} exact frame corners: {', '.join(f'{v:.6f}' for v in map(float,m))}")
    print("exact projected/full coefficients, complete role sums, true zero axes, matched slopes:",
          *check_reassembly())
