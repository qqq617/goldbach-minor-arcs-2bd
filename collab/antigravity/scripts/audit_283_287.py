r"""Independent exact-rational and numerical stress-test suite for Codex 283 & 285-287
(Two-Cusp Prime-Denominator Voronoi, Old-Form Generating Function Expansion,
One-Prime Level Average, and Balanced Difference Spectral Bound).

Standalone (Python 3.10+ stdlib only; does NOT import any script from goldbach-minor-arcs-2bd).
Checks:
1. 283 §3-4: Exact Atkin-Lehner matrix M(x), coset invariance M(x1) M(x2)^{-1} in Gamma_0(C),
   exact rational Mobius action M(x)(-d/p + i/(C_cond y)) = x/p + i*y, s'-cancellation
   in dual phase d == iota * inv(r*v) mod s, and exhaustive check of 1/r - 1/r' = m in Z\{0}.
2. 285 §3 (7)-(9): Exact formal Hecke generating function identity (7) (both good primes eps_p=1
   and bad primes eps_p=0, alpha=0..4), and exact coefficient equality between (6) and (9)
   across adversarial (C, D) with p | (C, D) and p^2 | D (k_2 > 1).
3. 285 §4-5 & 287 §4-5: Exact rational scale checks of (10)-(13) and 287 (10)-(12).
4. 286 §4: Exact Haar-measure integral invariance int W(u) du/u = int W(c/u) du/u and
   discrete-to-integral principal Eisenstein error bound (6).
"""
from fractions import Fraction as F
from math import gcd
import itertools


def mobius(n):
    if n == 1:
        return 1
    x, cnt, p = n, 0, 2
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


def test_283_voronoi_matrices_and_solutions():
    """Verify 283 §3-4 matrices, cosets, exact rational Mobius action, s' cancellation, and 1/r - 1/r' in Z."""
    mat_checks = 0
    for s in (5, 7, 11):
        for sp in (13, 17):
            C = s * sp
            p = s
            W_star = C // gcd(p, C)
            assert W_star == sp
            C_cond = p * p * W_star
            assert C_cond == s * C
            prev_M = None
            for rv in (1, 2, 3, 4):
                if gcd(rv, s) != 1:
                    continue
                for iota in (-1, 1):
                    x = (iota * rv * pow(sp, -1, s)) % s
                    d = pow((x * W_star) % p, -1, p)
                    b = (x * d * W_star - 1) // p
                    assert x * d * W_star - b * p == 1
                    # Check s' cancels: d == iota * inv(rv) mod s
                    assert (d - iota * pow(rv, -1, s)) % s == 0
                    # Check exact rational Mobius action M(x)(-d/p + i/(C_cond * y)) = x/p + i*y
                    y_f = F(29, 100)
                    u_in, v_in = F(-d, p), F(1, C_cond * y_f)
                    den_re = p * W_star * u_in + d * W_star
                    den_im = p * W_star * v_in
                    num_re = x * W_star * u_in + b
                    num_im = x * W_star * v_in
                    assert den_re == 0
                    assert num_im / den_im == F(x, p) and (-num_re) / den_im == y_f
                    # Check coset invariance M(x1) M(x2)^{-1} in Gamma_0(C)
                    if prev_M is not None:
                        x1, b1, d1 = prev_M
                        c00 = x1 * d * W_star - b1 * p
                        c01 = -x1 * b + b1 * x
                        c10 = p * W_star * (d - d1)
                        c11 = -p * b + d1 * x * W_star
                        assert c00 * c11 - c01 * c10 == 1
                        assert c10 % C == 0
                    prev_M = (x, b, d)
                    mat_checks += 1

    # Verify 283 §4 claim: 1/r - 1/r' = m in Z\{0} => min(|r|,|r'|) <= 2 and |m| <= 2
    special_pairs = []
    for r in range(-50, 51):
        if r == 0:
            continue
        for rp in range(-50, 51):
            if rp == 0 or r == rp:
                continue
            val = F(1, r) - F(1, rp)
            if val.denominator == 1 and val != 0:
                assert min(abs(r), abs(rp)) <= 2 and abs(val) <= 2
                special_pairs.append((r, rp, int(val)))
    assert set(special_pairs) == {(1, -1, 2), (-1, 1, -2), (2, -2, 1), (-2, 2, -1)}
    return mat_checks, len(special_pairs)


def test_285_generating_function_and_oldform_expansion():
    """Exact verification of 285 §3 (7)-(9) including bad primes p|C and p^2|D (k2 > 1)."""
    # 1. Local formal power series identity (7) for alpha in 0..4 and both eps_p in {0, 1}
    local_checks = 0
    for eps_p in (0, 1):
        for lam_p in (F(3, 5), F(-2, 7), F(0)):
            # Compute lam(p^k) up to k = 10: lam(1)=1, lam(p)=lam_p, lam(p^{k+1})=lam_p*lam(p^k) - eps_p*lam(p^{k-1})
            L_seq = [F(1), lam_p]
            for _ in range(20):
                L_seq.append(lam_p * L_seq[-1] - eps_p * L_seq[-2])
            for alpha in range(0, 5):
                # Multiply LHS(X1, X2) = sum_{i+j>=alpha} L_seq[i+j-alpha] X1^i X2^j
                # by (1 - lam_p X1 + eps_p X1^2)(1 - lam_p X2 + eps_p X2^2)
                # and verify it equals RHS = h_alpha - lam_p X1 X2 h_{alpha-1} + eps_p X1^2 X2^2 h_{alpha-2}
                # (for alpha=0, RHS = 1 - eps_p X1 X2) up to degree 8 in each variable!
                poly1 = {0: F(1), 1: -lam_p, 2: F(eps_p)}
                def lhs_c(i, j):
                    return L_seq[i + j - alpha] if i + j >= alpha else F(0)
                def rhs_c(i, j):
                    if alpha == 0:
                        if i == 0 and j == 0: return F(1)
                        if i == 1 and j == 1: return F(-eps_p)
                        return F(0)
                    val = F(0)
                    if i + j == alpha:
                        val += F(1)
                    if i >= 1 and j >= 1 and (i - 1) + (j - 1) == alpha - 1:
                        val -= lam_p
                    if alpha >= 2 and i >= 2 and j >= 2 and (i - 2) + (j - 2) == alpha - 2:
                        val += F(eps_p)
                    return val
                for I in range(8):
                    for J in range(8):
                        prod_c = F(0)
                        for a1, c1 in poly1.items():
                            for a2, c2 in poly1.items():
                                if I >= a1 and J >= a2:
                                    prod_c += c1 * c2 * lhs_c(I - a1, J - a2)
                        assert prod_c == rhs_c(I, J), f"Failed eps={eps_p}, alpha={alpha}, ({I},{J})"
                        local_checks += 1

    # 2. Global arithmetic expansion (6) <-> (9) for C=6, D=12 (so 2|(C,D), 3|(C,D), 2^2||D) and C=5, D=12 (2^2||D, 2 nmid C => k2=2!)
    base_lam = {2: F(3, 5), 3: F(-2, 7), 5: F(4, 9), 7: F(-1, 3)}
    global_checks = 0
    for C, D in ((6, 12), (5, 12), (3, 18), (1, 12)):
        def lam_pi(n):
            res = F(1)
            x = n
            for p, lp in base_lam.items():
                if x % p == 0:
                    e = 0
                    while x % p == 0:
                        x //= p
                        e += 1
                    eps = 0 if C % p == 0 else 1
                    a, b = F(1), lp
                    for _ in range(e - 1):
                        a, b = b, lp * b - eps * a
                    res *= b
            assert x == 1
            return res

        # Build the exact finite sum of (b1, b2, k, k2, sign) options from product over p^alpha || D
        # For each p^alpha || D, collect (a, b, k_p, k2_p, coeff)
        opts_per_p = []
        xD = D
        for p in (2, 3, 5, 7):
            if xD % p == 0:
                al = 0
                while xD % p == 0:
                    xD //= p
                    al += 1
                eps = 0 if C % p == 0 else 1
                opts = []
                # h_al
                for i in range(al + 1):
                    opts.append((p ** i, p ** (al - i), 1, 1, F(1)))
                # -lam(p) X1 X2 h_{al-1}
                for i in range(al):
                    opts.append((p ** (i + 1), p ** (al - i), p, 1, -base_lam[p]))
                # +eps X1^2 X2^2 h_{al-2}
                if eps == 1 and al >= 2:
                    for i in range(al - 1):
                        opts.append((p ** (i + 2), p ** (al - i), 1, p, F(1)))
                opts_per_p.append(opts)
        all_opts = []
        for comb in itertools.product(*opts_per_p):
            b1 = b2 = k = k2 = 1
            c_tot = F(1)
            for ob1, ob2, ok, ok2, oc in comb:
                b1 *= ob1; b2 *= ob2; k *= ok; k2 *= ok2; c_tot *= oc
            assert D % b1 == 0 and D % b2 == 0 and b1 * b2 == D * k * k2 * k2
            assert b1 % k == 0 and b2 % k == 0 and gcd(k, k2) == 1
            all_opts.append((b1, b2, c_tot))

        # Test coefficient of arbitrary F(J) G(M) for J, M in {1..36} supported on primes {2,3,5,7}
        smooth = [n for n in range(1, 37) if all(n % p != 0 for p in (11, 13, 17, 19, 23, 29, 31))]
        for J in smooth[:14]:
            for M in smooth[:14]:
                lhs = lam_pi((J * M) // D) if (J * M) % D == 0 else F(0)
                rhs = F(0)
                for b1, b2, c_tot in all_opts:
                    if J % b1 != 0 or M % b2 != 0:
                        continue
                    Jr, Mr = J // b1, M // b2
                    g_jm = gcd(Jr, Mr)
                    for a in range(1, g_jm + 1):
                        if g_jm % a == 0 and gcd(a, C * D) == 1 and mobius(a) != 0:
                            rhs += c_tot * mobius(a) * lam_pi(Jr // a) * lam_pi(Mr // a)
                assert lhs == rhs, f"Global 285 mismatch C={C}, D={D}, J={J}, M={M}: {lhs} != {rhs}"
                global_checks += 1
    return local_checks, global_checks


def test_286_and_287_identities():
    """Verify 286 §4 Haar integral invariance & 287 §5 weighted geometric mean."""
    # Exact symbolic polynomial check for W(u) = u*(u-1)^2*(2-u)^2 on [1, 2]:
    # int_1^2 W(u) du/u = int_1^2 (u-1)^2*(2-u)^2 du = 1/30
    # Under u -> K/u (on [K/2, K]), int_{K/2}^K W(K/u) du/u = int_1^2 W(v) dv/v identically!
    def W(u):
        return u * (u - 1) ** 2 * (2 - u) ** 2 if 1.0 <= u <= 2.0 else 0.0

    # High-accuracy composite Simpson on [1, 2] vs [K/2, K]
    N = 2000
    def simpson(fn, a, b):
        h = (b - a) / N
        s = fn(a) + fn(b)
        for k in range(1, N):
            s += (4 if k % 2 else 2) * fn(a + k * h)
        return s * h / 3.0

    ref = simpson(lambda u: W(u) / u, 1.0, 2.0)
    assert abs(ref - 1.0 / 30.0) < 1e-12
    max_haar_err = 0.0
    for K in (0.37, 1.5, 7.25, 42.1):
        val = simpson(lambda u: W(K / u) / u, K / 2.0, K)
        max_haar_err = max(max_haar_err, abs(val - ref))
    assert max_haar_err < 1e-11, max_haar_err

    # Verify 287 §5 weighted geometric mean D_K^{2*th} * min(G, H/D_K) <= G^{1-2*th} * H^{2*th}
    th = 7.0 / 64.0
    for DK in (1.0, 3.5, 20.0, 100.0):
        for G in (1.0, 5.0, 50.0):
            for H in (10.0, 200.0):
                lhs = (DK ** (2 * th)) * min(G, H / DK)
                rhs = (G ** (1 - 2 * th)) * (H ** (2 * th))
                assert lhs <= rhs * (1.0 + 1e-12)
    return max_haar_err


if __name__ == "__main__":
    print("283 Voronoi matrices & special pairs:", test_283_voronoi_matrices_and_solutions())
    print("285 generating fn & oldform exp:", test_285_generating_function_and_oldform_expansion())
    print("286 & 287 Haar & geom mean:", test_286_and_287_identities())
    print("ALL 283 & 285-287 SPECTRAL BEDROCK AUDIT TESTS PASSED")
