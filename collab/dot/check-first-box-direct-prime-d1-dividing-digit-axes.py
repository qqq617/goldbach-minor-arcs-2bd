from fractions import Fraction as F
from itertools import product
from math import gcd, prod


def check_frame():
    frame = tuple(tuple(map(F, row)) for row in (
        (".14995", ".15005"), (".25995", ".26005"),
        (".199815", ".20006"), (".5624", ".5625"),
    ))
    alpha = F(".018")
    rows = []
    for x, y, d, q in product(*frame):
        c = x+y+d
        f, h = c-q, c+q-1
        assert alpha+h-y < -F(".069")
        assert alpha+h-d < -F(".009")
        assert alpha+h+y-d-x > 0
        assert (1+f-alpha-c) == c-alpha-h
        a = 2*(f-alpha)+2*h-2*y
        b = a+alpha+y-h
        rows.append((a, b, b+alpha+y-h))
    maxima = tuple(map(max, zip(*rows)))
    assert maxima == tuple(map(F, ("-.115460", "-.009970", ".095520")))
    return len(rows), maxima


def check_digit_lift():
    out = 0
    for a, b, d, s, t in product((2, 3), (2, 3), (13, 17), (23, 29), (23, 29)):
        if a == b or s == t:
            continue
        for h, hp, k in product(range(-5, 6), range(-5, 6), range(-11, 12)):
            J = a*h*t-b*hp*s
            if 2*abs(J) >= s*t or 2*abs(d*k) >= s*t:
                continue
            residue = (a*t*h-d*k) % s == 0 and (b*s*hp+d*k) % t == 0
            assert residue == (J == d*k)
            if residue and k:
                assert h and hp
                out += 1
    assert out > 0
    return out


def check_projectors():
    phases = unprojected = projected = 0
    patterns = set()
    for c, r, s, t, D1, a, b, Ag in product(
        (37, 41), (5, 7), (17,), (19,), (11, 13), (2, 3), (2, 3), (6, 13),
    ):
        if a == b:
            continue
        Q = r*s*t
        if gcd(Ag, c*Q) != 1:
            continue
        for mask in range(8):
            M = prod(p for j,p in enumerate((r,s,t)) if mask & (1 << j))
            T = Q//M
            inv_T = pow(T, -1, c*M)
            inv_cM = pow(c*M, -1, T) if T > 1 else 0
            phase = F(Ag, c*Q)-F(Ag*inv_cM, T)-F(Ag*inv_T, c*M)
            assert phase.denominator == 1
            for I in (1, r):
                eta = r if M % r == 0 and I == 1 else 1
                if M % r == 0 and I == r:
                    B, I0 = c*(M//r), 1
                else:
                    B, I0 = c*M, I
                L = c*s*t*eta
                assert L % B == 0
                assert (F(I*Ag*inv_T, c*M)-F(I0*Ag*pow(T, -1, B), B)).denominator == 1
                kap = r if M % r and I == 1 else 1
                assert kap*eta*I == r
                patterns.add((M % r == 0, I == r, kap == r, eta == r))
                for js,jt in product(range(-2, 3), repeat=2):
                    Xi = (L//B)*I0*Ag*pow(T, -1, B)
                    Xi += (L//s)*I*D1*js*pow(a*t, -1, s)
                    Xi -= (L//t)*I*D1*jt*pow(b*s, -1, t)
                    for jump in (-1, 0, 1):
                        n = (-Xi) % L + jump*L
                        assert gcd(n, c) == 1
                        assert (kap*n+Ag) % c == 0 and kap*n != 0
                        mm = (kap*n+Ag)//c
                        assert c*mm != Ag
                        for mark, amp, j, sg in ((s,a,js,1), (t,b,jt,-1)):
                            if M % mark:
                                carrier = amp*n+sg*c*eta*I*D1*j
                                assert carrier % mark == 0 and carrier != 0
                                if j == 0:
                                    assert n % mark == 0
                                unprojected += 1
                            else:
                                carrier = amp*mm+sg*kap*eta*I*D1*j
                                assert carrier % mark == 0
                                projected += 1
                        phases += 1
    assert len(patterns) == 4
    return phases, unprojected, projected


if __name__ == "__main__":
    n, w = check_frame()
    print(f"{n} exact corners: {', '.join(f'{float(v):.6f}' for v in w)}")
    print(check_digit_lift(), "true nonzero integer digit lifts")
    print("projector phases, unprojected and projected locks:", *check_projectors())
