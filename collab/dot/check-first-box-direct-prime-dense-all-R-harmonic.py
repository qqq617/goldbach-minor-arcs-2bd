from cmath import exp, pi
from fractions import Fraction as F
from itertools import product
from math import gcd


def check_frame():
    frame = tuple(tuple(map(F, r)) for r in (
        (".14995", ".15005"), (".25995", ".26005"),
        (".199815", ".20006"), (".5624", ".5625")))
    rows = []
    for x, y, d, z in product(*frame):
        n, c = x+y, x+y+d
        f, h = c-z, c+z-1
        alpha = F(".018")
        assert c-alpha-h < 2*y
        assert n-f > y
        assert h < y and alpha < x
        main = 2*alpha+(f-alpha)+d+3*y+h-2*c
        assert main == alpha+d+3*y-1
        rows.append((main, f+h-y, 2*f-2*y))
    out = tuple(map(max, zip(*rows)))
    assert out == tuple(map(F, ("-.001790", "-.039730", "-.424580")))
    return len(rows), out


def e(n, d):
    return exp(2j*pi*((n % d)/d))


def check_v_completion():
    completed = pole_cells = m_gauss = 0
    for s, t, a, g, p, R, A in ((5,7,2,1,3,11,13),
                                (7,11,3,2,5,13,17)):
        q = a*g
        L = q*s*t
        assert gcd(q*p*R*A,s*t) == 1
        for v0, m, js, jt in product(range(q), range(4), (-1,1), (-1,1)):
            V_s, V_t = a*m+R*js, a*m+R*jt
            if V_s % s == 0 or V_t % t == 0:
                pole_cells += 1
                continue
            bs = a*A*g*pow(p*V_s,-1,s) % s
            bt = a*A*g*pow(p*V_t,-1,t) % t
            total = ((s*t)*v0*pow(s*t,-1,q) +
                     q*t*bs*pow(q*t,-1,s)+q*s*bt*pow(q*s,-1,t))
            if q == 1:
                total = s*bt*pow(s,-1,t)+t*bs*pow(t,-1,s)
            for nu in range(L):
                got = sum((int(v%s==bs)-F(1,s))*(int(v%t==bt)-F(1,t))*e(nu*v,L)
                          for v in range(v0,L,q))
                if gcd(nu,s*t) != 1:
                    assert abs(got) < 1.e-10
                    continue
                crt = (nu*v0*pow(s*t,-1,q)*s*t if q > 1 else 0)
                crt += q*t*(nu*A*pow(p*t*V_s,-1,s))
                crt += q*s*(nu*A*pow(p*s*V_t,-1,t))
                assert (crt-nu*total) % L == 0
                assert abs(got-e(crt,L)) < 1.e-10
                completed += 1
                for mark, j, other in ((s,js,t),(t,jt,s)):
                    B = nu*A*pow(p*other,-1,mark) % mark
                    assert B
                    for mu, mm in product(range(mark), range(mark)):
                        u = (a*mm+R*j) % mark
                        if u == 0:
                            continue
                        am = pow(a,-1,mark)
                        orig = B*pow(u,-1,mark)+mu*mm
                        shifted = B*pow(u,-1,mark)+mu*am*u-mu*am*R*j
                        assert (orig-shifted) % mark == 0
                        m_gauss += 1
    return completed, pole_cells, m_gauss


def check_same_mark():
    cells = 0
    for s,a,p,R,A in ((11,2,3,5,7),(13,3,5,7,11)):
        for m,v in product(range(s), repeat=2):
            hits = 0
            for j in (-2,-1,1,2):
                x = (a*m+R*j) % s
                if not x:
                    continue
                u = a*A*pow(p*x,-1,s) % s
                assert u
                C = int(v == u)-F(1,s)
                assert (v != 0)*C == (C+ F(int(v==0),s))
                hits += v == u
                cells += 1
            assert hits <= 1
    return cells


if __name__ == "__main__":
    n, m = check_frame()
    print(f"{n} rational corners: {', '.join(f'{x:.6f}' for x in map(float,m))}")
    print("completed v phases, explicit pole cases, affine m-Kloosterman records:",
          *check_v_completion())
    print(check_same_mark(), "same-mark uniqueness and unit-correction cells")
