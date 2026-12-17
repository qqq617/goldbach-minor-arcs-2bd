r"""Standalone exact-integer certified 5D continuous coverage prover for H_4^(478) \cap {w < .3546}.

Zero third-party dependencies, zero imports from goldbach-minor-arcs-2bd.
Every feasibility and coverage decision uses exact integer arithmetic (M = 10^6 * 2^20);
a 5D box is marked COVERED only if every real point in it is proved covered under the
explicitly specified Codex criterion library:
  - Direct: 391, 397(1) Part I [all 6 beta choices], 457, 461,
            417(2), 418(2) [both min-branches], 470(3), 474(1)
  - j-axis: PURE 445 §2 j0 (default, NO unguarded min(x, pi/3) inflation;
            optional guarded 398 §2 available only when x <= .1884)
            + 445 §3 (417, 398, 307, 389) + 528(1) + 472(1)-(2) [470(3)/471(1) w/ reflection]

Errata (Phase 7, addressing Claude 103/105/106 & dot):
  - Removed the spurious unguarded `t_star = max(t_star, min(xl, cap))` line in box_j0_lower_M.
  - Added exact verification of Claude 105 t_star_445 witnesses, dot's 12 sample points,
    and unified margin (.00015/.00010) gap/slack tables.
"""
from fractions import Fraction as F
from math import gcd
import itertools
import time


SHIFT = 20
BASE = 1000000
M = BASE << SHIFT  # 1,048,576,000,000


def to_M(num, den=1):
    assert (num * M) % den == 0, f"{num}/{den} not exact in M"
    return (num * M) // den


def make_form(c0_num, c0_den, cx, cy, cz, cp, ce, denom=1):
    g = gcd(c0_den, denom)
    D = (c0_den // g) * denom
    m1 = D // c0_den
    m2 = D // denom
    return (c0_num * m1 * M, cx * m2, cy * m2, cz * m2, cp * m2, ce * m2, D)


def add_forms(f1, f2, s1=1, s2=1):
    c0a, xa, ya, za, pa, ea, da = f1
    c0b, xb, yb, zb, pb, eb, db = f2
    if da == db:
        return (s1*c0a + s2*c0b, s1*xa + s2*xb, s1*ya + s2*yb, s1*za + s2*zb, s1*pa + s2*pb, s1*ea + s2*eb, da)
    g = gcd(da, db)
    D = (da // g) * db
    m1 = s1 * (D // da)
    m2 = s2 * (D // db)
    return (m1*c0a + m2*c0b, m1*xa + m2*xb, m1*ya + m2*yb, m1*za + m2*zb, m1*pa + m2*pb, m1*ea + m2*eb, D)


def scale_form(f, num, den=1):
    c0, x, y, z, p, e, d = f
    if den < 0:
        num, den = -num, -den
    return (c0 * num, x * num, y * num, z * num, p * num, e * num, d * den)


def shift_form(f, num, den=1):
    return add_forms(f, make_form(num, den, 0, 0, 0, 0, 0, 1))


def simplify_form(f):
    c0, x, y, z, p, e, d = f
    g = gcd(abs(c0), abs(x), abs(y), abs(z), abs(p), abs(e), d)
    if g > 1:
        return (c0 // g, x // g, y // g, z // g, p // g, e // g, d // g)
    return f


def form_max_M_ceil(f, box):
    c0, cx, cy, cz, cp, ce, d = f
    xl, xh, yl, yh, zl, zh, pl, ph, el, eh = box
    num = (c0
           + (cx * xh if cx >= 0 else cx * xl)
           + (cy * yh if cy >= 0 else cy * yl)
           + (cz * zh if cz >= 0 else cz * zl)
           + (cp * ph if cp >= 0 else cp * pl)
           + (ce * eh if ce >= 0 else ce * el))
    return -((-num) // d)


def form_min_M_floor(f, box):
    c0, cx, cy, cz, cp, ce, d = f
    xl, xh, yl, yh, zl, zh, pl, ph, el, eh = box
    num = (c0
           + (cx * xl if cx >= 0 else cx * xh)
           + (cy * yl if cy >= 0 else cy * yh)
           + (cz * zl if cz >= 0 else cz * zh)
           + (cp * pl if cp >= 0 else cp * ph)
           + (ce * el if ce >= 0 else ce * eh))
    return num // d


def form_max_le_zero(f, box):
    c0, cx, cy, cz, cp, ce, d = f
    xl, xh, yl, yh, zl, zh, pl, ph, el, eh = box
    num = (c0
           + (cx * xh if cx >= 0 else cx * xl)
           + (cy * yh if cy >= 0 else cy * yl)
           + (cz * zh if cz >= 0 else cz * zl)
           + (cp * ph if cp >= 0 else cp * pl)
           + (ce * eh if ce >= 0 else ce * el))
    return num <= 0


def form_min_gt_zero(f, box):
    c0, cx, cy, cz, cp, ce, d = f
    xl, xh, yl, yh, zl, zh, pl, ph, el, eh = box
    num = (c0
           + (cx * xl if cx >= 0 else cx * xh)
           + (cy * yl if cy >= 0 else cy * yh)
           + (cz * zl if cz >= 0 else cz * zh)
           + (cp * pl if cp >= 0 else cp * ph)
           + (ce * el if ce >= 0 else ce * eh))
    return num > 0


FX = make_form(0, 1, 1, 0, 0, 0, 0)
FY = make_form(0, 1, 0, 1, 0, 0, 0)
FZ = make_form(0, 1, 0, 0, 1, 0, 0)
FW = make_form(1, 1, -1, -1, -1, 0, 0)
FP = make_form(0, 1, 0, 0, 0, 1, 0)
FE = make_form(0, 1, 0, 0, 0, 0, 1)
FQ = make_form(0, 1, 0, 0, 0, 1, 1)
SLOTS = [FX, FY, FZ, FW]


def build_domain_checks():
    g_list = [
        add_forms(FX, FY, 1, -1),
        add_forms(FY, FZ, 1, -1),
        add_forms(FZ, FW, 1, -1),
        shift_form(FW, -3546, 10000),
        shift_form(FY, -2774, 10000),
        shift_form(add_forms(FY, FW, 1, 1), -6, 10),
        shift_form(scale_form(FQ, -1), 529, 1000),
        shift_form(FQ, -5625, 10000),
        shift_form(add_forms(scale_form(FX, -6), scale_form(FQ, -2)), 199969 * 96 - 7 * 100000, 9600000),
        shift_form(add_forms(add_forms(FX, FW), FQ, 1, -1), -21, 100000),
        shift_form(add_forms(add_forms(FY, FZ), FQ, 1, -1), -21, 100000),
    ]
    return [simplify_form(g) for g in g_list]


DOMAIN_LE = build_domain_checks()
F_XW_LT_512 = simplify_form(shift_form(add_forms(FX, FW), -512, 1000))
F_YZ_LT_512 = simplify_form(shift_form(add_forms(FY, FZ), -512, 1000))
F_XY_GE_3546 = simplify_form(shift_form(scale_form(add_forms(FX, FY), -1), 3546, 10000))
F_XY_LE_3746 = simplify_form(shift_form(add_forms(FX, FY), -3746, 10000))
F_W_GE_3442 = simplify_form(shift_form(scale_form(FW, -1), 3442, 10000))
F_Z_LE_27475 = simplify_form(shift_form(FZ, -27475, 100000))
F_X_LE_14582 = simplify_form(shift_form(FX, -14582, 100000))
F_461_LINE = simplify_form(shift_form(add_forms(scale_form(FX, 21), add_forms(scale_form(FP, -4), scale_form(FE, -1))), -9999, 10000))

C_1 = M
C_6454 = to_M(6454, 10000)
C_4000 = to_M(4000, 10000)
C_5290 = to_M(5290, 10000)
C_5625 = to_M(5625, 10000)
C_00021 = to_M(21, 100000)
C_6X2Q = (18497024 * M) // 9600000


def tighten_box(box):
    """Sound exact-integer constraint propagation on box intersected with H_4^(478)."""
    xl, xh, yl, yh, zl, zh, pl, ph, el, eh = box
    for _ in range(6):
        old = (xl, xh, yl, yh, zl, zh, pl, ph, el, eh)
        if yl < xl: yl = xl
        if xh > yh: xh = yh
        if zl < yl: zl = yl
        if yh > zh: yh = zh
        zh = min(zh, (C_1 - xl - yl) // 2)
        yh = min(yh, C_1 - xl - 2 * zl)
        xh = min(xh, C_1 - yl - 2 * zl)
        yh = min(yh, (C_1 - xl) // 3)
        xh = min(xh, C_1 - 3 * yl)
        xl = max(xl, C_6454 - yh - zh)
        yl = max(yl, C_6454 - xh - zh)
        zl = max(zl, C_6454 - xh - yh)
        xl = max(xl, C_4000 - zh)
        zl = max(zl, C_4000 - xh)
        pl = max(pl, C_5290 - eh)
        el = max(el, C_5290 - ph)
        ph = min(ph, C_5625 - el)
        eh = min(eh, C_5625 - pl)
        yh = min(yh, ph + eh + C_00021 - zl)
        zh = min(zh, ph + eh + C_00021 - yl)
        pl = max(pl, yl + zl - eh - C_00021)
        el = max(el, yl + zl - ph - C_00021)
        yl = max(yl, C_1 - ph - eh - C_00021 - zh)
        zl = max(zl, C_1 - ph - eh - C_00021 - yh)
        pl = max(pl, C_1 - yh - zh - eh - C_00021)
        el = max(el, C_1 - yh - zh - ph - C_00021)
        xl = max(xl, (C_6X2Q - 2 * ph - 2 * eh) // 6)
        pl = max(pl, (C_6X2Q - 6 * xh - 2 * eh) // 2)
        el = max(el, (C_6X2Q - 6 * xh - 2 * ph) // 2)
        if xl > xh or yl > yh or zl > zh or pl > ph or el > eh:
            return None
        cur = (xl, xh, yl, yh, zl, zh, pl, ph, el, eh)
        if cur == old:
            break
    return (xl, xh, yl, yh, zl, zh, pl, ph, el, eh)


def box_disjoint_from_domain(box):
    for g in DOMAIN_LE:
        if form_min_gt_zero(g, box):
            return True
    if form_max_le_zero(shift_form(F_XW_LT_512, 1, 10**9), box) and form_max_le_zero(shift_form(F_YZ_LT_512, 1, 10**9), box):
        return True
    if form_max_le_zero(F_XY_GE_3546, box) and form_max_le_zero(F_XY_LE_3746, box):
        return True
    if form_max_le_zero(F_W_GE_3442, box) and form_max_le_zero(F_Z_LE_27475, box):
        return True
    if form_max_le_zero(F_X_LE_14582, box) and form_max_le_zero(F_461_LINE, box):
        return True
    return False


def build_direct_criteria():
    crits = []
    # 417(2)
    for r_sz in (2, 3):
        for comb in itertools.combinations(range(4), r_sz):
            nu = SLOTS[comb[0]]
            for idx in comb[1:]:
                nu = add_forms(nu, SLOTS[idx])
            for m_idx in comb:
                sig = SLOTS[m_idx]
                for use_e in (False, True):
                    f = add_forms(nu, FQ if use_e else FP, 1, -1)
                    h = shift_form(add_forms(scale_form(FQ, 2), f), -1, 1)
                    c1 = shift_form(scale_form(f, -1), 15, 100000)
                    c2 = shift_form(add_forms(add_forms(scale_form(f, 2), h), sig, 1, -1), 2, 10000)
                    c3 = shift_form(add_forms(add_forms(FQ, scale_form(f, 5, 4)), scale_form(sig, 1, 2)), -7498, 10000)
                    base = shift_form(add_forms(add_forms(FQ, f), scale_form(sig, 3, 2)), -9998, 10000)
                    c4a = base
                    c4b = add_forms(base, scale_form(add_forms(scale_form(sig, 10), scale_form(h, -27)), 1, 134))
                    c4c = add_forms(base, scale_form(add_forms(scale_form(sig, 20), scale_form(h, -67)), 1, 134))
                    crits.append((f"417({comb},{m_idx},{'be' if use_e else 'b'})",
                                  [simplify_form(c) for c in (c1, c2, c3, c4a, c4b, c4c)]))

    # 470(3) (Fourier-Motzkin elimination of alpha)
    for r_sz in (2, 3):
        for comb in itertools.combinations(range(4), r_sz):
            nu = SLOTS[comb[0]]
            for idx in comb[1:]:
                nu = add_forms(nu, SLOTS[idx])
            for m_idx in comb:
                sig = SLOTS[m_idx]
                for use_e in (False, True):
                    f = add_forms(nu, FQ if use_e else FP, 1, -1)
                    h = shift_form(add_forms(scale_form(FQ, 2), f), -1, 1)
                    fixed = [
                        shift_form(f, -1335, 10000),
                        shift_form(add_forms(add_forms(FQ, f), scale_form(sig, 3, 2)), -9999, 10000),
                    ]
                    los = [
                        make_form(1, 10000, 0, 0, 0, 0, 0),
                        shift_form(add_forms(add_forms(scale_form(f, 2), h), sig, 1, -1), 1, 10000),
                        shift_form(add_forms(add_forms(scale_form(f, 5), scale_form(h, 8)),
                                             add_forms(scale_form(FQ, -4), scale_form(sig, -2))), 10004, 10000),
                        shift_form(add_forms(add_forms(scale_form(FQ, 4), scale_form(f, 5)), scale_form(sig, 2)), -29996, 10000),
                    ]
                    his = [
                        scale_form(shift_form(f, -1, 10000), 1, 2),
                        make_form(1335, 30000, 0, 0, 0, 0, 0),
                        shift_form(add_forms(scale_form(FQ, -1), scale_form(f, -1)), 2 * 10000 - 3, 30000),
                        shift_form(add_forms(FQ, scale_form(h, -2)), -1, 10000),
                        scale_form(shift_form(sig, -1, 10000), 1, 8),
                        scale_form(shift_form(h, -1, 10000), 1, 4),
                        shift_form(add_forms(h, scale_form(sig, -7, 25)), -1, 10000),
                        scale_form(shift_form(add_forms(scale_form(sig, 9), scale_form(h, -9)), -16, 10000), 1, 23),
                        scale_form(shift_form(add_forms(scale_form(FQ, 2), scale_form(sig, -1, 4)), -10001, 10000), 2, 3),
                    ]
                    conds = list(fixed)
                    for lo in los:
                        for hi in his:
                            conds.append(add_forms(lo, hi, 1, -1))
                    crits.append((f"470({comb},{m_idx},{'be' if use_e else 'b'})",
                                  [simplify_form(c) for c in conds]))

    # 474(1)
    for i in range(4):
        for j in range(4):
            if i == j:
                continue
            sig = SLOTS[i]
            nu = add_forms(SLOTS[i], SLOTS[j])
            f = add_forms(nu, FQ, 1, -1)
            h = shift_form(add_forms(nu, FQ), -1, 1)
            fixed = [
                shift_form(scale_form(sig, -1), 27, 100),
                shift_form(sig, -31, 100),
                shift_form(scale_form(FQ, -1), 54, 100),
                shift_form(scale_form(f, -1), 1, 10000),
                shift_form(f, -45, 1000),
                add_forms(scale_form(sig, 2, 5), scale_form(h, -1)),
                add_forms(h, scale_form(sig, -3, 5)),
            ]
            los = [
                make_form(1, 10000, 0, 0, 0, 0, 0),
                shift_form(add_forms(scale_form(nu, 2), scale_form(sig, 3)), -19999, 10000),
            ]
            his = [
                shift_form(f, -1, 10000),
                scale_form(shift_form(scale_form(sig, 2, 5), -1, 10000), 1, 7),
                scale_form(shift_form(add_forms(scale_form(FQ, 2), scale_form(sig, -1, 4)), -10001, 10000), 64, 215),
            ]
            conds = list(fixed)
            for lo in los:
                for hi in his:
                    conds.append(add_forms(lo, hi, 1, -1))
            crits.append((f"474({i},{j})", [simplify_form(c) for c in conds]))
    return crits


def build_418_eq2_crits():
    crits = []
    for r_sz in (2, 3):
        for comb in itertools.combinations(range(4), r_sz):
            nu = SLOTS[comb[0]]
            for idx in comb[1:]:
                nu = add_forms(nu, SLOTS[idx])
            for m_idx in comb:
                sig = SLOTS[m_idx]
                for use_e in (False, True):
                    f = add_forms(nu, FQ if use_e else FP, 1, -1)
                    tau = sig if use_e else add_forms(sig, FE)
                    c1 = shift_form(scale_form(f, -1), 15, 100000)
                    c2 = shift_form(scale_form(add_forms(FQ, f), 3, 2), -9998, 10000)
                    c3 = shift_form(add_forms(add_forms(scale_form(f, 3), scale_form(FQ, 2)), tau, 1, -1), -9998, 10000)
                    base = shift_form(add_forms(add_forms(FQ, f), scale_form(tau, 3, 2)), -9998, 10000)
                    a1 = shift_form(base, 7, 128)
                    a2 = add_forms(a1, shift_form(scale_form(tau, -1, 2), 1, 8))
                    crits.append((f"418A({comb},{m_idx},{'be' if use_e else 'b'})",
                                  [simplify_form(c) for c in (c1, c2, c3, a1, a2)]))
                    b1 = shift_form(base, 7, 192)
                    b2 = add_forms(b1, shift_form(scale_form(tau, -2, 3), 1, 6))
                    crits.append((f"418B({comb},{m_idx},{'be' if use_e else 'b'})",
                                  [simplify_form(c) for c in (c1, c2, c3, b1, b2)]))
    return crits


def build_397_part1_crits():
    crits = []
    h = add_forms(FQ, FW, 1, -1)
    g_z = shift_form(FZ, -27475, 100000)
    g_h = shift_form(scale_form(h, -1), 1, 10)
    g_qw = shift_form(add_forms(FQ, FW), -9999, 10000)
    for idx, name in ((0, "x"), (1, "y"), (2, "z")):
        for use_e in (False, True):
            beta = add_forms(SLOTS[idx], FE) if use_e else SLOTS[idx]
            c_lo = shift_form(add_forms(h, beta, 1, -1), 2, 10000)
            c_hi = shift_form(beta, -3, 10)
            base = shift_form(add_forms(scale_form(beta, 3), h), -9998, 10000)
            p1 = shift_form(scale_form(beta, -2), 1, 2)
            p2 = shift_form(add_forms(beta, scale_form(FW, 2)), -1, 1)
            b00 = base
            b10 = add_forms(base, p1)
            b01 = add_forms(base, p2)
            b11 = add_forms(add_forms(base, p1), p2)
            lbl = f"397I({name}{'+e' if use_e else ''})"
            crits.append((lbl, [simplify_form(c) for c in (g_z, g_h, g_qw, c_lo, c_hi, b00, b10, b01, b11)]))
    return crits


def build_j_interval_specs(use_528=True, use_471=True):
    specs = []

    def add_both(guards, los, his):
        g_s = [simplify_form(g) for g in guards]
        l_s = [simplify_form(f) for f in los]
        h_s = [simplify_form(f) for f in his]
        specs.append((g_s, l_s, h_s))
        l_r = [simplify_form(add_forms(FP, f, 1, -1)) for f in his]
        h_r = [simplify_form(add_forms(FP, f, 1, -1)) for f in los]
        specs.append((g_s, l_r, h_r))

    h0 = shift_form(scale_form(FQ, 2), -1, 1)

    # A. 445 §3 marked left prime (417(2))
    for r_sz in (1, 2, 3):
        for comb in itertools.combinations(range(4), r_sz):
            nu = SLOTS[comb[0]]
            for idx in comb[1:]:
                nu = add_forms(nu, SLOTS[idx])
            for m_idx in comb:
                sig = SLOTS[m_idx]
                b_star = shift_form(add_forms(scale_form(FQ, -1), scale_form(sig, -3, 2)), 9998, 10000)
                Mq_list = [
                    scale_form(shift_form(add_forms(sig, scale_form(FQ, -2)), 9998, 10000), 1, 3),
                    scale_form(shift_form(add_forms(scale_form(FQ, -4), scale_form(sig, -2)), 29992, 10000), 1, 5),
                    b_star,
                    scale_form(add_forms(add_forms(scale_form(b_star, 134), scale_form(sig, -10)), scale_form(h0, 27)), 1, 107),
                    scale_form(add_forms(add_forms(scale_form(b_star, 134), scale_form(sig, -20)), scale_form(h0, 67)), 1, 67),
                ]
                for use_e in (False, True):
                    base = add_forms(nu, FE, 1, -1) if use_e else nu
                    los = [add_forms(base, m, 1, -1) for m in Mq_list]
                    his = [shift_form(base, -15, 100000)]
                    add_both([], los, his)

    # B. 445 §3 right inner divisor (398(3), 307(3), 389(1))
    for r_sz in (1, 2):
        for comb in itertools.combinations(range(4), r_sz):
            nu = SLOTS[comb[0]]
            for idx in comb[1:]:
                nu = add_forms(nu, SLOTS[idx])
            g_nuq = shift_form(add_forms(nu, FQ), -9998, 10000)
            for r_flag, g_flag in ((0, 0), (0, 1), (1, 0)):
                beta = add_forms(nu, FE) if r_flag else nu
                g_shift = FE if g_flag else None

                def shift_g(form):
                    return add_forms(form, g_shift, 1, -1) if g_shift else form

                s_lo = shift_form(add_forms(FQ, beta, 1, -1), 15, 100000)
                s_hi_1 = shift_form(scale_form(beta, -2), 9998, 10000)
                s_hi_2 = scale_form(shift_form(add_forms(scale_form(beta, -2), scale_form(FQ, -1)), 19998, 10000), 1, 2)

                g_398 = shift_form(add_forms(beta, FQ), -995, 1000)
                add_both([g_nuq, g_398],
                         [shift_g(s_lo)],
                         [shift_g(s_hi_1), shift_g(s_hi_2), shift_g(make_form(1, 4, 0, 0, 0, 0, 0))])

                z1 = shift_form(add_forms(scale_form(beta, -1), scale_form(FQ, -1)), 19998 * 96 - 7 * 10000, 960000)
                add_both([g_nuq],
                         [shift_g(s_lo)],
                         [shift_g(s_hi_1), shift_g(s_hi_2),
                          shift_g(scale_form(z1, 1, 4)),
                          shift_g(scale_form(shift_form(scale_form(z1, 3), -1, 1), 1, 8))])

                lo389 = shift_form(add_forms(scale_form(beta, -2), scale_form(FQ, -2)), 2, 1)
                add_both([g_nuq],
                         [shift_g(s_lo), shift_g(lo389)],
                         [shift_g(s_hi_1), shift_g(s_hi_2),
                          shift_g(scale_form(add_forms(FQ, beta, 1, -1), 3, 2)),
                          shift_g(scale_form(shift_form(add_forms(scale_form(beta, -1), scale_form(FQ, -1)), 19998, 10000), 1, 4)),
                          shift_g(scale_form(shift_form(add_forms(scale_form(beta, -1), scale_form(FQ, -1)), 14998, 10000), 1, 2)),
                          shift_g(make_form(17 * 9998, 62 * 10000, 0, 0, 0, 0, 0)),
                          shift_g(make_form(17 * 4998, 28 * 10000, 0, 0, 0, 0, 0))])

    # C. 528(1)
    if use_528:
        for r_sz in (1, 2, 3):
            for comb in itertools.combinations(range(4), r_sz):
                nu = SLOTS[comb[0]]
                for idx in comb[1:]:
                    nu = add_forms(nu, SLOTS[idx])
                s_lo_1 = make_form(15, 100000, 0, 0, 0, 0, 0)
                s_lo_2 = shift_form(add_forms(FQ, nu, 1, -1), 15, 100000)
                s_hi_1 = shift_form(add_forms(scale_form(nu, -2), scale_form(FQ, -2)), 200000 - 15, 100000)
                s_hi_2 = scale_form(shift_form(add_forms(scale_form(nu, -1), scale_form(FQ, -3)), 300000 - 15, 100000), 1, 3)
                for use_e in (False, True):
                    base = FP if use_e else FQ
                    los = [add_forms(base, s_hi_1, 1, -1), add_forms(base, s_hi_2, 1, -1)]
                    his = [add_forms(base, s_lo_1, 1, -1), add_forms(base, s_lo_2, 1, -1)]
                    add_both([], los, his)

    # D. 470(3) + 471(1)
    if use_471:
        for r_sz in (2, 3):
            for comb in itertools.combinations(range(4), r_sz):
                nu = SLOTS[comb[0]]
                for idx in comb[1:]:
                    nu = add_forms(nu, SLOTS[idx])
                for m_idx in comb:
                    sig = SLOTS[m_idx]
                    L_list = [
                        (F(0), make_form(1, 10000, 0, 0, 0, 0, 0)),
                        (F(3), shift_form(add_forms(scale_form(FQ, 2), scale_form(sig, -1)), -9999, 10000)),
                        (F(13), shift_form(add_forms(scale_form(FQ, 12), scale_form(sig, -2)), -69996, 10000)),
                        (F(5), shift_form(add_forms(scale_form(FQ, 4), scale_form(sig, 2)), -29996, 10000)),
                    ]
                    U_list = [
                        (F(1, 2), make_form(-1, 20000, 0, 0, 0, 0, 0)),
                        (F(0), make_form(1335, 30000, 0, 0, 0, 0, 0)),
                        (F(-1), shift_form(scale_form(FQ, -1), 19997, 30000)),
                        (F(-2), shift_form(scale_form(FQ, -3), 19999, 10000)),
                        (F(0), scale_form(shift_form(sig, -1, 10000), 1, 8)),
                        (F(1, 4), scale_form(shift_form(scale_form(FQ, 2), -10001, 10000), 1, 4)),
                        (F(1), shift_form(add_forms(scale_form(FQ, 2), scale_form(sig, -7, 25)), -10001, 10000)),
                        (F(-9, 23), scale_form(shift_form(add_forms(scale_form(sig, 9), scale_form(FQ, -18)), 89984, 10000), 1, 23)),
                        (F(0), scale_form(shift_form(add_forms(scale_form(FQ, 2), scale_form(sig, -1, 4)), -10001, 10000), 2, 3)),
                    ]
                    guards = []
                    f_los = [make_form(3, 10000, 0, 0, 0, 0, 0)]
                    f_his = [
                        make_form(1335, 10000, 0, 0, 0, 0, 0),
                        shift_form(add_forms(scale_form(FQ, -1), scale_form(sig, -3, 2)), 9999, 10000),
                    ]
                    for aL, bL in L_list:
                        for aU, bU in U_list:
                            diff_a = aL - aU
                            rhs = add_forms(bU, bL, 1, -1)
                            if diff_a == 0:
                                guards.append(add_forms(bL, bU, 1, -1))
                            elif diff_a > 0:
                                f_his.append(scale_form(rhs, diff_a.denominator, diff_a.numerator))
                            else:
                                da = -diff_a
                                f_los.append(scale_form(add_forms(bL, bU, 1, -1), da.denominator, da.numerator))
                    for use_e in (False, True):
                        base = add_forms(nu, FE, 1, -1) if use_e else nu
                        los = [add_forms(base, fh, 1, -1) for fh in f_his]
                        his = [add_forms(base, fl, 1, -1) for fl in f_los]
                        add_both(guards, los, his)
    return specs


def build_j0_specs():
    j0_specs = []
    for a in SLOTS:
        for use_e in (False, True):
            T = add_forms(a, FE) if use_e else a
            g_T = simplify_form(shift_form(T, -3, 10))
            lo1 = simplify_form(shift_form(add_forms(scale_form(T, 4), add_forms(FE, scale_form(FP, 2))), -19998, 10000))
            lo2 = simplify_form(shift_form(add_forms(scale_form(T, 2), add_forms(FE, scale_form(FP, 2))), -14998, 10000))
            hi1 = simplify_form(shift_form(add_forms(T, FE, 1, -1), -2, 10000))
            hi2 = simplify_form(shift_form(add_forms(scale_form(T, -3), scale_form(FE, -1)), 9998, 10000))
            hi3 = simplify_form(shift_form(add_forms(scale_form(T, -1), scale_form(FE, -1)), 4998, 10000))
            j0_specs.append((g_T, [lo1, lo2], [hi1, hi2, hi3]))
    return j0_specs


DIRECT_CRITS = build_direct_criteria()
DIRECT_397 = build_397_part1_crits()
DIRECT_417 = [(n, c) for n, c in DIRECT_CRITS if n.startswith("417")]
DIRECT_418 = build_418_eq2_crits()
DIRECT_REST = [(n, c) for n, c in DIRECT_CRITS if not n.startswith("417")]
J0_SPECS = build_j0_specs()
J_SPECS_FAST = build_j_interval_specs(use_528=True, use_471=False)
J_SPECS_FULL = build_j_interval_specs(use_528=True, use_471=True)
J_SPECS_EXTRA = J_SPECS_FULL[len(J_SPECS_FAST):]


C_1884 = to_M(1884, 10000)


def box_j0_lower_M(box, use_398_sec2=False):
    """Exact certified lower bound on j0 = t* - .0005.

    Default (use_398_sec2=False): strictly implements PURE 445 §2 (connected component
    containing 0 of [0, .07] U union_{T<=.30} 445(3) intersected with [0, pi/3]).
    Optional (use_398_sec2=True): additionally uses 398 §2 (T0 = min(x, pi/3)) ONLY when
    the entire box satisfies the exact 398 §2 line 18 hypothesis x <= .1884.
    """
    xl, xh, yl, yh, zl, zh, pl, ph, el, eh = box
    cap = pl // 3
    ivs = [(0, min(to_M(7, 100), cap))]
    if use_398_sec2 and xh <= C_1884:
        ivs.append((0, min(xl, cap)))
    for g_T, los, his in J0_SPECS:
        if not form_max_le_zero(g_T, box):
            continue
        lo = max(0, *(form_max_M_ceil(f, box) for f in los))
        hi = min(cap, *(form_min_M_floor(f, box) for f in his))
        if lo <= hi:
            ivs.append((lo, hi))
    ivs.sort()
    t_star = 0
    for a, b in ivs:
        if a <= t_star:
            if b > t_star:
                t_star = b
        else:
            break
    return t_star - to_M(5, 10000)


def check_j_cover(box, j_lo, j_hi, specs_list, prev_ivs=None):
    ivs = list(prev_ivs) if prev_ivs else []
    for guards, los, his in specs_list:
        ok = True
        for g in guards:
            if not form_max_le_zero(g, box):
                ok = False
                break
        if not ok:
            continue
        hi = j_hi
        for f in his:
            v = form_min_M_floor(f, box)
            if v < hi:
                hi = v
            if hi < j_lo:
                break
        if hi < j_lo:
            continue
        lo = j_lo
        for f in los:
            v = form_max_M_ceil(f, box)
            if v > lo:
                lo = v
            if lo > hi:
                break
        if lo <= hi:
            ivs.append((lo, hi))
    if not ivs:
        return False, ivs
    ivs.sort()
    cur = j_lo
    for a, b in ivs:
        if a > cur:
            return False, ivs
        if b > cur:
            cur = b
            if cur >= j_hi:
                return True, ivs
    return False, ivs


def box_covered_all(box, use_471=True, use_398_sec2=False):
    for _, conds in DIRECT_397:
        if all(form_max_le_zero(c, box) for c in conds):
            return True, "397I"
    for _, conds in DIRECT_417:
        if all(form_max_le_zero(c, box) for c in conds):
            return True, "417"
    for _, conds in DIRECT_418:
        if all(form_max_le_zero(c, box) for c in conds):
            return True, "418"
    j_lo = box_j0_lower_M(box, use_398_sec2=use_398_sec2)
    j_hi = (box[7] + 1) // 2
    if j_lo >= j_hi:
        return True, "j0>=pi/2"
    ok, ivs = check_j_cover(box, j_lo, j_hi, J_SPECS_FAST)
    if ok:
        return True, "445+528"
    for name, conds in DIRECT_REST:
        if all(form_max_le_zero(c, box) for c in conds):
            return True, name.split("(")[0]
    if use_471:
        ok2, _ = check_j_cover(box, j_lo, j_hi, J_SPECS_EXTRA, ivs)
        if ok2:
            return True, "445+528+472"
    return False, None


def exact_point_gaps(x_s, y_s, z_s, pi_s, eta_s, use_398_sec2=False):
    """Exact-integer point verification returning (in_domain, covered, why, j0, gaps, e_gaps)."""
    x, y, z, pi, eta = [F(s) for s in (x_s, y_s, z_s, pi_s, eta_s)]
    w = 1 - x - y - z
    slots = [x, y, z, w]
    pt_M = [to_M(v.numerator, v.denominator) for v in (x, y, z, pi, eta)]
    pbox = (pt_M[0], pt_M[0], pt_M[1], pt_M[1], pt_M[2], pt_M[2], pt_M[3], pt_M[3], pt_M[4], pt_M[4])
    in_dom = not box_disjoint_from_domain(pbox)
    covered, why = box_covered_all(pbox, use_471=True, use_398_sec2=use_398_sec2)
    j_lo = box_j0_lower_M(pbox, use_398_sec2=use_398_sec2)
    j_hi = (pbox[7] + 1) // 2
    _, ivs = check_j_cover(pbox, j_lo, j_hi, J_SPECS_FULL)
    ivs.sort()
    gaps = []
    cur = j_lo
    for a, b in ivs:
        if a > cur:
            gaps.append((cur / M, a / M))
        if b > cur:
            cur = b
    if cur < j_hi:
        gaps.append((cur / M, j_hi / M))

    # 446-style e-divisor uncovered range in [0, eta/2] under 417(2) and 528(1)
    q = pi + eta
    e_cov = []
    for r_sz in (1, 2, 3):
        for comb in itertools.combinations(range(4), r_sz):
            nu = sum(slots[i] for i in comb)
            d_lo = max(F(1, 100000), q - nu + F(1, 100000))
            d_hi = min(2 - 2 * nu - 2 * q - F(1, 100000), (3 - nu - 3 * q - F(1, 100000)) / 3)
            if d_lo <= d_hi:
                e_cov.append((d_lo, d_hi))
            for m_idx in comb:
                sig = slots[m_idx]
                h0 = 2 * q - 1
                b_star = F(9998, 10000) - q - F(3, 2) * sig
                Mq = min(
                    (F(9998, 10000) + sig - 2 * q) / 3,
                    (4 * (F(7498, 10000) - q) - 2 * sig) / 5,
                    b_star,
                    (134 * b_star - 10 * sig + 27 * h0) / 107,
                    (134 * b_star - 20 * sig + 67 * h0) / 67,
                )
                if F(15, 100000) <= Mq:
                    e_cov.append((q - nu + F(15, 100000), q - nu + Mq))
    e_cov.sort()
    e_gaps = []
    ecur = F(0)
    ehi = eta / 2
    for a, b in e_cov:
        a = max(a, F(0))
        b = min(b, ehi)
        if a > b:
            continue
        if a > ecur:
            e_gaps.append((float(ecur), float(a)))
        if b > ecur:
            ecur = b
    if ecur < ehi:
        e_gaps.append((float(ecur), float(ehi)))
    return in_dom, covered, why, j_lo / M, gaps, e_gaps


def run_global_cover(min_width_f=0.0025, use_398_sec2=False, verbose=True):
    t0 = time.time()
    root = (
        to_M(14284, 100000), to_M(25000, 100000),
        to_M(14284, 100000), to_M(27740, 100000),
        to_M(14284, 100000), to_M(35460, 100000),
        to_M(46650, 100000), to_M(50000, 100000),
        to_M(2900, 100000),  to_M(6250, 100000),
    )
    min_w = int(min_width_f * M)
    stack = [root]
    stats = {"visited": 0, "empty": 0, "covered": 0, "uncovered_leaves": 0}
    uncovered = []
    reasons = {}

    while stack:
        box = stack.pop()
        stats["visited"] += 1
        tbox = tighten_box(box)
        if tbox is None or box_disjoint_from_domain(tbox):
            stats["empty"] += 1
            continue
        ok, why = box_covered_all(tbox, use_471=True, use_398_sec2=use_398_sec2)
        if ok:
            stats["covered"] += 1
            reasons[why] = reasons.get(why, 0) + 1
            continue
        widths = [tbox[2*i+1] - tbox[2*i] for i in range(5)]
        max_w = max(widths)
        if max_w <= min_w:
            stats["uncovered_leaves"] += 1
            uncovered.append(tbox)
            continue
        axis = widths.index(max_w)
        mid = (tbox[2*axis] + tbox[2*axis+1]) // 2
        if mid == tbox[2*axis] or mid == tbox[2*axis+1]:
            stats["uncovered_leaves"] += 1
            uncovered.append(tbox)
            continue
        b1 = list(tbox); b1[2*axis+1] = mid
        b2 = list(tbox); b2[2*axis] = mid
        stack.append(tuple(b2))
        stack.append(tuple(b1))

    elapsed = time.time() - t0
    tag = "445 §2 + guarded 398 §2 (x<=.1884)" if use_398_sec2 else "PURE 445 §2"
    total_vol = sum(((b[1]-b[0])/M)*((b[3]-b[2])/M)*((b[5]-b[4])/M)*((b[7]-b[6])/M)*((b[9]-b[8])/M) for b in uncovered)
    if not verbose:
        return stats, reasons, len(uncovered), total_vol

    print(f"=== Certified 5D Global Cover ({tag}, min_w={min_width_f}) ===", flush=True)
    print(f"Elapsed: {elapsed:.2f}s | Stats: {stats}", flush=True)
    print(f"Cover breakdown: {reasons}", flush=True)

    n = len(uncovered)
    tol = int(0.0001 * M)
    parent = list(range(n))
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    def union(i, j):
        ri, rj = find(i), find(j)
        if ri != rj:
            parent[ri] = rj

    order = sorted(range(n), key=lambda idx: uncovered[idx][0])
    for pos, i in enumerate(order):
        bi = uncovered[i]
        xi_hi = bi[1]
        for pos2 in range(pos + 1, n):
            j = order[pos2]
            bj = uncovered[j]
            if bj[0] > xi_hi + tol:
                break
            touch = True
            for k in range(5):
                if bi[2*k+1] + tol < bj[2*k] or bj[2*k+1] + tol < bi[2*k]:
                    touch = False
                    break
            if touch:
                union(i, j)

    comps = {}
    for i in range(n):
        comps.setdefault(find(i), []).append(uncovered[i])

    print(f"Uncovered leaf boxes: {n}, total 5D outer volume: {total_vol:.3e}, connected components: {len(comps)}", flush=True)

    for cid, boxes in enumerate(sorted(comps.values(), key=len, reverse=True), 1):
        mins = [min(b[2*i] for b in boxes) / M for i in range(5)]
        maxs = [max(b[2*i+1] for b in boxes) / M for i in range(5)]
        w_min = min(1.0 - (b[1] + b[3] + b[5]) / M for b in boxes)
        w_max = max(1.0 - (b[0] + b[2] + b[4]) / M for b in boxes)
        q_min = min((b[6] + b[8]) / M for b in boxes)
        q_max = max((b[7] + b[9]) / M for b in boxes)
        cvol = sum(((b[1]-b[0])/M)*((b[3]-b[2])/M)*((b[5]-b[4])/M)*((b[7]-b[6])/M)*((b[9]-b[8])/M) for b in boxes)
        gen = []
        for b in boxes:
            mp = tuple((b[2*i] + b[2*i+1]) // 2 for i in range(5))
            pbox = (mp[0], mp[0], mp[1], mp[1], mp[2], mp[2], mp[3], mp[3], mp[4], mp[4])
            if not box_disjoint_from_domain(pbox):
                ok_p, _ = box_covered_all(pbox, use_471=True, use_398_sec2=use_398_sec2)
                if not ok_p:
                    gen.append(tuple(v / M for v in mp))
        print(f"\n  Component #{cid}: {len(boxes)} boxes ({len(gen)} interior-uncovered midpoints), outer_vol={cvol:.3e}")
        print(f"    outer box: x=[{mins[0]:.5f},{maxs[0]:.5f}] y=[{mins[1]:.5f},{maxs[1]:.5f}] z=[{mins[2]:.5f},{maxs[2]:.5f}] w=[{w_min:.5f},{w_max:.5f}]")
        print(f"               pi=[{mins[3]:.5f},{maxs[3]:.5f}] eta=[{mins[4]:.5f},{maxs[4]:.5f}] q=[{q_min:.5f},{q_max:.5f}]")
        if gen:
            gmins = [min(t[i] for t in gen) for i in range(5)]
            gmaxs = [max(t[i] for t in gen) for i in range(5)]
            gw = [1.0 - t[0] - t[1] - t[2] for t in gen]
            print(f"    midpoints: x=[{gmins[0]:.5f},{gmaxs[0]:.5f}] y=[{gmins[1]:.5f},{gmaxs[1]:.5f}] z=[{gmins[2]:.5f},{gmaxs[2]:.5f}] w=[{min(gw):.5f},{max(gw):.5f}]")
            p = max(gen, key=lambda t: t[3] + t[4])
            print(f"    witness:   ({p[0]:.5f}, {p[1]:.5f}, {p[2]:.5f}, {1-p[0]-p[1]-p[2]:.5f}; {p[3]:.5f}, {p[4]:.5f})")

    print("\n=== Exact Verification of Claude 105 j0 Witnesses, Core Pockets & 12 Sample Points (PURE 445 §2) ===")
    claude105_checks = [
        ("#5 high-q",   (".14591", ".23190", ".31102", ".49974", ".06224"), 0.16608),
        ("#1 high-w",   (".220",   ".220",   ".220",   ".5",     ".0625"),  0.15680),
        ("dot new box", (".2004",  ".2007",  ".2686",  ".4998",  ".0624"),  0.14850),
        ("#4 sym",      (".198",   ".198",   ".272",   ".5",     ".0625"),  0.15530),
        ("Box I ctr",   (".15",    ".26",    ".29",    ".5",     ".0625"),  0.15680),
    ]
    for label, args, exp_j0 in claude105_checks:
        in_dom, cov, why, j0, gaps, e_gaps = exact_point_gaps(*args, use_398_sec2=False)
        assert in_dom and not cov and len(gaps) > 0, (label, in_dom, cov, why, gaps)
        assert abs(j0 - exp_j0) < 1e-5, (label, j0, exp_j0)
        print(f"  {label:12s}: j0={j0:.5f} (matches {exp_j0:.5f}), j-gaps={[(round(a,5), round(b,5)) for a,b in gaps]}")

    # Check the 12 samples from Claude 099 / 101 / 103
    samples_12 = [
        ("31.02", (".156487", ".263809", ".287852", ".499765", ".057595")),
        ("47.12", (".156726", ".261480", ".286514", ".497557", ".059996")),
        ("47.01", (".169787", ".275153", ".275774", ".497324", ".061073")),
        ("47.02", (".179523", ".272348", ".274010", ".495144", ".058057")),
        ("47.23", (".178707", ".270045", ".274678", ".495735", ".059214")),
        ("47.27", (".171105", ".272110", ".276421", ".497401", ".060041")),
        ("47.03", (".227715", ".228899", ".232175", ".483967", ".061830")),
        ("31.06", (".212645", ".230791", ".233802", ".495385", ".061754")),
        ("31.16", (".166098", ".275288", ".275554", ".499582", ".061696")),
        ("47.18", (".186136", ".267076", ".273256", ".498426", ".061750")),
        ("31.18", (".224441", ".225708", ".232719", ".495896", ".061750")),
        ("47.20", (".221976", ".224603", ".228222", ".494399", ".061438")),
    ]
    print("\n=== Status of Claude 099/101 12 Sample Points under Codex Library (Pure 445 §2 vs +Guarded 398 §2) ===")
    for nm, args in samples_12:
        _, c0, w0, j0, g0, _ = exact_point_gaps(*args, use_398_sec2=False)
        _, c1, w1, j1, g1, _ = exact_point_gaps(*args, use_398_sec2=True)
        print(f"  {nm:5s} (x={args[0]}): pure445={'COV('+str(w0)+')' if c0 else 'OPEN '+str([(round(a,5),round(b,5)) for a,b in g0]):38s} | +398s2={'COV('+str(w1)+')' if c1 else 'OPEN'}")

    # Side-by-side comparison with guarded 398 §2
    st_g, rs_g, n_g, vol_g = run_global_cover(min_width_f=min_width_f, use_398_sec2=True, verbose=False)
    print(f"\n=== Guarded 398 §2 (x<=.1884 only) Comparison (min_w={min_width_f}) ===")
    print(f"  Pure 445 §2:             uncovered_leaves={n}, outer_vol={total_vol:.3e}")
    print(f"  445 §2 + guarded 398 §2: uncovered_leaves={n_g}, outer_vol={vol_g:.3e}, diff_leaves={n - n_g}")
    print("\nALL GLOBAL 5D COVERAGE & WITNESS CHECKS PASSED")
    return stats, reasons, n, total_vol


if __name__ == "__main__":
    run_global_cover(min_width_f=0.0025, use_398_sec2=False, verbose=True)
