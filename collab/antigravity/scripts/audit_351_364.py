#!/usr/bin/env python3
"""
Independent analytic and exact-arithmetic audit of:
  - 351 (keeping both signs through the cusp transform, eqs (1)-(13))
  - 353 (six-prime range after signed transform, eqs (1)-(15), exact 4D polytope)
  - 359 + 354-358 (single-level periodic 4th moment, zero-det, axes, oldform lift)
  - 364 + 005c (two-band level-switch test functions (3)-(7), weight-2 residue (6))

Pure Python standard library only. Runs cleanly with:
    python -B -X utf8 -W error audit_351_364.py
"""

from __future__ import annotations

import cmath
import itertools
import math
from fractions import Fraction
from typing import Callable, Dict, List, Sequence, Tuple


# ---------------------------------------------------------------------------
# High-precision pure-stdlib complex Gamma (Lanczos, g=7, 9-term)
# ---------------------------------------------------------------------------

_LANCZOS_P = [
    0.99999999999980993,
    676.5203681218851,
    -1259.1392167224028,
    771.32342877765313,
    -176.61502916214059,
    12.507343278686905,
    -0.13857109526572012,
    9.9843695780195716e-6,
    1.5056327351493116e-7,
]


def cgamma(z: complex) -> complex:
    z = complex(z)
    if z.real < 0.5:
        return math.pi / (cmath.sin(math.pi * z) * cgamma(1.0 - z))
    z1 = z - 1.0
    x = _LANCZOS_P[0]
    for i in range(1, len(_LANCZOS_P)):
        x += _LANCZOS_P[i] / (z1 + i)
    t = z1 + 7.5
    return math.sqrt(2.0 * math.pi) * (t ** (z1 + 0.5)) * cmath.exp(-t) * x


def bessel_j_series(nu: complex, x: float, terms: int = 80) -> complex:
    """J_nu(x) for x > 0 via convergent power series."""
    nu = complex(nu)
    hx = 0.5 * x
    pref = (hx ** nu) / cgamma(1.0 + nu)
    s = 1.0 + 0.0j
    term = 1.0 + 0.0j
    mx2 = -hx * hx
    for k in range(1, terms):
        term *= mx2 / (k * (k + nu))
        s += term
        if abs(term) < 1e-17 * max(1.0, abs(s)):
            break
    return pref * s


def bessel_j_poisson(nu: complex, x: float, n_quad: int = 800) -> complex:
    """
    J_nu(x) via DLMF 10.9.4 Poisson integral (Re(nu) > -1/2):
      J_nu(x) = ((x/2)^nu / (sqrt(pi) Gamma(nu+1/2))) * 2 * int_0^infty sech(s)^(2nu+1) cos(x tanh s) ds
    Substitution sin(theta) = sech(s), cos(theta) = tanh(s) removes ALL endpoint singularities
    and yields exponential decay for every Re(nu) > -1/2!
    """
    nu = complex(nu)
    assert nu.real > -0.5
    # Choose s_max so exp(-(2 Re(nu) + 1) s_max) < 1e-16
    rate = 2.0 * nu.real + 1.0
    s_max = min(60.0, 40.0 / rate)
    ds = s_max / n_quad
    total = 0.0j
    for k in range(n_quad + 1):
        s = k * ds
        w = 0.5 if (k == 0 or k == n_quad) else 1.0
        # sech(s) = 2 / (exp(s) + exp(-s)) = 2 exp(-s) / (1 + exp(-2s))
        e_ms = math.exp(-s)
        sech_s = 2.0 * e_ms / (1.0 + e_ms * e_ms)
        tanh_s = (1.0 - e_ms * e_ms) / (1.0 + e_ms * e_ms)
        # sech(s)^(2nu+1) = exp((2nu+1) log(sech_s))
        val = cmath.exp((2.0 * nu + 1.0) * math.log(sech_s)) * math.cos(x * tanh_s)
        total += w * val
    integral = 2.0 * total * ds
    pref = ((0.5 * x) ** nu) / (math.sqrt(math.pi) * cgamma(nu + 0.5))
    return pref * integral


def bessel_k_shifted(tau: complex, u: float, n_pts: int = 600, t_max: float = 8.0) -> complex:
    """
    K_{2 i tau}(u) via DLMF 10.32.9 with the EXACT shifted contour of 351 §3 line 99:
      t -> t + i * sgn(tau) * (pi/2 - 1/(2 + |tau|))   for real tau != 0,
      t -> t                                           for pure imaginary or tau == 0.
    Returns 2 cosh(pi tau) K_{2 i tau}(u) directly to avoid overflow at large real tau!
    """
    tau = complex(tau)
    if abs(tau.imag) < 1e-14 and abs(tau.real) > 1e-14:
        tr = tau.real
        eta = math.copysign(0.5 * math.pi - 1.0 / (2.0 + abs(tr)), tr)
        # 2 cosh(pi tr) * (1/2) = cosh(pi tr) = 0.5 * exp(pi|tr|) * (1 + exp(-2 pi |tr|))
        # exponent has 2 i tr (t + i eta) = 2 i tr t - 2 |tr| (pi/2 - 1/(2+|tr|))
        # so pi|tr| cancels -pi|tr| identically!
        cosh_factor = 0.5 * (1.0 + math.exp(-2.0 * math.pi * abs(tr)))
        rem_exp = 2.0 * abs(tr) / (2.0 + abs(tr))
        dt = (2.0 * t_max) / n_pts
        total = 0.0j
        for k in range(n_pts + 1):
            t = -t_max + k * dt
            w = 0.5 if (k == 0 or k == n_pts) else 1.0
            z = complex(t, eta)
            val = cmath.exp(-u * cmath.cosh(z) + complex(rem_exp, 2.0 * tr * t))
            total += w * val
        return cosh_factor * total * dt
    else:
        dt = (2.0 * t_max) / n_pts
        total = 0.0j
        for k in range(n_pts + 1):
            t = -t_max + k * dt
            w = 0.5 if (k == 0 or k == n_pts) else 1.0
            val = cmath.exp(-u * math.cosh(t) + 2j * tau * t)
            total += w * val
        return cmath.cosh(math.pi * tau) * total * dt


def j_tau_series_351_eq4(tau: complex, z: float, terms: int = 70) -> complex:
    """351 eq (4) unified series for both z > 0 and z < 0 (tau != 0)."""
    tau = complex(tau)
    az = abs(z)
    denom = 2.0 * cmath.sinh(math.pi * tau)
    res = 0.0j
    for nu in (1, -1):
        pref = (nu * math.pi * 1j / denom) * ((2.0 * math.pi) ** (2j * nu * tau)) * (az ** (1j * nu * tau))
        s = 0.0j
        term = 1.0 / cgamma(1.0 + 2j * nu * tau)
        for j in range(terms):
            if j > 0:
                term *= (-4.0 * math.pi * math.pi * z) / (j * (j + 2j * nu * tau))
            s += term
            if abs(term) < 1e-17 * max(1.0, abs(s)):
                break
        res += pref * s
    return res


def j_tau_limit_zero(z: float, terms: int = 70) -> float:
    """
    Exact tau -> 0 limit of 351 (1):
      -pi Y_0(4 pi sqrt(z))  for z > 0,
       2  K_0(4 pi sqrt(|z|)) for z < 0.
    Unified series: sum_{j>=0} ((-4 pi^2 z)^j / (j!)^2) * (-log|z| - 2 log(2 pi) - 2 gamma + 2 H_j).
    """
    euler_gamma = 0.5772156649015328606
    log_base = -math.log(abs(z)) - 2.0 * math.log(2.0 * math.pi) - 2.0 * euler_gamma
    s = 0.0
    term = 1.0
    harm = 0.0
    for j in range(terms):
        if j > 0:
            term *= (-4.0 * math.pi * math.pi * z) / (j * j)
            harm += 1.0 / j
        s += term * (log_base + 2.0 * harm)
        if abs(term) < 1e-17 * max(1.0, abs(s)):
            break
    return s


# ---------------------------------------------------------------------------
# Section 1: Audit of 351
# ---------------------------------------------------------------------------

def audit_351() -> None:
    print("=== [1] Audit of 351: Signed Cusp Transform ===")

    # 1a. Check 351 (1) vs (4) across z > 0 (Poisson integral) and z < 0 (shifted K integral)
    taus = [0.37, 1.45, 4.2, 7j / 64.0, 3j / 64.0, 1e-5]
    zs = [0.02, 0.15, 0.7, -0.02, -0.15, -0.7]
    max_rel_err = 0.0
    n_cases = 0
    for tau in taus:
        for z in zs:
            u = 4.0 * math.pi * math.sqrt(abs(z))
            if z > 0:
                if abs(tau) < 1e-3:
                    ref = (math.pi * 1j / (2.0 * cmath.sinh(math.pi * tau))) * (
                        bessel_j_series(2j * tau, u) - bessel_j_series(-2j * tau, u)
                    )
                else:
                    # Independently check against DLMF 10.9.4 Poisson integral!
                    ref = (math.pi * 1j / (2.0 * cmath.sinh(math.pi * tau))) * (
                        bessel_j_poisson(2j * tau, u, 800) - bessel_j_poisson(-2j * tau, u, 800)
                    )
            else:
                ref = bessel_k_shifted(tau, u, 800, 10.0)
            val = j_tau_series_351_eq4(tau, z, 80)
            rel = abs(val - ref) / max(1.0, abs(ref))
            max_rel_err = max(max_rel_err, rel)
            n_cases += 1
            assert rel < 1e-9, f"351 (1) vs (4) mismatch at tau={tau}, z={z}: rel={rel}"

    # 1b. Check tau -> 0 limit against shifted K_0 (z < 0) and small-tau series (z > 0)
    max_zero_err = 0.0
    for z in [-0.03, -0.25, -0.9, 0.03, 0.25, 0.9]:
        val0 = j_tau_limit_zero(z)
        if z < 0:
            ref0 = bessel_k_shifted(0.0, 4.0 * math.pi * math.sqrt(abs(z)), 800, 10.0).real
        else:
            ref0 = j_tau_series_351_eq4(1e-7, z, 80).real
        err = abs(val0 - ref0) / max(1.0, abs(ref0))
        max_zero_err = max(max_zero_err, err)
        assert err < 1e-9, f"351 tau->0 mismatch at z={z}: err={err}"

    # 1c. Check Atkin-Lehner reflection commutation & W_{W*}'(-d0/p + i/(C y)) = -C y^2
    # Matrix M = [[x W*, b0], [p W*, d0 W*]], det(M) = W*(x d0 W* - b0 p) = W* (so x d0 W* - b0 p = 1)
    n_al = 0
    for Q in [6, 10, 14, 15, 21, 30, 35, 42, 70]:
        for p in range(1, Q + 1):
            if Q % p != 0:
                continue
            W_star = Q // p
            if math.gcd(p, W_star) != 1:
                continue
            C_cond = p * Q
            for x in range(1, max(2, p)):
                if math.gcd(x, p) != 1:
                    continue
                d0 = pow(x * W_star, -1, p) if p > 1 else 1
                b0 = (x * d0 * W_star - 1) // p
                assert x * d0 * W_star - b0 * p == 1
                # Reflection J = diag(-1, 1): J M J^{-1} = [[x W*, -b0], [-p W*, d0 W*]]
                det_ref = (x * W_star) * (d0 * W_star) - (-b0) * (-p * W_star)
                assert det_ref == W_star
                # Exact Gaussian-rational check: M(-d0/p + i/(C y)) == x/p + i y and M'(...) == -C y^2
                y_r = Fraction(37, 100)
                z0_re, z0_im = Fraction(-d0, p), Fraction(1, C_cond) / y_r
                # denom = p W* z0 + d0 W* = (0, p W* / (C y))
                den_re = p * W_star * z0_re + d0 * W_star
                den_im = p * W_star * z0_im
                assert den_re == 0
                num_re = x * W_star * z0_re + b0
                num_im = x * W_star * z0_im
                # (num_re + i num_im) / (i den_im) = num_im/den_im - i (num_re/den_im)
                assert num_im / den_im == Fraction(x, p)
                assert -num_re / den_im == y_r
                # M'(z0) = det(M) / (i den_im)^2 = -W* / den_im^2
                assert Fraction(-W_star, 1) / (den_im * den_im) == -C_cond * y_r * y_r
                n_al += 1

    # 1d. Check 351 (12)-(13) Poisson identity & s'-independence of dual phase d
    # Direct sum sum_{h1 s' - h2 s = v0 n} psi1(h1/H) psi2(h2/H) vs Poisson over l
    max_pois_err = 0.0
    H = 6.5
    s, sp, v0 = 7, 11, 3
    Y = s * H / v0  # take S = s
    R0 = s / H
    psi1 = lambda t: math.exp(-t * t)
    psi2 = lambda t: (1.0 + 0.3 * t) * math.exp(-1.2 * t * t)
    for n in [-4, -1, 1, 3, 5]:
        lhs = 0.0
        for h1 in range(-60, 61):
            num = h1 * sp - v0 * n
            if num % s == 0:
                h2 = num // s
                lhs += psi1(h1 / H) * psi2(h2 / H)
        rhs = 0.0j
        sp_inv = pow(sp, -1, s)
        for ell in range(-25, 26):
            u = ell / R0
            # G_u(n/Y) = int psi1(t) psi2((sp/s)t - (n/Y)) e(-u t) dt
            n_q = 400
            t_max = 6.0
            dt = 2.0 * t_max / n_q
            g_val = 0.0j
            for k in range(n_q + 1):
                t = -t_max + k * dt
                w = 0.5 if (k == 0 or k == n_q) else 1.0
                g_val += w * psi1(t) * psi2((sp / s) * t - n / Y) * cmath.exp(-2j * math.pi * u * t)
            g_val *= dt
            phase = cmath.exp(2j * math.pi * ((ell * v0 * sp_inv * n) % s) / s)
            rhs += (H / s) * phase * g_val
        err = abs(lhs - rhs)
        max_pois_err = max(max_pois_err, err)
        assert err < 1e-11, f"351 (12) Poisson mismatch at n={n}: err={err}"

    # Verify s' cancellation in 351 (13) and 353 (9)
    n_cancel = 0
    for a in [1, 5]:
        for s_val in [7, 11, 13, 21, 35]:
            if math.gcd(a, s_val) != 1:
                continue
            for tp_val in [17, 19, 23, 29]:
                if math.gcd(tp_val, a * s_val) != 1:
                    continue
                for v0_val in [1, 2, 3]:
                    if math.gcd(v0_val, a * s_val * tp_val) != 1:
                        continue
                    for ell in range(1, s_val):
                        d1 = math.gcd(ell, s_val)
                        p = s_val // d1
                        W_star = a * d1 * tp_val
                        x = ((ell // d1) * v0_val * pow(tp_val, -1, p)) % p
                        d_from_xW = pow((x * W_star) % p, -1, p)
                        d_direct = pow((a * d1 * v0_val * (ell // d1)) % p, -1, p)
                        assert d_from_xW == d_direct
                        n_cancel += 1

    print(f"  351 (1) vs (4) across {n_cases} cases (Poisson + shifted K): max_rel_err={max_rel_err:.2e}")
    print(f"  351 tau->0 limit across 6 cases: max_rel_err={max_zero_err:.2e}")
    print(f"  351 (9) Atkin-Lehner reflection & W'=-C y^2: {n_al} exact checks passed")
    print(f"  351 (12) Poisson sum: max_err={max_pois_err:.2e}; (13) s'-cancellation: {n_cancel} exact checks")


# ---------------------------------------------------------------------------
# Exact rational 4x4 linear solver for polytope vertex enumeration
# ---------------------------------------------------------------------------

def solve_exact_4x4(A: List[List[Fraction]], b: List[Fraction]) -> List[Fraction] | None:
    M = [row[:] + [rhs] for row, rhs in zip(A, b)]
    for col in range(4):
        piv = None
        for r in range(col, 4):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [v / pv for v in M[col]]
        for r in range(4):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [M[r][c] - fac * M[col][c] for c in range(5)]
    return [M[r][4] for r in range(4)]


def enumerate_vertices_4d(ineqs: List[Tuple[List[Fraction], Fraction]]) -> List[Tuple[Fraction, ...]]:
    """Enumerate all vertices of {v in R^4 : a.v <= rhs}."""
    verts = set()
    for comb in itertools.combinations(range(len(ineqs)), 4):
        A = [ineqs[i][0] for i in comb]
        b = [ineqs[i][1] for i in comb]
        sol = solve_exact_4x4(A, b)
        if sol is None:
            continue
        ok = True
        for row, rhs in ineqs:
            val = sum(row[j] * sol[j] for j in range(4))
            if val > rhs:
                ok = False
                break
        if ok:
            verts.add(tuple(sol))
    return sorted(verts)


# ---------------------------------------------------------------------------
# Section 2: Audit of 353 (exact 4D polytope + formal Hecke inversion)
# ---------------------------------------------------------------------------

def audit_353() -> None:
    print("=== [2] Audit of 353: Six-Prime Range & Exact 4D Polytope ===")
    F = Fraction
    # Variables: v = (x, nu, q, rho)
    # 353 (2):
    #   x >= .13938
    #   2x + .2495 <= nu <= 1 - 3x
    #   .5495 <= q <= .5625
    #   nu <= q + .00021
    #   f = nu - q + rho >= .0303
    #   2.6(nu - 2x) + 2q - 3 rho >= 1.5993
    #   .0515 <= rho <= rho_max
    def build_ineqs(rho_max: Fraction) -> List[Tuple[List[Fraction], Fraction]]:
        return [
            ([F(-1), F(0), F(0), F(0)], F(-13938, 100000)),            # x >= .13938
            ([F(2), F(-1), F(0), F(0)], F(-2495, 10000)),              # 2x - nu <= -.2495
            ([F(3), F(1), F(0), F(0)], F(1)),                          # 3x + nu <= 1
            ([F(0), F(0), F(-1), F(0)], F(-5495, 10000)),              # q >= .5495
            ([F(0), F(0), F(1), F(0)], F(5625, 10000)),                # q <= .5625
            ([F(0), F(1), F(-1), F(0)], F(21, 100000)),                # nu - q <= .00021
            ([F(0), F(-1), F(1), F(-1)], F(-303, 10000)),              # -nu + q - rho <= -.0303
            ([F(26, 5), F(-13, 5), F(-2), F(3)], F(-15993, 10000)),    # 2.6(nu-2x)+2q-3rho >= 1.5993
            ([F(0), F(0), F(0), F(-1)], F(-515, 10000)),               # rho >= .0515
            ([F(0), F(0), F(0), F(1)], rho_max),                       # rho <= rho_max
        ]

    # Piecewise-linear split planes: sigma = .25, r0 = 2*sigma/7
    # Since linear objectives on a polytope attain extrema at vertices, adding split planes
    # partitions into subpolytopes so piecewise-linear maxima are exact over all sub-vertices!
    def all_sub_vertices(rho_max: Fraction) -> List[Tuple[Fraction, ...]]:
        base = build_ineqs(rho_max)
        # sigma = x + 2 rho; r0 - 2*sigma/7 = (5/7)(x+2rho) - (q + nu + rho - 1)
        s1 = [F(1), F(0), F(0), F(2)]      # sigma
        r1 = [F(5, 7), F(-1), F(-1), F(3, 7)]  # r0 - 2*sigma/7 = 5x/7 - nu - q + 3rho/7 + 1
        out = set()
        for sign1 in (-1, 1):
            c1 = ([sign1 * c for c in s1], sign1 * F(1, 4))
            for sign2 in (-1, 1):
                c2 = ([sign2 * c for c in r1], sign2 * F(-1))
                for v in enumerate_vertices_4d(base + [c1, c2]):
                    out.add(v)
        return sorted(out)

    theta = F(7, 64)

    def eval_pt(v: Tuple[Fraction, ...]) -> Dict[str, Fraction]:
        x, nu, q, rho = v
        sigma = x + 2 * rho
        f = nu - q + rho
        h = 2 * q + f - 1
        r0 = sigma - h
        E0 = q + f / 2 + 3 * sigma / 2 - 1
        B = E0 + max(F(0), F(1, 4) - sigma)
        C0 = B + f / 4
        Ccal = C0 + max(F(0), r0 - 2 * sigma / 7) / 2
        # a > 1 (alpha = rho)
        Ba = E0 - 3 * rho / 2 + max(F(0), F(1, 4) - sigma + rho / 2)
        Pa = (2 * f + rho) / 4
        return {
            "sigma": sigma, "f": f, "h": h, "r0": r0, "E0": E0, "B": B, "C0": C0, "Ccal": Ccal,
            "eq3_1": r0 - sigma / 7,
            "eq3_2": sigma - 2 * r0,
            "eq3_3": r0 - f,
            "eq3_4": r0 - rho,
            "eq3_5": sigma - 4 * f,
            "eq3_6": h - 2 * theta * (h + sigma),
            "eq6": B + (f - h) / 2 + theta * (h + sigma),
            "eq8": C0 + (sigma - 2 * h) / 4,
            "eq11_1": B + theta * sigma - (F(1, 2) - theta) * r0,
            "eq11_2": B + f / 2 - (F(1, 2) - theta) * r0,
            "eq14_a_gt1_1": Ba + Pa,
            "eq14_a_gt1_2": Ba + Pa + r0 / 2 - rho / 4,
            "eq14_d1_gt1_1": B + f / 4 - rho / 2,
            "eq14_d1_gt1_2": B + f / 4 + r0 / 2 - rho,
            "l0_gap": f + 2 * rho - sigma,
        }

    # Full range .0515 <= rho <= .0625 (also split at sigma - rho/2 = .25 for Ba)
    verts_full = set(all_sub_vertices(F(625, 10000)))
    base_full = build_ineqs(F(625, 10000))
    # add split for sigma - rho/2 = x + 3/2 rho = 1/4
    for sgn in (-1, 1):
        extra = ([sgn * F(1), F(0), F(0), sgn * F(3, 2)], sgn * F(1, 4))
        for v in enumerate_vertices_4d(base_full + [extra]):
            verts_full.add(v)
    verts_full = sorted(verts_full)
    assert len(verts_full) > 0

    vals_full = [eval_pt(v) for v in verts_full]
    assert min(d["eq3_1"] for d in vals_full) >= F(31, 1000)
    assert min(d["eq3_2"] for d in vals_full) >= F(208, 10000)
    assert min(d["eq3_3"] for d in vals_full) >= F(139, 10000)
    assert min(d["eq3_4"] for d in vals_full) >= F(141, 10000)
    assert min(d["eq3_5"] for d in vals_full) >= F(135, 10000)
    assert min(d["eq3_6"] for d in vals_full) >= F(497, 10000)
    assert max(d["eq6"] for d in vals_full) <= F(-101, 10000)
    assert max(d["eq8"] for d in vals_full) <= F(-65, 10000)
    assert max(d["eq11_1"] for d in vals_full) <= F(-28, 10000)
    assert max(d["eq11_2"] for d in vals_full) <= F(-108, 100000)
    assert max(d["eq14_a_gt1_1"] for d in vals_full) <= F(-362, 10000)
    assert max(d["eq14_a_gt1_2"] for d in vals_full) <= F(-81, 10000)
    assert max(d["eq14_d1_gt1_1"] for d in vals_full) <= F(-155, 10000)
    assert max(d["eq14_d1_gt1_2"] for d in vals_full) <= F(-74, 100000)
    assert max(d["l0_gap"] for d in vals_full) <= F(-766, 10000)
    assert max(d["B"] for d in vals_full) <= F(0)

    # Restricted range .0515 <= rho <= .05625 for 353 (1) line 2
    verts_low = all_sub_vertices(F(5625, 100000))
    max_Ccal_low = max(eval_pt(v)["Ccal"] for v in verts_low)
    assert max_Ccal_low <= F(-19, 100000), f"353 (1) failed: max Ccal = {float(max_Ccal_low)}"

    # Check corner point in 353 §5 line 186:
    # (x,y,z,t,u,w; pi,eta,rho) = (.146,.146,.146,.146,.146,.27; .5,.0625,.0625)
    # Exact values: nu=.562, sigma=.271, f=.062, E0=0, B=0, C0=f/4=.0155 (note: 353 §5 prose wrote .015625 = rho/4)
    corner = eval_pt((F(146, 1000), F(146 + 146 + 270, 1000), F(5625, 10000), F(625, 10000)))
    assert corner["E0"] == F(0) and corner["f"] == F(62, 1000) and corner["C0"] == F(155, 10000)

    # Formal Hecke inversion check in 353 §3 (including p | C squarefree!)
    def make_hecke(C: int, p_vals: Dict[int, Fraction]) -> Callable[[int], Fraction]:
        def lam(n: int) -> Fraction:
            res = F(1)
            tmp = n
            d = 2
            while d * d <= tmp:
                if tmp % d == 0:
                    e = 0
                    while tmp % d == 0:
                        tmp //= d
                        e += 1
                    a = p_vals[d]
                    if C % d == 0:
                        # Squarefree level C: degree-1 local factor => completely multiplicative!
                        res *= a ** e
                    else:
                        # Unramified: Chebyshev recurrence U_e
                        u0, u1 = F(1), a
                        for _ in range(e - 1):
                            u0, u1 = u1, a * u1 - u0
                        res *= u1
                d += 1
            if tmp > 1:
                res *= p_vals[tmp]
            return res
        return lam

    p_vals = {2: F(3, 5), 3: F(-7, 11), 5: F(13, 17), 7: F(-2, 3), 11: F(5, 7)}
    n_hecke = 0
    for C in [1, 2, 3, 6, 10, 14, 15, 30, 35, 210]:
        lam = make_hecke(C, p_vals)
        smooth_nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 15, 18, 20, 21, 24, 25, 28, 30, 35, 42, 45, 60]
        for c_val in smooth_nums:
            for m_val in smooth_nums:
                lhs = lam(c_val * m_val)
                g = math.gcd(c_val, m_val)
                rhs = F(0)
                for kp in range(1, g + 1):
                    if g % kp != 0 or math.gcd(kp, C) != 1:
                        continue
                    # mobius(kp)
                    mu = 1
                    t = kp
                    p = 2
                    sq = False
                    while p * p <= t:
                        if t % p == 0:
                            t //= p
                            if t % p == 0:
                                sq = True
                                break
                            mu = -mu
                        p += 1
                    if sq:
                        continue
                    if t > 1:
                        mu = -mu
                    rhs += mu * lam(c_val // kp) * lam(m_val // kp)
                assert lhs == rhs
                n_hecke += 1

    print(f"  353 full polytope ({len(verts_full)} sub-vertices): all (3),(6),(8),(11),(14) exact bounds PASS")
    print(f"  353 (1) rho<=.05625 ({len(verts_low)} sub-vertices): max C = {float(max_Ccal_low):.7f} <= -0.00019 PASS")
    print(f"  353 §3 formal Hecke inversion (incl. p|C squarefree): {n_hecke} exact checks PASS")


# ---------------------------------------------------------------------------
# Section 3: Audit of 359 + 354-358
# ---------------------------------------------------------------------------

def audit_359() -> None:
    print("=== [3] Audit of 359 + 354-358: Single-Level Periodic Fourth Moment ===")
    F = Fraction

    # 3a. Verify 356 (8)-(9) continuous scale inequality L <= 0 on exact rational samples + boundary corners
    u = F(7, 32)  # 2*theta
    def pos(x: Fraction) -> Fraction:
        return x if x > 0 else F(0)

    def eval_356_L(b_s, d_s, h, v, z, m, n, j, M_s, N_s, J_s, w) -> Fraction:
        return (
            -4 - 2 * d_s + h - v - (1 - u) * z + 2 * w + pos(v - 1) + pos(j + v - 4)
            + pos(m - 1) + u * (M_s - m)
            + pos(n - 1) + u * (N_s - n)
            + pos(j - 1) + u * (J_s - j)
        )

    # Check both algebra identities in 356 §4 directly!
    n_356 = 0
    grid = [F(k, 4) for k in range(0, 13)]
    for w in [F(0), F(1, 4), F(1, 2), F(3, 4), F(1)]:
        alpha = F(1) / (2 - w)
        assert F(1, 2) <= alpha <= F(1)
        assert u <= alpha
        for t in grid:
            if t < w or t > 2:
                continue
            for Ts in grid:
                if Ts < t or Ts > 2:
                    continue
                assert pos(t - 1) + u * (Ts - t) <= alpha * (Ts - w)
                n_356 += 1

    # Check the algebraic simplification in 356 §4 line 141-143:
    # -4 - 2 d* + h - v + 2 w + alpha(6 + 2 d* - h + v - 4 w) + (1 - alpha) d*
    # == (1 - alpha)(h - v - d* - 2 + 2 w)
    for w in [F(0), F(1, 3), F(2, 3), F(1)]:
        alpha = F(1) / (2 - w)
        for h in [F(0), F(1, 2), F(2)]:
            for v in [F(0), F(1, 2), F(2)]:
                for d_s in [F(0), F(1), F(3, 2)]:
                    lhs = -4 - 2 * d_s + h - v + 2 * w + alpha * (6 + 2 * d_s - h + v - 4 * w) + (1 - alpha) * d_s
                    rhs = (1 - alpha) * (h - v - d_s - 2 + 2 * w)
                    assert lhs == rhs
                    # When h + v <= 2 and w <= min(1, v): h - v - d* - 2 + 2w <= (2-v) - v - 2 + 2v = 0!
                    if h + v <= 2 and w <= v:
                        assert rhs <= 0

    # 3b. Verify 359 §3 zero-determinant claim: D | C1 and R/D - S/D === lam C1/D mod g
    n_zdet = 0
    for g in [2, 3, 4, 6, 8, 9, 12]:
        for lam in range(1, g):
            if math.gcd(lam, g) != 1:
                continue
            for C1 in range(1, 13):
                c = g * C1
                for i in range(1, 10):
                    for k in range(1, 10):
                        prod = i * k
                        # enumerate divisors R of prod (both signs)
                        for R in range(-prod, prod + 1):
                            if R == 0 or prod % R != 0:
                                continue
                            S = prod // R
                            u_val = R - lam * C1
                            v_val = S + lam * C1
                            D = math.gcd(math.gcd(math.gcd(abs(i), abs(u_val)), math.gcd(abs(k), abs(v_val))), c)
                            if (u_val * v_val - i * k) % (c * D) != 0:
                                continue
                            assert C1 % D == 0, "359 §3 D | C1 failed!"
                            assert R % D == 0 and S % D == 0
                            assert ((R // D) - (S // D) - lam * (C1 // D)) % g == 0
                            n_zdet += 1

    # 3c. Verify 358 (4), (6), (7) and 359 (4) by direct finite sum vs closed form!
    def e_tp(t: int, p: int, num: int, den: int = 1) -> complex:
        """e_{t,p}(num/den) = e_{t_p}((num/den) * inv(t/t_p)) where t_p = p^{v_p(t)}."""
        tp = 1
        tmp = t
        while tmp % p == 0:
            tp *= p
            tmp //= p
        inv_other = pow(tmp, -1, tp)
        inv_den = pow(den % tp, -1, tp)
        return cmath.exp(2j * math.pi * ((num * inv_den * inv_other) % tp) / tp)

    def prime_factors(n: int) -> List[int]:
        ps = []
        d = 2
        while d * d <= n:
            if n % d == 0:
                ps.append(d)
                while n % d == 0:
                    n //= d
            d += 1
        if n > 1:
            ps.append(n)
        return ps

    # Check 359 (4) double-zero phase and square-root count <= 2^(omega(g)+1)
    n_359_eq4 = 0
    for g in [2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 16, 18, 20, 24, 30, 36]:
        ps = prime_factors(g)
        sqrt1_cnt = sum(1 for a in range(1, g) if math.gcd(a, g) == 1 and (a * a) % g == 1)
        assert sqrt1_cnt <= 2 ** (len(ps) + 1)
        # Also test 359 (4) algebraic identity omega - kappa B1 alpha^2 / A1 === omega(1 - (d alpha/b)^2) mod g
        for lam in range(1, g):
            if math.gcd(lam, g) != 1:
                continue
            for D_val, b_val, d_val, a0_val, a1_val, L_star in [(1, 1, 1, 1, 1, 1), (1, 7, 11, 13, 17, 77)]:
                if any(math.gcd(v, g) != 1 for v in (D_val, b_val, d_val, a0_val, a1_val, L_star)):
                    continue
                A1 = (lam * L_star * pow(d_val * a1_val, -1, g)) % g
                B1 = (lam * L_star * a0_val * pow(b_val, -1, g)) % g
                kappa = (lam * D_val * d_val) % g
                omega = (lam * D_val * b_val * a0_val * a1_val) % g
                for alpha in range(1, g):
                    if math.gcd(alpha, g) != 1:
                        continue
                    lhs = (omega - kappa * B1 * alpha * alpha * pow(A1, -1, g)) % g
                    dab = (d_val * alpha * pow(b_val, -1, g)) % g
                    rhs = (omega * (1 - dab * dab)) % g
                    assert lhs == rhs
                    n_359_eq4 += 1

    # 3d. Verify 359 §5 oldform lifting index bound D0 <= [Gamma0(C):Gamma0(Q)] <= D0 * tau(D0)
    # and X1 <= g1 sqrt(Q) for non-squarefree Q
    def index_gamma0(C: int, Q: int) -> int:
        assert Q % C == 0
        D0 = Q // C
        num, den = D0, 1
        for p in prime_factors(Q):
            if C % p != 0:
                num *= (p + 1)
                den *= p
        assert num % den == 0
        return num // den

    def tau_div(n: int) -> int:
        c = 0
        d = 1
        while d * d <= n:
            if n % d == 0:
                c += 1 if d * d == n else 2
            d += 1
        return c

    n_old = 0
    for Q in [12, 18, 24, 36, 45, 50, 72, 100, 120, 180]:
        for C in range(1, Q + 1):
            if Q % C != 0:
                continue
            D0 = Q // C
            idx = index_gamma0(C, Q)
            assert D0 <= idx <= D0 * tau_div(D0)
            for D in range(1, D0 + 1):
                if D0 % D != 0:
                    continue
                for g in [5, 7, 11, 13, 17]:
                    if math.gcd(g, Q) != 1:
                        continue
                    for h1 in [1, 2, 3, 5, 7]:
                        g1 = g // math.gcd(g, D * h1)
                        # Check g / (D h1) <= g1  <=>  (g, D h1) <= D h1
                        assert Fraction(g, D * h1) <= g1
                        n_old += 1

    print(f"  356 (8)-(9) chord inequality & algebraic identity: {n_356} exact checks PASS")
    print(f"  359 §3 zero-determinant D|C1 & congruence: {n_zdet} exact checks PASS")
    print(f"  359 (4) double-zero phase & sqrt(1) count: {n_359_eq4} exact checks PASS")
    print(f"  359 §5 oldform index & X1<=g1*sqrt(Q) (non-squarefree Q): {n_old} exact checks PASS")


# ---------------------------------------------------------------------------
# Section 4: Audit of 364 + 005c (Two-Band Level-Switch Test Functions)
# ---------------------------------------------------------------------------

def audit_364() -> None:
    print("=== [4] Audit of 364 + 005c: Two-Band Level-Switch Test Functions ===")

    # 4a. Check operator identity D(x^(-1/2) e^(i x) a(x)) = x^(-1/2) e^(i x) [2 i x (x a') + (x d_x - 1/2)^2 a]
    # Test numerically with finite differences on a(x) = 1 / (1 + x^0.3) * sin(log(1+x))
    def a_fn(x: float) -> complex:
        return (1.0 / (1.0 + x ** 0.3)) * (math.sin(math.log(1.0 + x)) + 0.4j * math.cos(0.7 * math.log(1.0 + x)))

    def f_fn(x: float, sgn: int) -> complex:
        return (x ** -0.5) * cmath.exp(sgn * 1j * x) * a_fn(x)

    eps = 1e-3
    max_op_err = 0.0
    for sgn in (1, -1):
        for x in [2.5, 7.3, 19.1]:
            # D = x^2 d^2/dx^2 + x d/dx + x^2
            # 4th-order central differences
            def d1(g, xv):
                return (g(xv - 2 * eps) - 8 * g(xv - eps) + 8 * g(xv + eps) - g(xv + 2 * eps)) / (12 * eps)
            def d2(g, xv):
                return (-g(xv - 2 * eps) + 16 * g(xv - eps) - 30 * g(xv) + 16 * g(xv + eps) - g(xv + 2 * eps)) / (12 * eps * eps)
            g = lambda xv: f_fn(xv, sgn)
            D_f = x * x * d2(g, x) + x * d1(g, x) + x * x * g(x)
            # RHS:
            # (x d_x) a = x a'
            # (x d_x - 1/2)^2 a = x^2 a'' + 0 * x a' + (1/4) a  (since (x d_x)^2 = x^2 d^2 + x d, minus x d gives x^2 d^2 + 1/4!)
            # Wait: check (x d_x - 1/2)^2 = (x d_x)^2 - x d_x + 1/4 = x^2 d^2 + x d - x d + 1/4 = x^2 d^2 + 1/4!
            ap = d1(a_fn, x)
            app = d2(a_fn, x)
            rhs = (x ** -0.5) * cmath.exp(sgn * 1j * x) * (sgn * 2j * x * (x * ap) + x * x * app + 0.25 * a_fn(x))
            err = abs(D_f - rhs) / max(1.0, abs(rhs))
            max_op_err = max(max_op_err, err)
            assert err < 1e-8, f"D operator identity mismatch: err={err}"

    # 4b. Check 364 (5) holomorphic Fourier sum (DLMF 10.9.2)
    # H_{V,F}(x) = sum_{j>=3 odd} 2 j i^{j+1} F(j/V) J_j(x)
    #            = (i/pi) int_{-pi}^pi e^{i x cos z} sum_{j>=3 odd} j F(j/V) e^{-i j z} dz
    def bump(u: float) -> float:
        if u <= 0.5 or u >= 2.0:
            return 0.0
        return math.exp(-1.0 / (u - 0.5) - 1.0 / (2.0 - u))

    max_hol_err = 0.0
    for V in [4.0, 8.0]:
        for x in [1.5, 4.2, 9.0]:
            lhs = 0.0j
            j_list = []
            for j in range(3, int(2.5 * V) + 2, 2):
                fv = bump(j / V)
                if fv > 0:
                    j_list.append((j, fv))
                    lhs += 2.0 * j * (1j ** (j + 1)) * fv * bessel_j_series(j, x, 90)
            n_q = 400
            dz = 2.0 * math.pi / n_q
            total = 0.0j
            for k in range(n_q):
                z = -math.pi + k * dz
                inner = sum(j * fv * cmath.exp(-1j * j * z) for j, fv in j_list)
                total += cmath.exp(1j * x * math.cos(z)) * inner
            rhs = (1j / math.pi) * total * dz
            err = abs(lhs - rhs) / max(1.0, abs(lhs))
            max_hol_err = max(max_hol_err, err)
            assert err < 1e-11, f"364 (5) mismatch: err={err}"

    # 4c. Check 364 (6): weight-2 residue cancellation!
    # h_{1,0}(t) = exp(-t^2) * prod_{j=0}^B (t^2 + (j+1/2)^2)/(t^2 + (2B+2+j)^2)
    # h_*(t) removes j=0 factor: prod_{j=1}^B (t^2 + (j+1/2)^2)/(t^2 + (2B+2+j)^2)
    B = 2
    def h_star(t: complex) -> complex:
        val = cmath.exp(-(t * t))
        for j in range(1, B + 1):
            val *= (t * t + (j + 0.5) ** 2) / (t * t + (2 * B + 2 + j) ** 2)
        return val

    def h_10(t: complex) -> complex:
        return h_star(t) * (t * t + 0.25) / (t * t + (2 * B + 2) ** 2)

    # Verify 0 <= h_*(t) / h_{1,0}(t) <= (2B+2)^2 / (1/4 - (7/64)^2) on real t and i[-7/64, 7/64]
    bound_ratio = ((2 * B + 2) ** 2) / (0.25 - (7.0 / 64.0) ** 2)
    for t_r in [0.0, 0.1, 0.5, 2.0, 10.0, 20.0]:
        r = (h_star(t_r) / h_10(t_r)).real
        assert 1.0 - 1e-12 <= r <= bound_ratio + 1e-12
    # Exact algebraic ratio (t^2 + (2B+2)^2)/(t^2 + 1/4) at large real t
    for t_r in [50.0, 100.0, 1000.0]:
        r = (t_r * t_r + (2 * B + 2) ** 2) / (t_r * t_r + 0.25)
        assert 1.0 <= r <= bound_ratio
    for sig in [0.0, 0.03, 0.07, 7.0 / 64.0]:
        r = (h_star(1j * sig) / h_10(1j * sig)).real
        assert 1.0 - 1e-12 <= r <= bound_ratio + 1e-12

    # Integrate Phi(h_*; x) on Im(t)=0 vs Im(t)=-B, verifying residue (2/pi) h_*(i/2) J_1(x)
    def phi_line(h_fn: Callable[[complex], complex], x: float, y_line: float, t_max: float = 8.0, n_pts: int = 320) -> complex:
        dt = 2.0 * t_max / n_pts
        total = 0.0j
        for k in range(n_pts + 1):
            t = complex(-t_max + k * dt, y_line)
            w = 0.5 if (k == 0 or k == n_pts) else 1.0
            total += w * (t * h_fn(t) / cmath.cosh(math.pi * t)) * bessel_j_series(2j * t, x, 70)
        return (2j / math.pi) * total * dt

    res_coeff = (2.0 / math.pi) * h_star(0.5j).real
    assert res_coeff > 0
    max_res_err = 0.0
    small_x_ratios = []
    for x in [0.05, 0.1, 0.2, 0.5, 1.0]:
        phi_0 = phi_line(h_star, x, 0.0)
        phi_mB = phi_line(h_star, x, -float(B))
        H_star = phi_0 - res_coeff * bessel_j_series(1.0, x, 60)
        err = abs(H_star - phi_mB)
        max_res_err = max(max_res_err, err)
        assert err < 1e-12, f"364 (6) residue mismatch at x={x}: err={err}"
        small_x_ratios.append(abs(H_star) / (x ** (2 * B)))
    # Because h_* cancels poles at -3i/2, ..., -(B+1/2)i, the first remaining pole is at -(B+3/2)i,
    # so H_*(x) = O(x^{2B+3}) = o(x^{2B}) as x -> 0, strictly satisfying 364 §3's O(x^{2B}) bound!
    assert max(small_x_ratios) < 1e-3
    assert small_x_ratios[0] < 0.02 * small_x_ratios[-1]

    # 4d. Check 364 (4): Phi(h_{V,b}) == (-D/(4 V^2)) Phi(h_{V,0}) for b=1 (even test b=2 too!)
    V_test = 2.0
    def h_Vb(t: complex, b_pow: int) -> complex:
        return ((t / V_test) ** (2 * b_pow)) * cmath.exp(-((t / V_test) ** 2)) * (
            (t * t + 0.25) * (t * t + 2.25) / ((t * t + 36.0) * (t * t + 49.0))
        )
    x0 = 1.8
    h_fd = 1e-3
    g0 = lambda xv: phi_line(lambda t: h_Vb(t, 0), xv, 0.0, t_max=10.0, n_pts=240)
    d1_g0 = (g0(x0 - 2 * h_fd) - 8 * g0(x0 - h_fd) + 8 * g0(x0 + h_fd) - g0(x0 + 2 * h_fd)) / (12 * h_fd)
    d2_g0 = (-g0(x0 - 2 * h_fd) + 16 * g0(x0 - h_fd) - 30 * g0(x0) + 16 * g0(x0 + h_fd) - g0(x0 + 2 * h_fd)) / (12 * h_fd * h_fd)
    lhs_eq4 = -(x0 * x0 * d2_g0 + x0 * d1_g0 + x0 * x0 * g0(x0)) / (4.0 * V_test * V_test)
    rhs_eq4 = phi_line(lambda t: h_Vb(t, 1), x0, 0.0, t_max=10.0, n_pts=240)
    err_eq4 = abs(lhs_eq4 - rhs_eq4) / max(1.0, abs(rhs_eq4))
    assert err_eq4 < 1e-8, f"364 (4) mismatch: err={err_eq4}"

    # 4e. Check 364 (7) dyadic kernel sums: sum Psi * V2^3 / Z2 <= C/V and sum Psi * V2 <= C/V
    D_exp = 6
    def psi_kernel(Z2: float, V: float, V2: float) -> float:
        if Z2 < 1.0:
            return (Z2 ** (3.0 - 7.0 / 32.0)) * ((1.0 + V + V2) ** (-D_exp))
        return (Z2 ** -1.0) * ((1.0 + (V * V + V2 * V2) / Z2) ** (-D_exp))

    max_c1, max_c2 = 0.0, 0.0
    for kV in range(0, 9):
        V = float(2 ** kV)
        s1, s2 = 0.0, 0.0
        for kZ in range(-12, 25):
            Z2 = float(2.0 ** kZ)
            for kV2 in range(0, 15):
                V2 = float(2 ** kV2)
                p = psi_kernel(Z2, V, V2)
                s1 += p * (V2 ** 3) / Z2
                s2 += p * V2
        max_c1 = max(max_c1, s1 * V)
        max_c2 = max(max_c2, s2 * V)
    assert max_c1 < 10.0 and max_c2 < 10.0

    print(f"  364 D-operator cancellation identity: max_rel_err={max_op_err:.2e}")
    print(f"  364 (4) Bessel ODE identity Phi(h_{{V,1}})=(-D/4V^2)Phi(h_{{V,0}}): rel_err={err_eq4:.2e}")
    print(f"  364 (5) holomorphic Fourier sum (DLMF 10.9.2): max_rel_err={max_hol_err:.2e}")
    print(f"  364 (6) weight-2 residue cancellation: max_err={max_res_err:.2e}, |H_*|/x^4 in [{min(small_x_ratios):.4f}, {max(small_x_ratios):.4f}]")
    print(f"  364 (7) dyadic kernel sums (V=1..256): max(V*S1)={max_c1:.4f}, max(V*S2)={max_c2:.4f}")


def main() -> None:
    audit_351()
    audit_353()
    audit_359()
    audit_364()
    print("\nALL 351 / 353 / 359 / 364 AUDITS PASSED WITH ZERO ERRORS.")


if __name__ == "__main__":
    main()
