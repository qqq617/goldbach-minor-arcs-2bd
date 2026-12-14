# c099: citation counts among astra notes, joined with the status rows of note 400.
# Usage: python3 c099_citation_ledger.py <dir with NNN-*.md notes> [top]
# Read-only. It does not run any of astra's check scripts.
import os
import re
import sys
from collections import defaultdict

LINK = re.compile(r'\]\((?:\.\./collab/codex/)?(\d{3})-[^)#]*\.md')
NAME = re.compile(r'(\d{3})-(.*)\.md')
CLAUDE = re.compile(r'0[5-9]\d')


def load(d):
    notes, titles = {}, {}
    for fn in sorted(os.listdir(d)):
        m = NAME.fullmatch(fn)
        if not m:
            continue
        k = int(m.group(1))
        with open(os.path.join(d, fn), encoding='utf-8') as f:
            notes[k] = f.read()
        titles[k] = m.group(2)
    return notes, titles


def citations(notes):
    cited_by = defaultdict(set)
    for c, text in notes.items():
        for m in LINK.finditer(text):
            n = int(m.group(1))
            if n != c and n in notes:
                cited_by[n].add(c)
    return cited_by


def main_chain(c):
    # notes 447-487 and 514-588 carry the four-prime chain; 488-513 is the full-window branch
    return 447 <= c <= 487 or 514 <= c <= 588


SAMPLE = re.compile(r'^\| (\d\d\.\d\d) \| ([.\d ]+) \|')
ID = re.compile(r'\b(?:31|47)\.[0-2]\d\b')


def samples(notes):
    pts, after457 = {}, []
    for line in notes[463].splitlines():
        m = SAMPLE.match(line)
        if m:
            pts[m.group(1)] = [float(v) for v in m.group(2).split()]
            if line.rstrip().endswith('| 457 |'):
                after457.append(m.group(1))
    passed470 = [m.group(1) for line in notes[470].splitlines()
                 for m in [re.match(r'^\| ((?:31|47)\.\d\d) \| 0\.', line)] if m]
    passed474 = [m.group(1) for line in notes[474].splitlines()
                 for m in [re.match(r'^\|((?:31|47)\.\d\d)\|', line)] if m]
    long478 = []
    for line in notes[478].splitlines():
        if '长段的' in line and '均在 (1) 外' in line:
            long478 = ID.findall(line.split('均在 (1) 外')[0])
    return pts, after457, passed470, passed474, long478


def in_box(p, lo, hi):
    return all(a - 1e-12 <= v <= b + 1e-12 for v, a, b in zip(p, lo, hi))


def regions():
    r = 0.00005
    out = {}
    for name, c in (('box I', (.150, .260, .290, .300)), ('box II', (.156, .267, .287, .290))):
        out[name] = ([v - r for v in c] + [.49995, .06245], [v + r for v in c] + [.5, .0625])
    out['528 (4)'] = ([.151, .258, .280, .286, .499, .062], [.160, .268, .290, .303, .5, .0625])
    return out


def status_rows(text):
    rows = defaultdict(lambda: defaultdict(int))
    for line in text.splitlines():
        if not line.startswith('|'):
            continue
        cols = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cols) < 3 or cols[1].startswith('---') or cols[1] == '状态':
            continue
        m = LINK.search('](' + cols[0].split('](', 1)[-1]) if '](' in cols[0] else None
        if not m:
            continue
        k = int(m.group(1))
        s = cols[1]
        if '待证' in s:
            rows[k]['open'] += 1
        elif '未核' in s:
            rows[k]['unchecked'] += 1
        elif '已核' in s:
            if '局部代数和复算' in s:
                rows[k]['self'] += 1
            elif CLAUDE.search(s):
                rows[k]['claude'] += 1
            else:
                rows[k]['other'] += 1
    return rows


def main():
    d = sys.argv[1]
    top = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    notes, titles = load(d)
    cited_by = citations(notes)
    rows = status_rows(notes[400])

    tot = defaultdict(int)
    for k in rows:
        for s, v in rows[k].items():
            tot[s] += v
    print('note 400 status rows:', dict(tot), 'sum', sum(tot.values()))

    def late(n):
        return len([c for c in cited_by[n] if main_chain(c)])

    keys = [n for n in notes if 288 <= n <= 588]
    keys.sort(key=lambda n: (-late(n), -len(cited_by[n]), n))
    print()
    print('note | cited by (all) | cited by main chain 447+ | last citer | 400 rows | title')
    for n in keys[:top]:
        r = rows.get(n, {})
        rs = ' '.join(s + '=' + str(v) for s, v in sorted(r.items())) or '-'
        last = max(cited_by[n]) if cited_by[n] else '-'
        print(n, '|', len(cited_by[n]), '|', late(n), '|', last, '|', rs, '|', titles[n][:60])
    sample_report(notes)


def sample_report(notes):
    pts, r457, p470, p474, l478 = samples(notes)
    print()
    print('samples in 463:', len(pts))
    left = [k for k in pts if k not in r457]
    print('after 457:', len(left), 'removed', r457)
    left = [k for k in left if k not in p470]
    print('after 470:', len(left), 'passed', len(p470))
    left = [k for k in left if k not in p474]
    print('after 474:', len(left), 'passed', p474)
    left = [k for k in left if k not in l478]
    print('after 478:', len(left), 'long segment removed', len(l478))
    reg = regions()
    for k in left:
        p = pts[k]
        hit = [n for n, (lo, hi) in reg.items() if in_box(p, lo, hi)]
        print(' ', k, ' '.join(format(v, '.6f') for v in p), '| in', hit or 'none')


if __name__ == '__main__':
    main()
