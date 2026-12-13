# c084: the small-t end of the full-weight step, by switching k to its cofactor (draft).
# Usage: python3 c084_dual_small_t.py [n_points] [seed] [mode] [l4]
# mode: fw | combo | left | corner | all
#   fw    : for the points where c081 has no admissible cut, list the failing small t
#           and the criterion that covers the switched sum at level 1-pi+t
#   combo : residual coverage with the switch, with the e-split of c083, and with both
#   left  : the points left after both
#   corner: on a large residual sample, compare the switch with the closed form 3x+y+eta+pi<1.5
# a fourth argument l4 replaces 398 (4) by the exact list under its box (c083 list4)
import sys, collections
from itertools import product
import c079_barrier as B
import c081_split_sweep as S
import c083_gap_fixes as G

def base_cov(left, parts, q):
    return B.covered(left, parts, q)

def cov_es(left, parts, q, eidx, step=.0025):
    # parts with e at index eidx; also try e = e1 e2, e1 a prefix of the prime factors of e
    if base_cov(left, parts, q):
        return True
    e = parts[eidx]; rest = tuple(v for i, v in enumerate(parts) if i != eidx)
    e1 = step
    while e1 < e-1e-12:
        if base_cov(left, rest+(e1, e-e1), q):
            return True
        e1 += step
    return False

def dual_parts(t, p, e):
    # modulus l0 e m after k -> m = (A-n)/(l0 k e); exponents t, eta, 1-q
    return (t, e, 1-p-e)

def dual_ok(left, t, p, e, es):
    q1 = 1-p+t; parts = dual_parts(t, p, e)
    return cov_es(left, parts, q1, 1) if es else base_cov(left, parts, q1)

def cut(left, a, e, p, use_dual, es, step=.0005):
    f0 = None; t = 0.0
    while t <= p/3-.0003+1e-12:
        if not (S.fw_ok(a, t, e, p) or (use_dual and dual_ok(left, t, p, e, es))):
            return f0
        f0 = t; t += step
    return f0

def split_ok(left, p, e, f0, es, step=.0005):
    q = p+e; d = max(f0-.0005, 0.0)
    while d <= p/2+1e-12:
        parts = (d, p-d, e)
        if not (cov_es(left, parts, q, 2) if es else base_cov(left, parts, q)):
            return False
        d += step
    return True

def route(pt, use_dual, es):
    x, y, z, w, p, e = pt; left = (x, y, z, w); last = 'fw'
    for a in sorted(set(left)):
        f0 = cut(left, a, e, p, use_dual, es)
        if f0 is None:
            continue
        if split_ok(left, p, e, f0, es):
            return 'ok'
        last = 'gap'
    return last

def explicit(left, parts, q):
    # first three-column assignment that works: (criterion, N, labels, beta, sigma)
    names = ('l', 'r0', 's0')
    for lab in product(range(3), repeat=len(parts)):
        R = sum(v for v, k in zip(parts, lab) if k == 1)
        Sg = sum(v for v, k in zip(parts, lab) if k == 2)
        for N in sorted(B.Nset(left)):
            for nm, fn in (('307(3)', B.c307), ('398(3)', B.c398_3), ('389(1)', B.c389)):
                if fn(N+R, Sg, q, N):
                    return nm, N, tuple(names[k] for k in lab), N+R, Sg
    return None

def run_fw(n, seed):
    unc = G.uncovered(n, seed)
    fw = [pt for pt, r in unc if r[0] == 'fw']
    print('seed', seed, 'points with no admissible cut in c081:', len(fw))
    qs = []; fs = []; hs = []; names = collections.Counter(); miss = []
    for pt in fw:
        x, y, z, w, p, e = pt; left = (x, y, z, w); a = x
        bad = []; t = 0.0
        while t <= .05+1e-12:
            if not S.fw_ok(a, t, e, p):
                bad.append(t)
            t += .0005
        cov = [explicit(left, dual_parts(t, p, e), 1-p+t) for t in bad]
        ok = all(c is not None for c in cov)
        if not ok:
            miss.append(pt)
        for t, c in zip(bad, cov):
            qs.append(1-p+t)
            if c is not None:
                names[c[0]] += 1
                fs.append(c[3]+c[4]-(1-p+t)); hs.append(c[3]+c[4]+(1-p+t)-1)
        c0 = cov[0]
        print('  ', [round(v, 3) for v in pt], 'a=x, failing t in [0,', round(max(bad), 4), '] count', len(bad),
              'switched sum covered' if ok else 'NOT covered',
              '| at t=0:', None if c0 is None else (c0[0], 'N', round(c0[1], 3), c0[2]))
    print('switched level 1-pi+t ranges over', round(min(qs), 4), round(max(qs), 4))
    print('criteria used', dict(names))
    print('f_* range', round(min(fs), 4), round(max(fs), 4), '; h_* range', round(min(hs), 4), round(max(hs), 4))
    print('not covered without e-split:', len(miss))
    for pt in miss:
        x, y, z, w, p, e = pt
        print('   ', [round(v, 3) for v in pt], 'x+y', round(x+y, 4), '2(x+y)+eta', round(2*(x+y)+e, 4))

def run_combo(n, seed):
    unc = G.uncovered(n, seed)
    print('seed', seed, 'c081 uncovered', dict(collections.Counter(r[0] for pt, r in unc)))
    for ud, es in ((True, False), (False, True), (True, True)):
        c = collections.Counter(route(pt, ud, es) for pt, r in unc)
        print('   switch', ud, 'e-split', es, dict(c))

def run_left(n, seed):
    unc = G.uncovered(n, seed)
    left = [pt for pt, r in unc if route(pt, True, True) != 'ok']
    print('seed', seed, 'left after switch and e-split:', len(left))
    for pt in left:
        x, y, z, w, p, e = pt
        print('   ', [round(v, 3) for v in pt], 'x+y', round(x+y, 3), '(1-eta)/2', round((1-e)/2, 3))

def run_corner(n, seed, marg=.0015):
    import random
    pts = S.residual(random.Random(seed), n)
    fw0 = [pt for pt in pts if not S.fw_ok(pt[0], 0, pt[5], pt[4])]
    c = collections.Counter(); off = []
    for pt in fw0:
        x, y, z, w, p, e = pt; left = (x, y, z, w); t = 0.0; bad = []
        while t <= p/3 and not S.fw_ok(x, t, e, p):
            bad.append(t); t += .0005
        sw = all(dual_ok(left, t, p, e, True) for t in bad)
        pred = 3*x+y+e+p < 1.5-marg
        c[(pred, sw)] += 1
        if pred != sw:
            off.append(round(3*x+y+e+p, 4))
    print('seed', seed, 'residual sample', n, 'with E(0)>=0 at a=x:', len(fw0))
    print('   (closed form holds, switch with e-split covers every failing t):', dict(c))
    print('   disagreements at 3x+y+eta+pi =', sorted(off))

if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 600
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 11
    mode = sys.argv[3] if len(sys.argv) > 3 else 'all'
    if len(sys.argv) > 4 and sys.argv[4] == 'l4':
        B.c398_4 = G.list4
        print('398 (4) replaced by the exact list under its box')
    if mode in ('fw', 'all'):
        run_fw(n, seed)
    if mode in ('combo', 'all'):
        run_combo(n, seed)
    if mode in ('left', 'all'):
        run_left(n, seed)
    if mode == 'corner':
        run_corner(n, seed)
