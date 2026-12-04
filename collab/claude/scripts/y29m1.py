"""Full-grid residual after strict+D31 and the M1 candidates of codex/039-042.

A tuple counts as uncovered if SOME admissible r0 is missed by every criterion
(stricter than m1_pivots.py, which tests only the first failing r0).
Usage: python3 y29m1.py t,eta om1,om2,...
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'codex'))
import y15, y26strict
from y13d import comps
from m1_windows import hit, units
from m1_pivots import anchored, switched, type_three, retained_pivot

y26strict.L52 = True
STAT = {}

def sizes(v):
    return tuple(sorted(units(x) for x in v if x > 1e-9))

def m1(om, ell, eta, al, r, cs, cd, bs, bd, level):
    left = sizes([1-om, al-r, *cs]); lx = sizes([r, cd])
    right = sizes([1-ell, *bs]); rx = sizes([eta, bd])
    base = sizes([eta, bd, *bs])
    h = hit(left, base)
    if h[0] or h[1]: return '039' if h[1] else 'D31x'
    if h[2] or h[3]: return 'Maynard'
    if level < 2: return None
    if anchored(left, lx, base): return 'mixed'
    if switched(left, lx, right, rx) or switched(right, rx, left, lx): return '040'
    if type_three(left, right, rx) or type_three(right, left, lx): return '5.4'
    if level < 3: return None
    if retained_pivot(left, lx, right, rx) or retained_pivot(right, rx, left, lx): return '041'
    if retained_pivot(left, lx, right, rx, True) or retained_pivot(right, rx, left, lx, True): return '042'
    return None

def run(t, eta, oms, step=0.02):
    ell = t + eta
    bcomps = comps(t, step)
    for om in oms:
        bad = [0, 0, 0, 0]; tot = 0
        for ai in range(round(1/16/step)+1, round(.25/step)+1):
            al = ai*step
            if om-al < .06-1e-9: continue
            for cs, cd in comps(om-al, step):
                for bs, bd in bcomps:
                    tot += 1
                    worst = 0
                    for r in y15.RS:
                        if r > al: continue
                        if y26strict.strict(om, ell, eta, al, r, cs, cd, bs, bd): continue
                        lev = 0
                        for lev in (1, 2, 3):
                            tag = m1(om, ell, eta, al, r, cs, cd, bs, bd, lev)
                            if tag:
                                STAT[tag] = STAT.get(tag, 0) + 1; break
                        else:
                            lev = 4
                        worst = max(worst, lev)
                        if worst == 4: break
                    for k in range(4):
                        if worst > k: bad[k] += 1
        print(f'  l={ell:.4f} omega={om:.2f}: D31 {100*bad[0]/tot:.2f}%  +039/May {100*bad[1]/tot:.2f}%  +040/5.4 {100*bad[2]/tot:.2f}%  +041/042 {100*bad[3]/tot:.2f}%  (tot {tot})', flush=True)

if __name__ == '__main__':
    t, eta = map(float, sys.argv[1].split(','))
    run(t, eta, [float(x) for x in sys.argv[2].split(',')]); print(STAT)
