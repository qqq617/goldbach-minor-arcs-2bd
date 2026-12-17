#!/usr/bin/env python3
# Claude 102: rerunnable supervision pass over the dot branches.
# Reads git objects only; never runs dot code, never builds Lean.
# Usage (from the repository root): python3 -B collab/claude/scripts/c102_dot_watch.py [--fetch]
import hashlib
import re
import subprocess
import sys
from fractions import Fraction as Fr
from itertools import product

BASE = '5cde371d12f8a39f4681a1241292b40035bdb077'
MAIN_EXPECTED = 'bbaefa822371494f84d8ba414f2eccf8f8fca94a'
QUOTE = chr(34)
PCT = chr(37)
AXIOMS_OK = {'propext', 'Classical.choice', 'Quot.sound'}
R_LIFT = Fr('.3095')


def git(*args):
    r = subprocess.run(['git'] + list(args), capture_output=True, text=True)
    return r.stdout


def show(ref, path):
    r = subprocess.run(['git', 'show', ref + ':' + path], capture_output=True)
    return r.stdout


def remote_heads():
    heads = {}
    for line in git('ls-remote', 'origin').splitlines():
        sha, ref = line.split('\t')
        if ref.startswith('refs/heads/'):
            heads[ref[len('refs/heads/'):]] = sha
    return heads


def lean_guard(text):
    lines = text.splitlines()
    out = {}
    out['quote_lines'] = [i + 1 for i, s in enumerate(lines) if QUOTE in s]
    out['pct_lines'] = [i + 1 for i, s in enumerate(lines) if PCT in s]
    out['sorry'] = [i + 1 for i, s in enumerate(lines) if re.search(r'\b(sorry|admit)\b', s)]
    out['axiom_decl'] = [i + 1 for i, s in enumerate(lines)
                         if re.match(r'\s*(private\s+)?(axiom|unsafe|opaque|constant)\b', s)]
    out['native'] = [i + 1 for i, s in enumerate(lines) if 'native_decide' in s or 'implemented_by' in s]
    bad_attr = []
    for i, s in enumerate(lines):
        for a in re.findall(r'@\[([^\]]*)\]', s):
            if a.strip() != 'simp':
                bad_attr.append((i + 1, a))
        if re.match(r'\s*attribute\s*\[', s):
            bad_attr.append((i + 1, s.strip()))
    out['non_simp_attr'] = bad_attr
    return out


def md_names(md):
    names = set(re.findall(r'`([A-Za-z_][A-Za-z0-9_.]*)`', md))
    keep = set()
    for n in names:
        if n in AXIOMS_OK or re.fullmatch(r'[0-9a-f]{40}|[0-9a-f]{64}', n):
            continue
        short = n.split('.')[-1]
        if len(short) >= 4 and short[0].islower():
            keep.add(n)
    return keep


def own_dir(branch):
    # each collaborator writes only under collab/<branch prefix>/
    return 'collab/' + branch.split('/')[0] + '/'


def check_branch(branch):
    ref = 'origin/' + branch
    home = own_dir(branch)
    print('==', branch, git('rev-parse', '--short', ref).strip(),
          'commits since base:', git('rev-list', '--count', BASE + '..' + ref).strip())
    outside = [p for p in git('diff', '--name-only', BASE, ref).splitlines()
               if not p.startswith(home)]
    print('   paths outside', home, ':', outside if outside else 'none')
    files = git('ls-tree', '-r', '--name-only', ref, home.rstrip('/')).splitlines()
    for f in [p for p in files if p.endswith('.lean')]:
        raw = show(ref, f)
        text = raw.decode('utf-8', 'replace')
        g = lean_guard(text)
        md_path = f[:-len('.lean')] + '.md'
        md = show(ref, md_path).decode('utf-8', 'replace') if md_path in files else ''
        claimed = re.findall(r'[0-9a-f]{64}', md)
        actual = hashlib.sha256(raw).hexdigest()
        if not md:
            sha = 'no md'
        elif not claimed:
            sha = 'none declared'
        else:
            sha = 'ok' if actual in claimed else 'MISMATCH'
        missing = sorted(n for n in md_names(md)
                         if not re.search(r'(theorem|lemma|def|abbrev)\s+([A-Za-z0-9_]+\.)*'
                                          + re.escape(n.split('.')[-1]) + r'\b', text))
        flags = {k: v for k, v in g.items() if v}
        print('   ', f.split('/')[-1], 'lines', len(text.splitlines()), 'sha', sha,
              'guard', flags if flags else 'clean',
              'md names missing', missing if missing else 'none')


def first_box_exponents():
    # 534 (1) box; h = z + sigma + q - 1.  Every claim is linear, so the vertices decide it.
    Z = (Fr('.28995'), Fr('.29005'))
    S = (Fr('.29989'), Fr('.300185'))
    Q = (Fr('.5624'), Fr('.5625'))
    claims = [
        ('sigma-2h', lambda z, s, q, h: s - 2 * h, Fr('-.00459')),
        ('2h-z-sigma', lambda z, s, q, h: 2 * h - z - s, Fr('-.284')),
        ('3z+2q-2', lambda z, s, q, h: 3 * z + 2 * q - 2, Fr('-.00485')),
        ('z+h-1.5sigma', lambda z, s, q, h: z + h - Fr(3, 2) * s, Fr('-.007345')),
        ('h-z', lambda z, s, q, h: h - z, Fr('-.137315')),
        ('2h-z-(q-sigma)/4', lambda z, s, q, h: 2 * h - z - (q - s) / 4, Fr('-.05015875')),
        ('h-sigma+.147', lambda z, s, q, h: h - s + Fr('.147'), Fr(0)),
        ('z-sigma', lambda z, s, q, h: z - s, Fr(0)),
        # unit-diagonal sec 5 and short-dual-lift, with R = A^r, r = .3095, M = N S^2 / R
        ('2z+2h-3sigma', lambda z, s, q, h: 2 * z + 2 * h - 3 * s, Fr('-.01469')),
        ('lift r-s+2h-z-(q-s)/4', lambda z, s, q, h: R_LIFT - s + 2 * h - z - (q - s) / 4,
         Fr('-.04084375')),
        ('lift z+r-2sigma', lambda z, s, q, h: z + R_LIFT - 2 * s, Fr('-.00023')),
        ('lift r+h-2sigma', lambda z, s, q, h: R_LIFT + h - 2 * s, Fr(0)),
        ('lift r+h-z-sigma', lambda z, s, q, h: R_LIFT + h - z - s, Fr(0)),
        ('lift m=z+2sigma-r', lambda z, s, q, h: z + 2 * s - R_LIFT, Fr('.58092')),
        ('lift m-2sigma', lambda z, s, q, h: z - R_LIFT, Fr(0)),
        ('lift sigma-r', lambda z, s, q, h: s - R_LIFT, Fr(0)),
    ]
    print('== first-box exponent claims on the 534 box')
    for name, fn, bound in claims:
        m = max(fn(z, s, q, z + s + q - 1) for z, s, q in product(Z, S, Q))
        tag = 'equal' if m == bound else ('ok' if m < bound else 'FAIL')
        print(f'    {name:18s} max {float(m):+.8f} claimed <= {float(bound):+.8f} {tag}')


def c528_pass_intervals(slots, pi, eta):
    # 528 (1) with one left slot U (exponent u) and outer column l in {D, De, V, Ve},
    # D the right divisor with exponent j: pass iff lo(u) < ell < u, where
    # lo(u) = max(2u + 3q - 2, u/3 + 2q - 1).  Returns open j-intervals.
    q = pi + eta
    out = []
    for u in slots:
        lo = max(2 * u + 3 * q - 2, u / 3 + 2 * q - 1)
        if lo >= u:
            continue
        out += [(lo, u), (lo - eta, u - eta), (pi - u, pi - lo), (pi + eta - u, pi + eta - lo)]
    return out


def antigravity_528_gaps():
    # antigravity 002 sec 3: gap midpoint distance to the nearest 528 (1) pass interval
    pts = [
        ('#4 sym', ('.198', '.198', '.272', '.332'), '.5', '.0625', ('.21164', '.22586'), '.00925'),
        ('#5 witness', ('.14563', '.23380', '.31027', '.31030'), '.49825', '.06241',
         ('.17852', '.18138'), '.00800'),
    ]
    print('== antigravity 002: 528 (1) distance at gap midpoints (single-slot U)')
    for name, slots, pi, eta, gap, claimed in pts:
        sl = [Fr(t) for t in slots]
        iv = c528_pass_intervals(sl, Fr(pi), Fr(eta))
        lo, hi = Fr(gap[0]), Fr(gap[1])
        mid = (lo + hi) / 2
        inside_gap = any(a < hi and b > lo for a, b in iv)
        dist = min(max(a - mid, mid - b, Fr(0)) for a, b in iv)
        print(f'    {name:10s} gap free of 528: {not inside_gap}  distance {float(dist):.5f} claimed {claimed}')


def t_star_445(x, y, z, pi, eta):
    # 445 sec 2: right end of the connected component containing 0 of
    # [0, .07] and the intervals (3), all intersected with [0, pi/3]
    w = 1 - x - y - z
    ivs = [(Fr(0), Fr('.07'))]
    for a in (x, y, z, w):
        for r in (Fr(0), eta):
            T = a + r
            if T > Fr('.30'):
                continue
            zz = max(Fr(0), Fr('.5') - 2 * T)
            lo = max(Fr(0), 4 * T + eta + 2 * pi + zz - Fr('1.9998'))
            hi = min(T - eta - Fr('.0002'), Fr('.9998') - 3 * T - eta - zz, pi / 3)
            if lo <= hi:
                ivs.append((lo, hi))
    ivs.sort()
    t = Fr(0)
    for a, b in ivs:
        if a > t:
            break
        t = max(t, b)
    return t


def antigravity_j0_check():
    # global_5d_cover.py adds t* <- max(t*, min(x, pi/3)), which is not in 445 sec 2
    pts = [('#5 high q', ('.14591', '.23190', '.31102', '.49974', '.06224')),
           ('#1 high', ('.220', '.220', '.220', '.5', '.0625')),
           ('dot new box', ('.2004', '.2007', '.2686', '.4998', '.0624'))]
    print('== 445 j0 = t* - .0005: original rule vs the extra line in global_5d_cover.py')
    for name, v in pts:
        x, y, z, pi, eta = (Fr(t) for t in v)
        t = t_star_445(x, y, z, pi, eta)
        t2 = max(t, min(x, pi / 3))
        print(f'    {name:12s} original j0 {float(t - Fr(5, 10000)):.5f}'
              f'  with extra line {float(t2 - Fr(5, 10000)):.5f}')


def dot_4718_j_check():
    # dot 2026-12-16-4718-asymmetric-j-34-closure.md sec 4: closed box in units of 1e-6
    Y = (Fr(266975, 10**6), Fr(267177, 10**6))
    P = (Fr(498325, 10**6), Fr(498527, 10**6))
    E = (Fr(61649, 10**6), Fr(61851, 10**6))
    D = (Fr(211499, 10**6), Fr(215501, 10**6))
    rows = [
        ('f', lambda y, p, e, d, q, h: y - d, Fr('.051474')),
        ('.1336-f', lambda y, p, e, d, q, h: Fr('.1336') - (y - d), Fr('.077922')),
        ('2-3(nu+sigma)', lambda y, p, e, d, q, h: 2 - 3 * (y + q - d), Fr('.151832')),
        ('sigma-h-lambda', lambda y, p, e, d, q, h: (q - d) - h - e, Fr('.110594')),
        ('sigma+lambda-2h', lambda y, p, e, d, q, h: (q - d) + e - 2 * h, Fr('.057862')),
        ('2nu-3h', lambda y, p, e, d, q, h: 2 * y - 3 * h, Fr('.005052')),
    ]
    print('== dot 47.18 closure sec 4: minima over the 16 box vertices')
    for name, fn, claimed in rows:
        vals = []
        for y, p, e, d in product(Y, P, E, D):
            q = p + e
            h = 2 * q + (y - d) - 1
            vals.append(fn(y, p, e, d, q, h))
        m = min(vals)
        print(f'    {name:16s} min {float(m):.6f} claimed {float(claimed):.6f} {m == claimed}')


def main():
    heads0 = remote_heads()
    fixed = {'main', 'claude/collab', 'codex/endpoint-dispersion'}
    dots = sorted(b for b in heads0 if b not in fixed)
    if '--fetch' in sys.argv:
        for b in dots:
            git('fetch', '-q', 'origin', b + ':refs/remotes/origin/' + b)
    print('== remote heads')
    for b, sha in sorted(heads0.items()):
        print('   ', sha[:7], b)
    print('   main unchanged:', heads0.get('main') == MAIN_EXPECTED)
    for b in dots:
        check_branch(b)
    first_box_exponents()
    antigravity_528_gaps()
    antigravity_j0_check()
    dot_4718_j_check()


if __name__ == '__main__':
    main()
