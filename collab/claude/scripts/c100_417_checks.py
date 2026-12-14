# c100: independent checks of astra 417 (marked prime in any short product).
# (A) the complete-period averages (3), including (l, A) > 1 and non-squarefree moduli;
# (B) the inverse solution and phase of section 4;
# (C) the exponent algebra of section 5 over the polytope cut out by (2), by exact vertex enumeration.
import random
from fractions import Fraction as Fr
from itertools import combinations
from math import gcd


def md(a, b):
    return divmod(a, b)[1]


def phi(n):
    r, m, p = n, n, 2
    while p * p <= m:
        if md(m, p) == 0:
            while md(m, p) == 0:
                m //= p
            r -= r // p
        p += 1
    if m > 1:
        r -= r // m
    return r


def lcm(a, b):
    return a // gcd(a, b) * b


# ---------- (A) ----------
def check_A(trials, seed):
    rng = random.Random(seed)
    worst, nontriv, tested, nonsqf = Fr(0), 0, 0, 0
    for _ in range(trials):
        l = rng.randrange(1, 13)
        A = rng.randrange(2, 400)
        if rng.random() < 0.5 and l > 1:
            A = l * rng.randrange(1, 40)
        t1 = rng.randrange(1, 10)
        t2 = rng.randrange(1, 10)
        if gcd(t1 * t2, A) != 1:
            continue
        U1 = rng.randrange(1, 300)
        U2 = rng.randrange(1, 300)
        if gcd(U1, l * t1) != 1 or gcd(U2, l * t2) != 1:
            continue
        delta = gcd(t1, t2)
        j = l * delta
        Lc = l * lcm(t1, t2)
        units = [b for b in range(l) if gcd(b, l) == 1] if l > 1 else [0]
        terms = {'TT': Fr(0), 'TC': Fr(0), 'CT': Fr(0), 'CC': Fr(0)}
        for m in range(Lc):
            for b0 in units:
                if md(b0 * m - A, l) != 0:
                    continue
                tr = []
                ce = []
                for U, t in ((U1, t1), (U2, t2)):
                    tr.append(Fr(int(md(U - b0, l) == 0 and md(A - m * U, l * t) == 0)))
                    ce.append(Fr(int(gcd(m, t) == 1), phi(l * t)))
                terms['TT'] += tr[0] * tr[1]
                terms['TC'] += tr[0] * ce[1]
                terms['CT'] += ce[0] * tr[1]
                terms['CC'] += ce[0] * ce[1]
        for k in terms:
            terms[k] /= Lc
        want_TT = Fr(int(md(U1 - U2, j) == 0), Lc)
        want_C = Fr(1, Lc * phi(j))
        a_l = gcd(l, A)
        # 417: the double centre has z_l = phi(l)/phi(l/a_l) labels on (m, Lc) = a_l, hence again 1/(Lc phi(j))
        errs = [abs(terms['TT'] - want_TT), abs(terms['TC'] - want_C), abs(terms['CT'] - want_C)]
        cc_ok = terms['CC'] == want_C
        tested += 1
        if a_l > 1:
            nontriv += 1
        if any(md(x, 4) == 0 or md(x, 9) == 0 for x in (l * t1, l * t2)):
            nonsqf += 1
        worst = max([worst] + errs)
        if not cc_ok:
            print('CC differs', A, l, t1, t2, U1, U2, terms['CC'], want_C)
            return False
        if max(errs) != 0:
            print('mismatch', A, l, t1, t2, U1, U2, terms, want_TT, want_C)
            return False
    print('(A) identity (3): all exact in', tested, 'cases; (l,A)>1:', nontriv, '; non-squarefree lt_i:', nonsqf)
    return True


# ---------- (B) ----------
def check_B(trials, seed):
    rng = random.Random(seed)
    done = 0
    while done < trials:
        l = rng.randrange(1, 15)
        delta = rng.randrange(1, 6)
        g = rng.randrange(1, 8)
        r1 = rng.randrange(1, 8)
        r2 = rng.randrange(1, 8)
        d0 = rng.randrange(1, 6)
        s = rng.randrange(2, 40)
        A = rng.randrange(2, 10 ** 6)
        c0 = d0 * s + l * delta * g
        c, d = c0 * r2, d0 * r1
        if gcd(r1, r2) != 1 or gcd(c, d * s) != 1 or gcd(A, l * delta * r1 * r2 * c0) != 1:
            continue
        i = pow(d * s, -1, c)
        num = A * (1 + l * delta * g * r1 * i)
        assert md(num, c0) == 0
        m0 = num // c0
        t1, t2 = delta * r1, delta * r2
        assert md(A - m0 * c0, l * t1) == 0
        assert md(m0 * d0 * s - A, l * t2) == 0
        Lc = l * delta * r1 * r2
        assert Lc == l * lcm(t1, t2)
        for a in range(1, 6):
            lhs = Fr(a * m0, Lc)
            rhs = Fr(A * a, c0 * Lc) + Fr(md(A * g * a * i, c), c)
            assert md(lhs - rhs, 1) == 0
        done += 1
    print('(B) section 4 solution and phase:', done, 'random cases exact')


# ---------- (C) ----------
def lin(cq, cf, cs, c0):
    return (Fr(cq), Fr(cf), Fr(cs), Fr(c0))


def h_(): return lin(2, 1, 0, -1)


def add(*ps):
    return tuple(sum(p[k] for p in ps) for k in range(4))


def sc(k, p):
    return tuple(Fr(k) * v for v in p)


E = lin(1, 1, Fr(3, 2), -1)
Ep = lin(1, Fr(5, 4), Fr(1, 2), Fr(-3, 4))
AA = sc(Fr(1, 134), add(lin(0, 0, 10, 0), sc(-27, h_())))
BB = sc(Fr(1, 134), add(lin(0, 0, 20, 0), sc(-67, h_())))
m2 = Fr(-2, 10000)


def le(p, bound):
    # p . (q,f,s,1) <= bound  ->  (a,b,c,rhs)
    return (p[0], p[1], p[2], Fr(bound) - p[3])


def constraints(extra=()):
    cs = [
        (Fr(-1), Fr(0), Fr(0), Fr(-529, 1000)),
        (Fr(1), Fr(0), Fr(0), Fr(6015, 10000)),
        (Fr(0), Fr(-1), Fr(0), Fr(-15, 100000)),
        (Fr(0), Fr(0), Fr(-1), Fr(-1336, 10000)),
        le(add(lin(0, 2, -1, 0), h_()), m2),
        le(Ep, m2),
        le(E, m2),
        le(add(E, AA), m2),
        le(add(E, BB), m2),
    ]
    return cs + list(extra)


def vertices(cs):
    vs = []
    for tri in combinations(cs, 3):
        M = [[r[0], r[1], r[2]] for r in tri]
        b = [r[3] for r in tri]
        det = (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
               - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
               + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))
        if det == 0:
            continue
        sol = []
        for k in range(3):
            Mk = [row[:] for row in M]
            for r in range(3):
                Mk[r][k] = b[r]
            dk = (Mk[0][0] * (Mk[1][1] * Mk[2][2] - Mk[1][2] * Mk[2][1])
                  - Mk[0][1] * (Mk[1][0] * Mk[2][2] - Mk[1][2] * Mk[2][0])
                  + Mk[0][2] * (Mk[1][0] * Mk[2][1] - Mk[1][1] * Mk[2][0]))
            sol.append(dk / det)
        if all(r[0] * sol[0] + r[1] * sol[1] + r[2] * sol[2] <= r[3] for r in cs):
            vs.append(tuple(sol))
    return vs


def ev(p, v):
    return p[0] * v[0] + p[1] * v[1] + p[2] * v[2] + p[3]


def check_C():
    vs = vertices(constraints())
    print('(C) polytope of (2): vertices', len(vs))
    rows = [
        ('max f  (claim < .070)', lin(0, 1, 0, 0)),
        ('max q+f  (claim < .61849)', lin(1, 1, 0, 0)),
        ('min h  (claim >= .05815)', sc(-1, h_())),
        ('max h - sigma  (claim < 0)', add(h_(), lin(0, 0, -1, 0))),
        ('max sigma  (claim < .314)', lin(0, 0, 1, 0)),
        ('max 2h - q  (claim < -.1615)', add(sc(2, h_()), lin(-1, 0, 0, 0))),
        ('max 3q+3.25f-1.75-s/2  (claim < -.0173)', lin(3, Fr(13, 4), Fr(-1, 2), Fr(-7, 4))),
        ('max 1.5(q+f)-1  (mixed term)', lin(Fr(3, 2), Fr(3, 2), 0, -1)),
        ('max E′ + a  (claim < -.0059)', add(Ep, AA)),
        ('max E′ + b  (claim < -.024)', add(Ep, BB)),
        ('max of (4) = max(E,E′) + max(0,a,b)  (claim <= -.0002)', None),
    ]
    for name, p in rows:
        if p is None:
            val = max(max(ev(E, v), ev(Ep, v)) + max(0, ev(AA, v), ev(BB, v)) for v in vs)
        else:
            val = max(ev(p, v) for v in vs)
            if name.startswith('min'):
                val = -val
        print('   ', name, '=', format(float(val), '.6f'))
    # restricted cases
    vq = vertices(constraints([(Fr(1), Fr(0), Fr(0), Fr(5625, 10000))]))
    print('    with q <= .5625: max q+f =', format(float(max(v[0] + v[1] for v in vq)), '.6f'), '(claim < .60785)')
    # sigma <= .279: drop the a, b rows of the last line and check E + a, E + b
    cs = constraints()[:7] + [(Fr(0), Fr(0), Fr(1), Fr(279, 1000))]
    vr = vertices(cs)
    print('    sigma <= .279 without the a, b rows: max E+a =', format(float(max(ev(add(E, AA), v) for v in vr)), '.6f'),
          '(claim < -.0016); max E+b =', format(float(max(ev(add(E, BB), v) for v in vr)), '.6f'), '(claim < -.0137)')


if __name__ == '__main__':
    check_A(8000, 417)
    check_B(400, 4170)
    check_C()
