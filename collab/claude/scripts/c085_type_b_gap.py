# c085: the gap just above the short prime x that survives note 084 (draft).
# Usage: python3 c085_type_b_gap.py [mode]
# mode: gap | scale | three | mixed | lit | all
#   gap   : on the points left after 084 (seeds 11, 23), compare the gap with the closed form
#           (max(f0, 1-2(x+y)), 2.5y+pi-.9998)
#   scale : share and width of the closed-form gap on three residual samples of 20000
#   three : three-prime b with all factors above the cut, columns (p1,p2,p3,e) with e-split
#   mixed : full weight with a different short prime on each t block
#   lit   : BFI Theorem 3 and Maynard Prop 8.3 in the fixed-residue model (c079)
import sys, random
import c079_barrier as B
import c081_split_sweep as S
import c083_gap_fixes as G
import c084_dual_small_t as D

def left_points():
    out = []
    for seed in (11, 23):
        unc = G.uncovered(600, seed)
        out += [pt for pt, r in unc if D.route(pt, True, True) != 'ok']
    return out

def gap_of(pt, step=.0005):
    x, y, z, w, p, e = pt; left = (x, y, z, w); q = p+e
    f0 = D.cut(left, x, e, p, True, True)
    d = max(f0-.0005, 0.0); bad = []
    while d <= p/2+1e-12:
        if not D.cov_es(left, (d, p-d, e), q, 2):
            bad.append(d)
        d += step
    return f0, bad

def closed(pt):
    x, y, z, w, p, e = pt
    lo = max(min(x, p/3)-.0005, 1-2*(x+y)); hi = 2.5*y+p-.9998
    return lo, hi

def run_gap(L):
    print('points left after 084:', len(L), '(the first of seed 11 is the balanced corner of 084)')
    for pt in L:
        x, y, z, w, p, e = pt
        if x > .2:
            continue
        f0, bad = gap_of(pt)
        lo, hi = closed(pt)
        g = (round(bad[0], 4), round(bad[-1], 4)) if bad else None
        print('  ', [round(v, 3) for v in pt], 'gap', g, '| closed form', (round(lo, 4), round(hi, 4)))

def run_scale():
    for seed in (11, 23, 31):
        pts = S.residual(random.Random(seed), 20000)
        gaps = []
        for pt in pts:
            lo, hi = closed(pt)
            if hi > lo:
                gaps.append((hi-lo, pt))
        gaps.sort()
        xs = [g[1][0] for g in gaps]; ys = [g[1][1] for g in gaps]
        ps = [g[1][4] for g in gaps]; es = [g[1][5] for g in gaps]
        print('seed', seed, 'closed-form gap on', len(gaps), 'of 20000; width median', round(gaps[len(gaps)//2][0], 4),
              'max', round(gaps[-1][0], 4), 'at', [round(v, 3) for v in gaps[-1][1]])
        print('    x', round(min(xs), 3), round(max(xs), 3), '| y', round(min(ys), 3), round(max(ys), 3),
              '| pi >=', round(min(ps), 3), '| eta', round(min(es), 3), round(max(es), 3))

def cov_parts(left, parts, q, e, step=.0025):
    if B.covered(left, parts+(e,), q):
        return True
    e1 = step
    while e1 < e-1e-12:
        if B.covered(left, parts+(e1, e-e1), q):
            return True
        e1 += step
    return False

def run_three(L, g=.005):
    tot = ok = 0; fails = []
    for pt in L:
        x, y, z, w, p, e = pt; left = (x, y, z, w); q = p+e
        if x > .2:
            continue
        f0 = D.cut(left, x, e, p, True, True)
        a1 = f0
        while a1 <= p/3:
            a2 = a1
            while a2 <= (p-a1)/2:
                a3 = p-a1-a2
                if a3 >= a2:
                    tot += 1
                    if cov_parts(left, (a1, a2, a3), q, e):
                        ok += 1
                    else:
                        fails.append((round(a1, 3), round(a2, 3), round(a3, 3)))
                a2 += g
            a1 += g
    print('three-prime b, all factors above the cut:', tot, 'configurations,', ok, 'covered')
    print('   not covered (first ten):', fails[:10])

def mixed_cut(left, e, p, step=.0005):
    f0 = None; t = 0.0
    while t <= p/3-.0003+1e-12:
        if not (any(S.fw_ok(a, t, e, p) for a in set(left)) or D.dual_ok(left, t, p, e, True)):
            return f0
        f0 = t; t += step
    return f0

def run_mixed(L):
    n = ok = 0
    for pt in L:
        x, y, z, w, p, e = pt; left = (x, y, z, w)
        f0 = mixed_cut(left, e, p)
        good = f0 is not None and D.split_ok(left, p, e, f0, True)
        n += 1; ok += good
        if good:
            print('   rescued by a different short prime on later t blocks:', [round(v, 3) for v in pt],
                  'cut', round(f0, 4), '; 1-3y-eta', round(1-3*y-e, 4))
    print('mixed short prime: rescued', ok, 'of', n)

def run_lit(L):
    for pt in L:
        x, y, z, w, p, e = pt; q = p+e
        print('  ', [round(v, 3) for v in pt], B.cover((x, y, z, w), q), B.miss((x, y, z, w), q))

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'all'
    L = left_points() if mode in ('gap', 'three', 'mixed', 'lit', 'all') else []
    if mode in ('gap', 'all'):
        run_gap(L)
    if mode in ('scale', 'all'):
        run_scale()
    if mode in ('three', 'all'):
        run_three(L)
    if mode in ('mixed', 'all'):
        run_mixed(L)
    if mode in ('lit', 'all'):
        run_lit(L)
