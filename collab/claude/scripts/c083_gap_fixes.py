# c083: the narrow d-gaps left by the split-b route of c081 (draft).
# Usage: python3 c083_gap_fixes.py [n_points] [seed] [mode]
# mode: wexp | relax4 | esplit | ewin | all
#   wexp   : W expansion as in 386/399 (rough part by 385 (5), five-prime part by the c081 route)
#   relax4 : 398 (4) with the s-range widened, or with the list under its box plus (5)
#   esplit : allow e = e1 e2 with e1 of any size in (0, eta), columns as before
#   ewin   : for every gap d, the window of e1 sizes that closes it
import sys, random, collections
import c079_barrier as B
import c081_split_sweep as S
from c079_barrier import pos

def uncovered(n, seed):
    pts = S.residual(random.Random(seed), n)
    out = []
    for pt in pts:
        r = S.route(pt, False)
        if r[0] != 'ok':
            out.append((pt, r))
    return out

# ---- W expansion (386 sec 2-3, 399 sec 2) ----
def crit385(beta, wexp, q, marg=.0001):
    h = q-wexp
    return (.10 <= h and h+.0002 <= beta <= .30 and q+wexp < 1
            and (3*beta+h-1)/2+pos(.25-beta)+pos(beta+2*wexp-1)/2 <= -marg)

def route_left(left, p, e):
    for a in sorted(set(left)):
        f0 = S.fw_cut(a, e, p)
        if f0 is None:
            continue
        if S.split_ok(left, p, e, f0)[0]:
            return True
    return False

def wexp_ok(pt):
    x, y, z, w, p, e = pt; q = p+e
    for idx, wx in ((3, w), (2, z)):
        if wx <= .25:
            continue
        others = [v for k, v in enumerate((x, y, z, w)) if k != idx]
        if not any(crit385(b, wx, q) for u in others for b in (u, u+e)):
            continue
        P = .13938; ok = True
        while P <= wx/2+1e-12 and ok:
            ok = route_left(tuple(others)+(P, wx-P), p, e)
            P += .002
        if ok:
            return True
    return False

# ---- 398 (4) variants ----
def box4(lo, hi):
    def c(s, f, q):
        return (lo <= s <= hi and f >= .00015 and 3*f+2*q-s <= .9998 and q+f+1.5*s <= .9998
                and q+1.25*f+s/2 <= .7498)
    return c

def list4(s, f, q):
    # the list under the box of 398 (4) together with (5); h<s and f<s from 301 (8)
    h = 2*q+f-1
    if not (s >= .13938 and f >= .00015 and f < s and h < s):
        return False
    if not (f <= .074 and q+f <= .614 and 2*f+h-s <= -.0002 and 2*h-q <= -.15):
        return False
    if q+f+1.5*s+7/64+f+h/2-s > .979:
        return False
    return q+f+1.5*s+pos(.25+f/4-s)+max(0, (10*s-27*h)/134, (20*s-67*h)/134) <= .9998

# ---- e split ----
def make_esplit(step):
    base = B.covered
    def cov(left, parts, q):
        if base(left, parts, q):
            return True
        d, V, e = parts
        e1 = step
        while e1 < e-1e-12:
            if base(left, (d, V, e1, e-e1), q):
                return True
            e1 += step
        return False
    return cov

def gapset(pt):
    x, y, z, w, p, e = pt; left = (x, y, z, w); q = p+e
    best = None
    for a in sorted(set(left)):
        f0 = S.fw_cut(a, e, p)
        if f0 is None:
            continue
        d = max(f0-.0005, 0.0); bad = []
        while d <= p/2+1e-12:
            if not B.covered(left, (d, p-d, e), q):
                bad.append(d)
            d += .0005
        if best is None or len(bad) < len(best):
            best = bad
    return best or []

def run(n, seed, mode):
    unc = uncovered(n, seed)
    c0 = collections.Counter(r[0] for pt, r in unc)
    print('residual points', n, 'uncovered by c081 exact-E route', dict(c0))
    if mode in ('wexp', 'all'):
        c = collections.Counter((r[0], wexp_ok(pt)) for pt, r in unc)
        print('W expansion rescues (type, rescued): counts', dict(c))
    o4 = B.c398_4
    if mode in ('relax4', 'all'):
        for lab, fn in (('box, s in [.13938,.279]', box4(.13938, .279)), ('box, any s', box4(.13938, 1.0)), ('list plus (5)', list4)):
            B.c398_4 = fn
            print('398 (4)', lab, ':', dict(collections.Counter(S.route(pt, False)[0] for pt, r in unc)))
        B.c398_4 = o4
    if mode in ('esplit', 'all'):
        oc = S.covered
        for lab, fn in (('398 (4) as written', o4), ('398 (4) list plus (5)', list4)):
            B.c398_4 = fn; S.covered = make_esplit(.0025)
            print('e split, step .0025,', lab, ':', dict(collections.Counter(S.route(pt, False)[0] for pt, r in unc)))
            S.covered = oc
        B.c398_4 = o4
    if mode in ('ewin', 'all'):
        rows = 0; none = 0; los = []; his = []
        for pt, r in unc:
            if r[0] != 'gap':
                continue
            x, y, z, w, p, e = pt; left = (x, y, z, w); q = p+e
            for d in gapset(pt):
                rows += 1
                good = []; e1 = .001
                while e1 < e-.001+1e-12:
                    if B.covered(left, (d, p-d, e1, e-e1), q):
                        good.append(e1)
                    e1 += .001
                if not good:
                    none += 1; continue
                los.append(min(good)); his.append(e-max(good))
        los.sort(); his.sort()
        print('gap d rows', rows, 'without any e1', none)
        print('   lower end of good e1: median', round(los[len(los)//2], 4), 'max', round(los[-1], 4))
        print('   eta minus upper end : median', round(his[len(his)//2], 4), 'max', round(his[-1], 4))

if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 600
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 11
    mode = sys.argv[3] if len(sys.argv) > 3 else 'all'
    run(n, seed, mode)
