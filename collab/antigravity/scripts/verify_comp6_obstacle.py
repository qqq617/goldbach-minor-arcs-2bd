r"""Exact algebraic verification proving Component #6 is a genuine zero-margin (m0 -> 0)
5D obstacle RELATIVE TO THE SPECIFIED CODEX CRITERION LIBRARY
(391, 397I, 417(2), 418(2), 445, 457, 461, 470(3), 471(1), 472(1)-(2), 474(1), 476(1), 528(1)),
tested under BOTH pure 445 §2 j0 (default) AND guarded 398 §2 (x <= .1884).

Standalone (Python 3.10+ stdlib + sibling global_5d_cover.py & global_5d_zoom.py).
Usage:
  python -B -X utf8 -W error collab/antigravity/scripts/verify_comp6_obstacle.py
  python -B -X utf8 -W error collab/antigravity/scripts/verify_comp6_obstacle.py --full-zoom
"""
from fractions import Fraction as F
from pathlib import Path
import itertools
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
from global_5d_cover import (
    M, to_M, SLOTS, FP, FE, FQ,
    make_form, add_forms, scale_form, shift_form, simplify_form,
    form_max_le_zero, tighten_box, box_disjoint_from_domain, box_j0_lower_M,
    DIRECT_397, DIRECT_417, DIRECT_418, DIRECT_REST, J_SPECS_FULL, check_j_cover,
)
from global_5d_zoom import J_SPECS_476


def build_tight_470_direct(m0_num, m0_den):
    crits = []
    m = F(m0_num, m0_den)
    c_lam = F(1336, 10000) - m
    c_1m = 1 - m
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
                        shift_form(f, -c_lam.numerator, c_lam.denominator),
                        shift_form(add_forms(add_forms(FQ, f), scale_form(sig, 3, 2)), -c_1m.numerator, c_1m.denominator),
                    ]
                    los = [
                        make_form(m.numerator, m.denominator, 0, 0, 0, 0, 0),
                        shift_form(add_forms(add_forms(scale_form(f, 2), h), sig, 1, -1), m.numerator, m.denominator),
                        shift_form(add_forms(add_forms(scale_form(f, 5), scale_form(h, 8)),
                                             add_forms(scale_form(FQ, -4), scale_form(sig, -2))),
                                   (1 + 4 * m).numerator, (1 + 4 * m).denominator),
                        shift_form(add_forms(add_forms(scale_form(FQ, 4), scale_form(f, 5)), scale_form(sig, 2)),
                                   (-3 + 4 * m).numerator, (-3 + 4 * m).denominator),
                    ]
                    his = [
                        scale_form(shift_form(f, -m.numerator, m.denominator), 1, 2),
                        make_form((c_lam / 3).numerator, (c_lam / 3).denominator, 0, 0, 0, 0, 0),
                        shift_form(add_forms(scale_form(FQ, -1), scale_form(f, -1)), (F(2, 3) - m).numerator, (F(2, 3) - m).denominator),
                        shift_form(add_forms(FQ, scale_form(h, -2)), -m.numerator, m.denominator),
                        scale_form(shift_form(sig, -m.numerator, m.denominator), 1, 8),
                        scale_form(shift_form(h, -m.numerator, m.denominator), 1, 4),
                        shift_form(add_forms(h, scale_form(sig, -7, 25)), -m.numerator, m.denominator),
                        scale_form(shift_form(add_forms(scale_form(sig, 9), scale_form(h, -9)), -(16 * m).numerator, (16 * m).denominator), 1, 23),
                        scale_form(shift_form(add_forms(scale_form(FQ, 2), scale_form(sig, -1, 4)), (-1 - m).numerator, (-1 - m).denominator), 2, 3),
                    ]
                    conds = list(fixed)
                    for lo in los:
                        for hi in his:
                            conds.append(add_forms(lo, hi, 1, -1))
                    crits.append((f"470_tight({comb},{m_idx},{'be' if use_e else 'b'})",
                                  [simplify_form(c) for c in conds]))
    return crits


def build_tight_j_specs(m0_num, m0_den):
    specs = []
    m = F(m0_num, m0_den)

    def add_both(guards, los, his):
        g_s = [simplify_form(g) for g in guards]
        l_s = [simplify_form(f) for f in los]
        h_s = [simplify_form(f) for f in his]
        specs.append((g_s, l_s, h_s))
        l_r = [simplify_form(add_forms(FP, f, 1, -1)) for f in his]
        h_r = [simplify_form(add_forms(FP, f, 1, -1)) for f in los]
        specs.append((g_s, l_r, h_r))

    h0 = shift_form(scale_form(FQ, 2), -1, 1)
    c1m = 1 - m
    c34 = F(3, 4) - m

    for r_sz in (1, 2, 3):
        for comb in itertools.combinations(range(4), r_sz):
            nu = SLOTS[comb[0]]
            for idx in comb[1:]:
                nu = add_forms(nu, SLOTS[idx])
            for m_idx in comb:
                sig = SLOTS[m_idx]
                b_star = shift_form(add_forms(scale_form(FQ, -1), scale_form(sig, -3, 2)), c1m.numerator, c1m.denominator)
                Mq_list = [
                    scale_form(shift_form(add_forms(sig, scale_form(FQ, -2)), c1m.numerator, c1m.denominator), 1, 3),
                    scale_form(shift_form(add_forms(scale_form(FQ, -4), scale_form(sig, -2)), (4 * c34).numerator, (4 * c34).denominator), 1, 5),
                    b_star,
                    scale_form(add_forms(add_forms(scale_form(b_star, 134), scale_form(sig, -10)), scale_form(h0, 27)), 1, 107),
                    scale_form(add_forms(add_forms(scale_form(b_star, 134), scale_form(sig, -20)), scale_form(h0, 67)), 1, 67),
                ]
                for use_e in (False, True):
                    base = add_forms(nu, FE, 1, -1) if use_e else nu
                    los = [add_forms(base, mq, 1, -1) for mq in Mq_list]
                    his = [shift_form(base, -m.numerator, m.denominator)]
                    add_both([], los, his)

    for r_sz in (1, 2):
        for comb in itertools.combinations(range(4), r_sz):
            nu = SLOTS[comb[0]]
            for idx in comb[1:]:
                nu = add_forms(nu, SLOTS[idx])
            g_nuq = shift_form(add_forms(nu, FQ), -c1m.numerator, c1m.denominator)
            for r_flag, g_flag in ((0, 0), (0, 1), (1, 0)):
                beta = add_forms(nu, FE) if r_flag else nu
                g_shift = FE if g_flag else None
                def shift_g(form):
                    return add_forms(form, g_shift, 1, -1) if g_shift else form
                s_lo = shift_form(add_forms(FQ, beta, 1, -1), m.numerator, m.denominator)
                s_hi_1 = shift_form(scale_form(beta, -2), c1m.numerator, c1m.denominator)
                s_hi_2 = scale_form(shift_form(add_forms(scale_form(beta, -2), scale_form(FQ, -1)), (2 - m).numerator, (2 - m).denominator), 1, 2)
                g_398 = shift_form(add_forms(beta, FQ), -995, 1000)
                add_both([g_nuq, g_398], [shift_g(s_lo)],
                         [shift_g(s_hi_1), shift_g(s_hi_2), shift_g(make_form(1, 4, 0, 0, 0, 0, 0))])

    for r_sz in (1, 2, 3):
        for comb in itertools.combinations(range(4), r_sz):
            nu = SLOTS[comb[0]]
            for idx in comb[1:]:
                nu = add_forms(nu, SLOTS[idx])
            s_lo_1 = make_form(m.numerator, m.denominator, 0, 0, 0, 0, 0)
            s_lo_2 = shift_form(add_forms(FQ, nu, 1, -1), m.numerator, m.denominator)
            s_hi_1 = shift_form(add_forms(scale_form(nu, -2), scale_form(FQ, -2)), (2 - m).numerator, (2 - m).denominator)
            s_hi_2 = scale_form(shift_form(add_forms(scale_form(nu, -1), scale_form(FQ, -3)), (3 - m).numerator, (3 - m).denominator), 1, 3)
            for use_e in (False, True):
                base = FP if use_e else FQ
                los = [add_forms(base, s_hi_1, 1, -1), add_forms(base, s_hi_2, 1, -1)]
                his = [add_forms(base, s_lo_1, 1, -1), add_forms(base, s_lo_2, 1, -1)]
                add_both([], los, his)
    return specs


def verify_zero_margin_witnesses():
    d470_0 = build_tight_470_direct(1, 10000000)
    j_0 = build_tight_j_specs(1, 10000000) + J_SPECS_FULL + J_SPECS_476
    all_direct = DIRECT_397 + DIRECT_417 + DIRECT_418 + d470_0 + DIRECT_REST

    cases = [
        ("Comp6 low-gap  (.14407,.20217,.32688,.32688;.49056,.06243)", (".14407", ".20217", ".32688", ".49056", ".06243")),
        ("Comp6 high-gap (.14350,.19000,.33325,.33325;.48600,.06250)", (".1435", ".190", ".33325", ".486", ".0625")),
    ]
    print("=== Exact Verification of Component #6 Zero-Margin (m0 = 1e-7) Algebraic Witnesses ===")
    for lbl, coords in cases:
        x, y, z, pi, eta = [F(s) for s in coords]
        w = 1 - x - y - z
        pt_M = [to_M(v.numerator, v.denominator) for v in (x, y, z, pi, eta)]
        pb = (pt_M[0], pt_M[0], pt_M[1], pt_M[1], pt_M[2], pt_M[2], pt_M[3], pt_M[3], pt_M[4], pt_M[4])
        assert not box_disjoint_from_domain(pb)
        for nm, conds in all_direct:
            assert not all(form_max_le_zero(c, pb) for c in conds), f"Unexpected direct hit {nm} at {lbl}"
        j_lo_pure = box_j0_lower_M(pb, use_398_sec2=False)
        j_lo_398 = box_j0_lower_M(pb, use_398_sec2=True)
        j_hi = (pb[7] + 1) // 2
        for tag, j_lo in (("pure445", j_lo_pure), ("+398s2(x<=.1884)", j_lo_398)):
            ok_j, ivs = check_j_cover(pb, j_lo, j_hi, j_0)
            assert not ok_j, f"Unexpected j-cover ({tag}) at {lbl}"
            ivs.sort()
            gaps = []
            cur = j_lo
            for a, b in ivs:
                if a > cur:
                    gaps.append((round(cur / M, 6), round(a / M, 6)))
                if b > cur:
                    cur = b
            if cur < j_hi:
                gaps.append((round(cur / M, 6), round(j_hi / M, 6)))
            if tag == "pure445":
                gaps_pure = gaps
            else:
                gaps_398 = gaps
        exc_461 = 21 * x - (1 + 4 * pi + eta)
        exc_470 = (F(3, 2) * y + F(5, 2) * z - pi / 2 + 2 * eta - 1) / 2
        exc_gap = pi - 2 * x - y
        assert exc_461 > 0 and exc_470 > 0 and exc_gap > 0
        print(f"  {lbl}:")
        print(f"    460/461 excess = {float(exc_461):+.6f}, 470(yz,y,b) excess = {float(exc_470):+.6f}, pi-2x-y = {float(exc_gap):+.6f}")
        print(f"    pure445 j0={j_lo_pure/M:.6f} gaps={gaps_pure}")
        print(f"    +398s2  j0={j_lo_398/M:.6f} gaps={gaps_398}")
    print("ALL COMPONENT #6 ZERO-MARGIN ALGEBRAIC OBSTACLE CHECKS PASSED")


def run_tight_comp6_zoom(m0_num=1, m0_den=100000, min_w_f=0.0002):
    t0 = time.time()
    d470 = build_tight_470_direct(m0_num, m0_den)
    j_tight = build_tight_j_specs(m0_num, m0_den)
    j_combined = j_tight + J_SPECS_FULL + J_SPECS_476
    root = tuple(to_M(v, 100000) for v in (14284, 14710, 18900, 21020, 32090, 33410, 48530, 49800, 5830, 6250))
    min_w = int(min_w_f * M)
    stack = [root]
    visited = empty = covered = unc_cnt = 0
    unc = []
    while stack:
        box = stack.pop()
        visited += 1
        tbox = tighten_box(box)
        if tbox is None or box_disjoint_from_domain(tbox):
            empty += 1
            continue
        ok = any(all(form_max_le_zero(c, tbox) for c in conds) for _, conds in d470)
        if not ok:
            ok = any(all(form_max_le_zero(c, tbox) for c in conds) for _, conds in DIRECT_418)
        if not ok:
            j_lo = box_j0_lower_M(tbox)
            j_hi = (tbox[7] + 1) // 2
            ok = (j_lo >= j_hi) or check_j_cover(tbox, j_lo, j_hi, j_combined)[0]
        if ok:
            covered += 1
            continue
        ws = [tbox[2 * i + 1] - tbox[2 * i] for i in range(5)]
        mw = max(ws)
        if mw <= min_w:
            unc_cnt += 1
            unc.append(tbox)
            continue
        ax = ws.index(mw)
        mid = (tbox[2 * ax] + tbox[2 * ax + 1]) // 2
        b1 = list(tbox); b1[2 * ax + 1] = mid
        b2 = list(tbox); b2[2 * ax] = mid
        stack.append(tuple(b2)); stack.append(tuple(b1))

    gen = 0
    for b in unc:
        mp = tuple((b[2 * i] + b[2 * i + 1]) // 2 for i in range(5))
        pb = (mp[0], mp[0], mp[1], mp[1], mp[2], mp[2], mp[3], mp[3], mp[4], mp[4])
        if box_disjoint_from_domain(pb):
            continue
        ok_p = any(all(form_max_le_zero(c, pb) for c in conds) for _, conds in d470)
        if not ok_p:
            ok_p = any(all(form_max_le_zero(c, pb) for c in conds) for _, conds in DIRECT_418)
        if not ok_p:
            j_lo = box_j0_lower_M(pb)
            j_hi = (pb[7] + 1) // 2
            ok_p = (j_lo >= j_hi) or check_j_cover(pb, j_lo, j_hi, j_combined)[0]
        if not ok_p:
            gen += 1
    vol = sum(((b[1] - b[0]) / M) * ((b[3] - b[2]) / M) * ((b[5] - b[4]) / M) * ((b[7] - b[6]) / M) * ((b[9] - b[8]) / M) for b in unc)
    print(f"Tight zoom m0={m0_num}/{m0_den}: elapsed={time.time()-t0:.2f}s | visited={visited} covered={covered} unc_leaves={unc_cnt} (interior={gen}, vol={vol:.3e})")


if __name__ == "__main__":
    verify_zero_margin_witnesses()
    if "--full-zoom" in sys.argv:
        run_tight_comp6_zoom(1, 100000, 0.0002)
