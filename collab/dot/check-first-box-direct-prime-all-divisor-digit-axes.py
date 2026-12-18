from fractions import Fraction as F
from itertools import product
from math import gcd, prod


def subsets(a):
    return [tuple(x for j, x in enumerate(a) if mask & (1 << j))
            for mask in range(1 << len(a))]


def check_frame_and_I():
    frame = tuple(tuple(map(F, row)) for row in (
        (".14995", ".15005"), (".25995", ".26005"),
        (".199815", ".20006"), (".5624", ".5625"),
    ))
    rows = []
    for x, y, d, z in product(*frame):
        alpha = F(".018")
        c = x+y+d
        f, h = c-z, c+z-1
        assert alpha+h-y < -F(".069")
        assert 1+f-alpha-c == c-alpha-h
        degenerate = f-alpha+h-y
        rows.append((2*degenerate, 2*f-alpha+h-y, degenerate, 2*f))
        key = {"x": x, "d": d, "s": y, "t": y}
        used = {
            1: {(), ("x",), ("d",), ("s",), ("t",),
                ("x", "d"), ("x", "s"), ("x", "t")},
            "x": {(), ("d",), ("s",), ("t",)},
            "d": {(), ("x",)},
        }
        for delta in used:
            K = alpha+h+y-(key[delta] if delta != 1 else 0)
            chars = tuple(z for z in key if z != delta)
            actual = set()
            for I in subsets(chars):
                ilog = sum(key[z] for z in I)
                assert abs(ilog-K) > F(".009")
                if ilog < K:
                    actual.add(I)
            assert actual == used[delta]
            expected = -2 if delta == "x" else 0
            assert sum((-1)**len(I) for I in actual) == expected
    out = tuple(map(max, zip(*rows)))
    assert out == tuple(map(F, ("-.115460", "-.009970", "-.057730",
                                ".095520")))
    return len(rows), out


def check_finite_zero():
    cases = ((1, (11, 31, 59, 61), 900, 0),
             (11, (31, 59, 61), 100, 2),
             (31, (11, 59, 61), 40, 0))
    checks = 0
    for _, tags, N, delta0 in cases:
        terms = [(prod(I), (-1)**len(I)) for I in subsets(tags)]
        small = [(a, mu) for a, mu in terms if a <= N]
        Q = prod(tags)
        assert sum(mu for a, mu in terms if a > N) == delta0
        for k in range(-N, N+1):
            assert sum(mu for a, mu in small if k % a == 0) + (
                delta0 if k == 0 else 0) == int(gcd(k,Q) == 1)
            checks += 1
    return checks


def check_moduli_and_carriers():
    phases = undivided_projected = undivided_unprojected = divided = 0
    for c, px, D1, s, t, a, b, A in product(
        (37, 41), (5, 7), (11, 13), (17,), (19,), (2, 3), (2, 3), (6, 23)
    ):
        if a == b:
            continue
        R = px * D1
        B = s*t
        for delta in (1, px, D1):
            R0 = R//delta
            Q = R0*B
            assert gcd(A,c*Q) == gcd(c,Q) == 1
            tags = tuple(p for p in (px,D1,s,t) if Q % p == 0)
            for ms in subsets(tags):
                M = prod(ms)
                T = Q//M
                inv_cM = pow(c*M, -1, T) if T > 1 else 0
                assert (F(A,c*Q) - F(A*inv_cM,T)
                        - F(A*pow(T,-1,c*M),c*M)).denominator == 1
                for ins in subsets(tags):
                    I = prod(ins)
                    IB, IR, ER = gcd(I,B), gcd(I,R0), gcd(M,R0)//gcd(gcd(I,M),R0)
                    Mp, I0 = M//gcd(I,M), I//gcd(I,M)
                    L = c*(B//IB)*ER
                    kap = R0//(ER*IR)
                    assert L % (c*Mp) == 0 and kap*L*I == c*B*R0
                    assert (F(A*I*pow(T,-1,c*M),c*M)
                            - F(A*I0*pow(T,-1,c*Mp),c*Mp)).denominator == 1
                    for js,jt in product(range(-1,2),repeat=2):
                        Xi = (L//(c*Mp))*A*I0*pow(T,-1,c*Mp)
                        for mark, amp, other, j, sg in (
                            (s,a,t,js,1), (t,b,s,jt,-1)
                        ):
                            if I % mark:
                                Xi += (L//mark)*sg*I*delta*j*pow(amp*other,-1,mark)
                            else:
                                assert L % mark != 0
                        for shift in (0,1):
                            n = (-Xi)%L+L*shift
                            assert gcd(n,c)==1 and (kap*n+A)%c==0
                            m = (kap*n+A)//c
                            assert c*m != A
                            for mark, amp, j, sg in ((s,a,js,1),(t,b,jt,-1)):
                                if I % mark == 0:
                                    divided += 1
                                elif M % mark:
                                    det = amp*n+sg*c*ER*IR*delta*j
                                    assert det % mark == 0 and det != 0
                                    assert j or n % mark == 0
                                    undivided_unprojected += 1
                                else:
                                    assert (amp*m+sg*R*j) % mark == 0
                                    undivided_projected += 1
                            phases += 1
    return phases, divided, undivided_unprojected, undivided_projected


if __name__ == "__main__":
    n, m = check_frame_and_I()
    print(f"{n} exact correlated corners: {', '.join(f'{float(x):.6f}' for x in m)}")
    print(check_finite_zero(), "exact finite-zero corrections")
    print("phase, divided, unprojected, projected records:", *check_moduli_and_carriers())
