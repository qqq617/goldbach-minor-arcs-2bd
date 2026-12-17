r"""Phase 2 (Corrected in Phase 7) exact-integer 5D zoom (adding 476(1)) and exact-Fraction
classification (476(1), 530(1), truncated-Mobius M_{F0}(b) support check, and e-divisor spectra)
for all 6 pockets of H_4^(478) \cap {w < .3546} under PURE 445 §2 (NO unguarded t* raise).

Errata (Phase 7, addressing Claude 105/106 & dot):
  - Inherits fixed pure 445 §2 box_j0_lower_M from global_5d_cover.py.
  - Retracts the invalid 3-prime-b exclusion (`3 * min_g <= pi`) that conflated
    445(4)'s P^-(b) > z_0 with P^-(b) > A^{j0}; explicitly verifies truncated-Mobius
    M_{F0}(b) != 0 counterexamples for both 3-prime and 4-prime b.

Standalone (Python 3.10+ stdlib + sibling global_5d_cover.py; zero imports from goldbach-minor-arcs-2bd).
Usage:
  python -B -X utf8 -W error collab/antigravity/scripts/global_5d_zoom.py              # ~2s: exact witness/476/530/M_F0 audit
  python -B -X utf8 -W error collab/antigravity/scripts/global_5d_zoom.py --full-zoom  # ~5m: full certified 5D zooms on Comp #6,#5,#4
"""
from fractions import Fraction as F
from pathlib import Path
import itertools
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
from global_5d_cover import (
    M, to_M, SLOTS, FP, FE, FQ,
    add_forms, scale_form, shift_form, simplify_form,
    form_max_le_zero, tighten_box, box_disjoint_from_domain, box_j0_lower_M,
    DIRECT_397, DIRECT_417, DIRECT_418, DIRECT_REST,
    J_SPECS_FAST, J_SPECS_EXTRA, J_SPECS_FULL, check_j_cover, exact_point_gaps,
)


def build_476_j_specs():
    """Precompile 476(1) (ShortRightCriterion) on 1-, 2-, 3-slot U, t in {D, De, V, Ve}."""
    specs = []

    def add_both(guards, los, his):
        g_s = [simplify_form(g) for g in guards]
        l_s = [simplify_form(f) for f in los]
        h_s = [simplify_form(f) for f in his]
        specs.append((g_s, l_s, h_s))
        l_r = [simplify_form(add_forms(FP, f, 1, -1)) for f in his]
        h_r = [simplify_form(add_forms(FP, f, 1, -1)) for f in los]
        specs.append((g_s, l_r, h_r))

    for r_sz in (1, 2, 3):
        for comb in itertools.combinations(range(4), r_sz):
            nu = SLOTS[comb[0]]
            for idx in comb[1:]:
                nu = add_forms(nu, SLOTS[idx])
            g_nuq = shift_form(add_forms(nu, FQ), -(100000 - 15), 100000)
            s_lo1 = shift_form(add_forms(FQ, nu, 1, -1), 15, 100000)
            s_lo2 = scale_form(
                shift_form(add_forms(scale_form(nu, -1), scale_form(FQ, -1)), 100015, 100000),
                25, 18,
            )
            s_hi1 = shift_form(add_forms(FQ, nu, 1, -1), 13360 - 15, 100000)
            s_hi2 = shift_form(scale_form(nu, -1), 2 * 100000 - 3 * 15, 300000)
            s_his = [s_hi1, s_hi2]
            for i in (0, 1):
                for j in (0, 1):
                    den = 6 - 3 * i + j
                    c0_num = (2 + j) * 200000 - i * 100000 - 30
                    f_num = shift_form(
                        add_forms(scale_form(nu, -(1 + 2 * j)), scale_form(FQ, -1)),
                        c0_num, 200000,
                    )
                    s_his.append(scale_form(f_num, 1, den))
            for use_e in (False, True):
                if use_e:
                    los = [add_forms(f, FE, 1, -1) for f in (s_lo1, s_lo2)]
                    his = [add_forms(f, FE, 1, -1) for f in s_his]
                else:
                    los = [s_lo1, s_lo2]
                    his = s_his
                add_both([g_nuq], los, his)
    return specs


J_SPECS_476 = build_476_j_specs()
J_SPECS_ALL = J_SPECS_FULL + J_SPECS_476


def box_covered_with_476(box, use_398_sec2=False):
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
    ok2, ivs2 = check_j_cover(box, j_lo, j_hi, J_SPECS_EXTRA, ivs)
    if ok2:
        return True, "445+528+472"
    ok3, _ = check_j_cover(box, j_lo, j_hi, J_SPECS_476, ivs2)
    if ok3:
        return True, "445+528+472+476"
    return False, None


def truncated_mobius_squarefree(prime_exps, f0_exp):
    """Exact truncated Mobius sum M_{F0}(b) = sum_{l0 | b, log_A l0 <= f0_exp} mu(l0)
    for squarefree b = prod p_i with log_A p_i = prime_exps[i].
    """
    total = 0
    k = len(prime_exps)
    for r in range(k + 1):
        sign = -1 if (r % 2 == 1) else 1
        for comb in itertools.combinations(prime_exps, r):
            if sum(comb) <= f0_exp:
                total += sign
    return total


def verify_truncated_mobius_counterexamples():
    """Verify Claude 105/106 & dot counterexamples proving 445(4) does NOT exclude
    3-prime or 4-prime b support (since 445(4) only requires P^-(b) > z_0, not > A^{j0}).
    """
    # Counterexample 1: 3-prime b = p1 p2 p3 hitting Box I gap [.19990, .20015] via D = p1 p2 = .20
    exps_3p = [F(1, 10), F(1, 10), F(3, 10)]
    f0_box1 = F(1568, 10000)
    m_3p = truncated_mobius_squarefree(exps_3p, f0_box1)
    assert sum(exps_3p) == F(1, 2) and max(exps_3p) < F(1, 2) - f0_box1
    assert m_3p == -1  # 1 - 1 - 1 = -1 != 0!

    # Counterexample 2 (dot, Claude 106 §1): 4-prime b = p1 p2 p3 V_b with p_i ~ .073333, V_b = .28, F0 = .157
    exps_4p = [F(11, 150), F(11, 150), F(11, 150), F(28, 100)]
    f0_dot = F(157, 1000)
    m_4p = truncated_mobius_squarefree(exps_4p, f0_dot)
    assert sum(exps_4p) == F(1, 2) and max(exps_4p) < F(1, 2) - f0_dot
    assert m_4p == 1  # 1 - 3 + 3 = +1 != 0!
    print("=== Truncated-Mobius M_{F0}(b) Multi-Prime Support Check (445(4) Correction) ===")
    print(f"  3-prime b (.10,.10,.30) at F0=.1568: M_F0(b) = {m_3p} != 0 (NOT excluded by 445(4))")
    print(f"  4-prime b (.07333x3,.28) at F0=.1570 (dot): M_F0(b) = {m_4p} != 0 (NOT excluded by 445(4))")


def check_530_eq1(q, nu, x, rho_l, rho_r, margin=F(15, 100000)):
    f = nu - rho_l
    h = 2 * q + f - 1
    sig = x + rho_r
    return min(
        f - margin,
        F(1336, 10000) - f - margin,
        x - 2 * f - margin,
        F(2, 3) - (q + f) - margin,
        25 * h - 7 * sig - margin,
        sig - (2 * f + h) - margin,
        q - 2 * h - margin,
        1 - (q + f + F(3, 2) * sig + h / 2) - margin,
        F(3, 4) - (q + F(5, 4) * f + sig / 2 + h / 2) - margin,
    )


def verify_all_six_pockets():
    verify_truncated_mobius_counterexamples()
    pockets = [
        ("Comp #1 high-w (.220,.220,.220,.340;.5,.0625)", (".220", ".220", ".220", ".5", ".0625")),
        ("Comp #1 mid-w  (.226,.226,.226,.322;.5,.0625)", (".226", ".226", ".226", ".5", ".0625")),
        ("Comp #2 corner (.175,.275,.275,.275;.5,.0625)", (".175", ".275", ".275", ".5", ".0625")),
        ("Comp #3 Box I  (.150,.260,.290,.300;.5,.0625)", (".15", ".26", ".29", ".5", ".0625")),
        ("Comp #4 sym    (.198,.198,.272,.332;.5,.0625)", (".198", ".198", ".272", ".5", ".0625")),
        ("Comp #4 high-q (.19735,.19735,.26573,.33958;.49967,.06198)", (".19735", ".19735", ".26573", ".49967", ".06198")),
        ("Comp #4 dot    (.2004,.2007,.2686,.3303;.4998,.0624)", (".2004", ".2007", ".2686", ".4998", ".0624")),
        ("Comp #5 high-q (.14591,.23190,.31102,.31117;.49974,.06224)", (".14591", ".23190", ".31102", ".49974", ".06224")),
        ("Comp #6 high-q (.14407,.20217,.32688,.32688;.49076,.06243)", (".14407", ".20217", ".32688", ".49076", ".06243")),
    ]
    print("\n=== Exact Verification of All 6 Pockets under PURE 445 §2 (incl. 476(1) & 530(1)) ===")
    for label, coords in pockets:
        x, y, z, pi, eta = [F(s) for s in coords]
        w = 1 - x - y - z
        q = pi + eta
        slots = [x, y, z, w]
        pt_M = [to_M(v.numerator, v.denominator) for v in (x, y, z, pi, eta)]
        pbox = (pt_M[0], pt_M[0], pt_M[1], pt_M[1], pt_M[2], pt_M[2], pt_M[3], pt_M[3], pt_M[4], pt_M[4])
        in_dom = not box_disjoint_from_domain(pbox)
        cov_476, why_476 = box_covered_with_476(pbox, use_398_sec2=False)
        _, _, _, j0, gaps, e_gaps = exact_point_gaps(*coords, use_398_sec2=False)
        assert in_dom and not cov_476 and len(gaps) > 0, (label, in_dom, cov_476, why_476, gaps)

        # Best 530(1) slack across all 2-prime midpoints (note: 530(1) applies only to 2-prime b=p1*p2)
        worst_530 = []
        for a, b in gaps:
            p1 = F(int(round((a + b) / 2 * 100000)), 100000)
            p2 = pi - p1
            best = F(-999)
            for r_sz in (1, 2, 3):
                for comb in itertools.combinations(range(4), r_sz):
                    nu = sum(slots[i] for i in comb)
                    for m_idx in comb:
                        px = slots[m_idx]
                        rfacts = (p1, p2, eta)
                        for assign in itertools.product((0, 1, 2), repeat=3):
                            rho_l = sum(rfacts[k] for k in range(3) if assign[k] == 0)
                            rho_r = sum(rfacts[k] for k in range(3) if assign[k] == 1)
                            f_val = nu - rho_l
                            if not all(rfacts[k] > f_val + F(1, 10000) for k in range(3) if assign[k] == 1):
                                continue
                            sl = check_530_eq1(q, nu, px, rho_l, rho_r)
                            if sl > best:
                                best = sl
            assert best < 0, f"Unexpected 530(1) hit at {label}: {float(best)}"
            worst_530.append(round(float(best), 5))
        print(f"  {label}:")
        print(f"    in_dom={in_dom}, cov(with 476)={cov_476}, pure445_j0={j0:.5f}")
        print(f"    j-gaps={[(round(a,5), round(b,5)) for a,b in gaps]}, best_530_slack(2p)={worst_530}, e-gaps={[(round(a,5), round(b,5)) for a,b in e_gaps]}")
    print("ALL 6-POCKET EXACT WITNESS / 476(1) / 530(1) / M_F0 CHECKS PASSED")


def zoom_box(name, bounds_1e5, min_width_f):
    t0 = time.time()
    root = tuple(to_M(v, 100000) for v in bounds_1e5)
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
        ok, why = box_covered_with_476(tbox)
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
    vol = sum(((b[1]-b[0])/M)*((b[3]-b[2])/M)*((b[5]-b[4])/M)*((b[7]-b[6])/M)*((b[9]-b[8])/M) for b in uncovered)
    gen = []
    for b in uncovered:
        mp = tuple((b[2*i] + b[2*i+1]) // 2 for i in range(5))
        pbox = (mp[0], mp[0], mp[1], mp[1], mp[2], mp[2], mp[3], mp[3], mp[4], mp[4])
        if not box_disjoint_from_domain(pbox) and not box_covered_with_476(pbox)[0]:
            gen.append(tuple(v / M for v in mp))
    print(f"\n=== ZOOM {name} (min_w={min_width_f}, elapsed={elapsed:.2f}s) ===")
    print(f"  Stats: {stats} | Reasons: {reasons}")
    print(f"  Uncovered leaves: {len(uncovered)} (interior midpoints: {len(gen)}), outer_vol={vol:.3e}")
    if gen:
        gmins = [min(t[i] for t in gen) for i in range(5)]
        gmaxs = [max(t[i] for t in gen) for i in range(5)]
        gw = [1 - t[0] - t[1] - t[2] for t in gen]
        gq = [t[3] + t[4] for t in gen]
        print(f"  interior core: x=[{gmins[0]:.5f},{gmaxs[0]:.5f}] y=[{gmins[1]:.5f},{gmaxs[1]:.5f}] z=[{gmins[2]:.5f},{gmaxs[2]:.5f}] w=[{min(gw):.5f},{max(gw):.5f}] pi=[{gmins[3]:.5f},{gmaxs[3]:.5f}] eta=[{gmins[4]:.5f},{gmaxs[4]:.5f}] q=[{min(gq):.5f},{max(gq):.5f}]")
        p = max(gen, key=lambda t: t[3] + t[4])
        print(f"  highest-q witness: ({p[0]:.5f}, {p[1]:.5f}, {p[2]:.5f}, {1-p[0]-p[1]-p[2]:.5f}; {p[3]:.5f}, {p[4]:.5f})")


if __name__ == "__main__":
    verify_all_six_pockets()
    if "--full-zoom" in sys.argv:
        zoom_box("Component #6", (14284, 14710, 18900, 21020, 32090, 33410, 48530, 49800, 5830, 6250), 0.0002)
        zoom_box("Component #5", (14284, 15795, 22270, 24170, 30270, 31430, 48320, 50000, 5830, 6250), 0.0008)
        zoom_box("Component #4", (18485, 20385, 19115, 20805, 26180, 28465, 48950, 50000, 5410, 6250), 0.0012)
