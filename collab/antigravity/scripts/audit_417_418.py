r"""Independent exact-rational and adversarial numerical stress-test suite for
Codex 417 (A Marked Prime in Any Short Product) and 418 (Direct Choices and Divisor Windows).

Standalone (Python 3.10+ stdlib only; does NOT import any script from goldbach-minor-arcs-2bd).
Checks:
1. 417 §2 (3): Exact complete-period averages (true*true, true*center, center*true, center*center)
   and totient identities phi(lt1)phi(lt2)=phi(j)phi(L), z_l*phi(L/a_l)=phi(L),
   including adversarial non-squarefree cases with (l,A)>1, (l,t1t2)>1, (t1,t2)>1.
2. 417 §3: Mixed-term totient expansion and reciprocity phase identity (including (t', U1) > 1).
3. 417 §4: Inversion m0 = A(1 + l*delta*g*r1*i)/c0 integrality, both congruences, and exact
   phase identity mod 1, including cross-coprimality failures (c0, r2) > 1 and (d0*s, r1) > 1.
4. 417 §5: Exact-Fraction vertex enumeration of the full 3D polytope (q, f, sigma) of 417(2),
   verifying EVERY continuous algebra bound in lines 160-169 and the §1 counterexample.
5. 418 §2-4: Exact-Fraction vertex checks of 418(4) and 418(6), plus exhaustive verification
   of mu(e) + beta_lambda(e) = 0 for P+(e) > e/a and divisor-window coverage for P+(e) <= e/a.
"""
from fractions import Fraction as F
from math import gcd, isqrt
import itertools


def euler_phi(n):
    res = n
    x = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            while x % p == 0:
                x //= p
            res = res // p * (p - 1)
        p += 1
    if x > 1:
        res = res // x * (x - 1)
    return res


def mobius(n):
    if n == 1:
        return 1
    x = n
    cnt = 0
    p = 2
    while p * p <= x:
        if x % p == 0:
            x //= p
            if x % p == 0:
                return 0
            cnt += 1
        p += 1
    if x > 1:
        cnt += 1
    return -1 if cnt % 2 else 1


def divisors(n):
    ds = []
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            ds.append(d)
            if d * d != n:
                ds.append(n // d)
    return sorted(ds)


def test_417_complete_periods():
    """Exact brute-force check of 417 §2 (3) over m mod L and unit b0 mod l."""
    cases = 0
    adv_lA = 0
    adv_lt = 0
    for A in (12, 30, 36, 42):
        for l in (4, 6, 9, 10, 12, 15, 20, 25, 35):
            a_l = gcd(l, A)
            z_l = euler_phi(l) // euler_phi(l // a_l)
            for t1 in (1, 5, 7, 11, 25):
                if gcd(t1, A) != 1:
                    continue
                for t2 in (1, 5, 7, 25):
                    if gcd(t2, A) != 1:
                        continue
                    delta = gcd(t1, t2)
                    j = l * delta
                    L = l * (t1 * t2 // delta)
                    # Check both totient identities in 417 §2
                    assert euler_phi(l * t1) * euler_phi(l * t2) == euler_phi(j) * euler_phi(L)
                    assert z_l * euler_phi(L // a_l) == euler_phi(L)
                    if a_l > 1:
                        adv_lA += 1
                    if gcd(l, t1 * t2) > 1:
                        adv_lt += 1

                    # Pick one pair (U1, U2) with (U1, lt1)=1, (U2, lt2)=1 (both congruent and incongruent mod j)
                    u1 = next(u for u in range(1, L + 1) if gcd(u, l * t1) == 1)
                    u2_same = next(u for u in range(u1, u1 + 5 * j + 1, j) if gcd(u, l * t2) == 1)
                    u2_diff = next((u for u in range(1, L + 1) if gcd(u, l * t2) == 1 and (u - u1) % j != 0), None)

                    units_l = [b0 for b0 in range(1, l + 1) if gcd(b0, l) == 1]
                    for u2 in ([u2_same, u2_diff] if u2_diff is not None else [u2_same]):
                        tt = tc = ct = cc = 0
                        for m in range(L):
                            for b0 in units_l:
                                if (b0 * m - A) % l != 0:
                                    continue
                                t1_ok = (u1 - b0) % l == 0 and (A - m * u1) % (l * t1) == 0
                                t2_ok = (u2 - b0) % l == 0 and (A - m * u2) % (l * t2) == 0
                                c1_ok = gcd(m, t1) == 1
                                c2_ok = gcd(m, t2) == 1
                                if t1_ok and t2_ok:
                                    tt += 1
                                if t1_ok and c2_ok:
                                    tc += 1
                                if c1_ok and t2_ok:
                                    ct += 1
                                if c1_ok and c2_ok:
                                    cc += 1
                        assert F(tt, L) == (F(1, L) if (u1 - u2) % j == 0 else F(0))
                        assert F(tc, L * euler_phi(l * t2)) == F(1, L * euler_phi(j))
                        assert F(ct, L * euler_phi(l * t1)) == F(1, L * euler_phi(j))
                        assert F(cc, L * euler_phi(l * t1) * euler_phi(l * t2)) == F(1, L * euler_phi(j))
                        cases += 1
    return cases, adv_lA, adv_lt


def test_417_mixed_and_inversion():
    """Verify 417 §3 totient expansion + reciprocity and §4 inversion phase identity."""
    # 1. Totient expansion on non-squarefree pairs
    tot_checks = 0
    for l in range(1, 61):
        for t2 in range(1, 31):
            lhs = F(l * t2, euler_phi(l * t2))
            rhs = F(t2, euler_phi(t2)) * sum(
                F(1, euler_phi(d)) for d in divisors(l) if gcd(d, t2) == 1 and mobius(d) != 0
            )
            assert lhs == rhs
            tot_checks += 1

    # 2. Mixed-term reciprocity (including (t', U1) > 1!)
    recip_checks = 0
    for A in (14, 30):
        for U1 in (15, 35, 77):
            if gcd(U1, A) != 1:
                continue
            for tp in (1, 3, 5, 7, 11):
                if gcd(tp, A) != 1:
                    continue
                for l in (2, 4, 6, 9, 12):
                    for t1 in (1, 13, 17):
                        lt1 = l * t1
                        M1 = U1 * tp
                        if gcd(M1, lt1) != 1 or gcd(t1, A) != 1:
                            continue
                        inv_M1 = pow(M1, -1, lt1)
                        inv_lt1 = pow(lt1, -1, M1)
                        for a in (-3, 1, 5):
                            lhs = F(a * A * inv_M1, lt1)
                            rhs = F(A * a, M1 * lt1) - F(A * a * inv_lt1, M1)
                            diff = lhs - rhs
                            assert diff.denominator == 1, f"Reciprocity failed: {diff}"
                            recip_checks += 1

    # 3. 417 §4 inversion m0 = A(1 + l*delta*g*r1*i)/c0 (including (c0,r2)>1 and (d0*s,r1)>1!)
    inv_checks = 0
    cross_gcd_hits = 0
    for A in (20, 42):
        for c0, d0, s in ((55, 7, 5), (77, 1, 13), (91, 11, 5), (143, 13, 7)):
            if gcd(c0, d0 * s) != 1 or gcd(c0 * d0 * s, A) != 1 or c0 <= d0 * s:
                continue
            diff = c0 - d0 * s
            for l in divisors(diff):
                for delta in divisors(diff // l):
                    if gcd(delta, A) != 1:
                        continue
                    g = diff // (l * delta)
                    if gcd(c0 * d0 * s, l * delta) != 1:
                        continue
                    for r1 in (1, 5, 7, 11, 13):
                        for r2 in (1, 5, 7, 11, 13):
                            if gcd(r1, r2) != 1 or gcd(r1 * r2, A) != 1:
                                continue
                            c = c0 * r2
                            d = d0 * r1
                            if gcd(c, d * s) != 1:
                                continue
                            if gcd(c0, r2) > 1 or gcd(d0 * s, r1) > 1:
                                cross_gcd_hits += 1
                            i_inv = pow(d * s, -1, c)
                            num = A * (1 + l * delta * g * r1 * i_inv)
                            assert num % c0 == 0
                            m0 = num // c0
                            assert (m0 * c0 - A) % (l * delta * r1) == 0
                            assert (m0 * d0 * s - A) % (l * delta * r2) == 0
                            L = l * delta * r1 * r2
                            for a in (-2, 1, 7):
                                phase_diff = F(a * m0, L) - (F(A * a, c0 * L) + F(A * g * a * i_inv, c))
                                assert phase_diff.denominator == 1
                                inv_checks += 1
    assert cross_gcd_hits > 0
    return tot_checks, recip_checks, inv_checks, cross_gcd_hits


def solve_3x3(A, b):
    """Exact Fraction 3x3 linear solver; returns None if singular."""
    M = [[F(A[i][j]) for j in range(3)] + [F(b[i])] for i in range(3)]
    for col in range(3):
        piv = None
        for r in range(col, 3):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for j in range(col, 4):
            M[col][j] /= pv
        for r in range(3):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                for j in range(col, 4):
                    M[r][j] -= fac * M[col][j]
    return (M[0][3], M[1][3], M[2][3])


def enum_vertices_3d(ineqs):
    """Enumerate all vertices of {x in Q^3 : a*q + b*f + c*s <= rhs}."""
    verts = []
    for i, j, k in itertools.combinations(range(len(ineqs)), 3):
        a1, b1, c1, r1 = ineqs[i]
        a2, b2, c2, r2 = ineqs[j]
        a3, b3, c3, r3 = ineqs[k]
        sol = solve_3x3([[a1, b1, c1], [a2, b2, c2], [a3, b3, c3]], [r1, r2, r3])
        if sol is None:
            continue
        q, f, s = sol
        if all(a * q + b * f + c * s <= r for a, b, c, r in ineqs):
            if sol not in verts:
                verts.append(sol)
    return verts


def test_417_polytope_exact():
    """Exact-Fraction vertex audit of ALL continuous algebra assertions in 417 §1 and §5."""
    # Inequalities a*q + b*f + c*sigma <= rhs for 417(2):
    # h = 2q + f - 1
    # 1. q >= .529
    # 2. q <= .6015
    # 3. f >= .00015
    # 4. 2f + h - sigma <= -.0002  <=>  2q + 3f - sigma <= .9998
    # 5. q + 1.25f + .5*sigma <= .7498
    # 6. q + f + 1.5*sigma <= .9998
    # 7. q + f + 1.5*sigma + (10*sigma - 27*(2q+f-1))/134 <= .9998
    #    <=> (134-54)q + (134-27)f + (201+10)sigma <= 134*.9998 - 27
    #    <=> 80q + 107f + 211sigma <= 134*.9998 - 27
    # 8. q + f + 1.5*sigma + (20*sigma - 67*(2q+f-1))/134 <= .9998
    #    <=> 0*q + 67f + 221sigma <= 134*.9998 - 67
    # 9. sigma >= .1336 (minimum prime slot; note 417 §5 doesn't even need sigma >= .1336!)
    base_ineqs = [
        (-1, 0, 0, F("-0.529")),
        (1, 0, 0, F("0.6015")),
        (0, -1, 0, F("-0.00015")),
        (2, 3, -1, F("0.9998")),
        (1, F(5, 4), F(1, 2), F("0.7498")),
        (1, 1, F(3, 2), F("0.9998")),
        (80, 107, 211, F(134) * F("0.9998") - 27),
        (0, 67, 221, F(134) * F("0.9998") - 67),
    ]
    verts = enum_vertices_3d(base_ineqs)
    assert len(verts) > 0

    max_f = max(f for q, f, s in verts)
    max_qf = max(q + f for q, f, s in verts)
    min_h = min(2 * q + f - 1 for q, f, s in verts)
    max_h_minus_s = max(2 * q + f - 1 - s for q, f, s in verts)
    max_s = max(s for q, f, s in verts)
    max_2h_q = max(2 * (2 * q + f - 1) - q for q, f, s in verts)
    max_same_p = max(3 * q + F(13, 4) * f - F(7, 4) - s / 2 for q, f, s in verts)
    max_Ep_b1 = max(q + F(5, 4) * f + s / 2 - F(3, 4) + (10 * s - 27 * (2 * q + f - 1)) / 134 for q, f, s in verts)
    max_Ep_b2 = max(q + F(5, 4) * f + s / 2 - F(3, 4) + (20 * s - 67 * (2 * q + f - 1)) / 134 for q, f, s in verts)

    def eq4(q, f, s):
        h = 2 * q + f - 1
        return q + f + F(3, 2) * s - 1 + max(F(0), F(1, 4) + f / 4 - s) + max(F(0), (10 * s - 27 * h) / 134, (20 * s - 67 * h) / 134)

    max_eq4 = max(eq4(q, f, s) for q, f, s in verts)

    assert max_f < F("0.070"), float(max_f)
    assert max_qf < F("0.61849"), float(max_qf)
    assert min_h >= F("0.05815"), float(min_h)
    assert max_h_minus_s < 0, float(max_h_minus_s)
    assert max_s < F("0.314"), float(max_s)
    assert max_2h_q < F("-0.1615"), float(max_2h_q)
    assert max_same_p < F("-0.0173"), float(max_same_p)
    assert max_Ep_b1 < F("-0.0059"), float(max_Ep_b1)
    assert max_Ep_b2 < F("-0.024"), float(max_Ep_b2)
    assert max_eq4 <= F("-0.0002"), float(max_eq4)

    # Subcase q <= .5625
    verts_5625 = enum_vertices_3d(base_ineqs + [(1, 0, 0, F("0.5625"))])
    max_qf_5625 = max(q + f for q, f, s in verts_5625)
    assert max_qf_5625 < F("0.60785"), float(max_qf_5625)

    # Subcase sigma <= .279 (dropping lines 7 and 8!)
    ineqs_279 = base_ineqs[:6] + [(0, 0, 1, F("0.279"))]
    verts_279 = enum_vertices_3d(ineqs_279)
    max_E_b1_279 = max(q + f + F(3, 2) * s - 1 + (10 * s - 27 * (2 * q + f - 1)) / 134 for q, f, s in verts_279)
    max_E_b2_279 = max(q + f + F(3, 2) * s - 1 + (20 * s - 67 * (2 * q + f - 1)) / 134 for q, f, s in verts_279)
    assert max_E_b1_279 < F("-0.0016"), float(max_E_b1_279)
    assert max_E_b2_279 < F("-0.0137"), float(max_E_b2_279)

    # Counterexample in 417 §1 line 34: sigma=.31, q=.529, f=.001
    qc, fc, sc = F("0.529"), F("0.001"), F("0.31")
    hc = 2 * qc + fc - 1
    assert 2 * fc + hc - sc <= F("-0.0002")
    assert qc + F(5, 4) * fc + sc / 2 <= F("0.7498")
    assert qc + fc + F(3, 2) * sc <= F("0.9998")
    assert qc + fc + F(3, 2) * sc + (20 * sc - 67 * hc) / 134 > 1

    return (
        len(verts),
        round(float(max_f), 6),
        round(float(max_qf), 6),
        round(float(max_s), 6),
        round(float(max_eq4), 6),
        round(float(max_E_b1_279), 6),
    )


def test_418_identities():
    """Exhaustive check of 418 §4 mu(e) + beta_lambda(e) = 0 and divisor-window coverage."""
    # Precompute (mu * mu)(n) for n <= 4000
    NMAX = 4000
    mu = [0] + [mobius(n) for n in range(1, NMAX + 1)]
    mumu = [0] * (NMAX + 1)
    for d in range(1, NMAX + 1):
        md = mu[d]
        if md == 0:
            continue
        for k in range(1, NMAX // d + 1):
            mk = mu[k]
            if mk != 0:
                mumu[d * k] += md * mk

    zero_checks = 0
    window_checks = 0
    for e in range(27, NMAX + 1):
        # Prime factorization with multiplicity in non-decreasing order
        pf = []
        x = e
        p = 2
        while p * p <= x:
            while x % p == 0:
                pf.append(p)
                x //= p
            p += 1
        if x > 1:
            pf.append(x)
        pmax = pf[-1]
        # Test a = floor(e^{1/3}) and a = max(2, floor(e^{1/3}) // 2)
        a_cube = 1
        while (a_cube + 1) ** 3 <= e:
            a_cube += 1
        for a in (a_cube, max(2, a_cube // 2)):
            if a ** 3 > e:
                continue
            if pmax * a > e:
                # 418 §4 claim: mu(e) + sum_{j|e, j<=a} (mu*mu)(j) == 0 (even if e is NOT squarefree!)
                beta = sum(mumu[d] for d in divisors(e) if d <= a)
                assert mu[e] + beta == 0, f"Failed for e={e}, a={a}: mu={mu[e]}, beta={beta}"
                zero_checks += 1
            else:
                # 418 §4 claim: explicit divisor d with min(d, e/d) in [a, sqrt(e)]
                if pmax >= a:
                    d = pmax
                else:
                    d = 1
                    for pr in pf:
                        d *= pr
                        if d >= a:
                            break
                m_d = min(d, e // d)
                assert m_d >= a and m_d * m_d <= e, f"Window fail: e={e}, a={a}, d={d}"
                window_checks += 1
    return zero_checks, window_checks


if __name__ == "__main__":
    print("417 §2 complete periods:", test_417_complete_periods())
    print("417 §3-4 mixed & inversion:", test_417_mixed_and_inversion())
    print("417 §5 polytope vertices:", test_417_polytope_exact())
    print("418 §4 mu+beta & windows:", test_418_identities())
    print("ALL 417-418 AUDIT STRESS TESTS PASSED")
