"""Build the direct 2bd154 / a19f comparison using only the locked local tools."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PROJECT = ROOT / 'lean'
BUILD = PROJECT / '.lake' / 'major-bridge'
AUDIT = PROJECT / '.lake' / 'collaboration-audit'
MATHLIB = 'fc4f59e577feb1a4956671bc04ac18aaaf8cd842'
TASK = '2bd15430729e9a2871658f33'
OTHER = 'a19faddad0588bddb9af2f0e'
ARCHIVE = ROOT / 'handoff' / 'verified' / 'Task2BDMidIntegratedReceipt.lean'
SIBLING = HERE.parent / 'moments' / 'A19ExactSplit.lean'
STANDARD = {'propext', 'Classical.choice', 'Quot.sound'}

def need(condition, message):
    if not condition:
        raise RuntimeError(message)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def base():
    text = ARCHIVE.read_text(encoding='utf8')
    need(digest(text.encode()) == '580195f8b565d4d4cc61349a89425024e120448ec11793b0e32ed44c4102e332',
         'upstream archive changed')
    need(digest(SIBLING.read_text(encoding='utf8').encode()) ==
         '31477d1854892a98c2b146c613cdcff957b12f5a0026fb8c047736b8c5229d0e',
         'A19ExactSplit.lean has changed, compare it with the audited version')
    lines = text.splitlines()
    frozen = (ROOT / 'handoff/frozen-statement.txt').read_bytes()
    for target, name in ((frozen, TASK), (next(line.strip().encode() for line in
                           SIBLING.read_text(encoding='utf8').splitlines() if line.startswith('  have x1 : ')), OTHER)):
        need(digest(b'goldbach\n'+target)[:24] == name, f'wrong frozen type {name}')
    need(lines[2304].strip() == '(' + frozen.decode() + ')', 'wrong receipt type')
    def span(i,j):
        return '\n'.join(lines[i-1:j])+'\n'
    print('Matched both frozen types:', TASK, OTHER, flush=True)
    # Use only frozen definitions, finite arithmetic, Fourier and growth lemmas.
    # No import Main, GRH, frozen proof body, or upper estimate is used.
    return ('import Conjectures.Goldbach.B13BilateralVaughanReduction\n'
            + span(563,660) + 'end GoldbachB13Mid\nend\nend\n'
            + span(1105,1123) + 'end GoldbachB13Mid\nend\nend\n'
            + 'section\nnoncomputable section\nopen Finset\nnamespace GoldbachB13Mid\n'
            + span(1677,1682) + span(1890,1892) + 'end GoldbachB13Mid\nend\nend\n'
            + 'section\n' + span(2051,2431) + span(2436,2454) + span(2492,2530)
            + span(18723,18799).replace('private theorem ', 'theorem ')
            + 'end GoldbachB13Mid\nend\nend\n')

def environment():
    deps = json.loads((PROJECT/'lake-manifest.json').read_text(encoding='utf8'))['packages']
    need(next(p['rev'] for p in deps if p['name']=='mathlib') == MATHLIB, 'wrong Mathlib lock')
    lean = ROOT.parent / 'goldbach-local/lean-verified/lean-4.36.0-windows/bin/lean.exe'
    pkgs = ROOT.parent / 'goldbach-work/lean/.lake/packages'
    env = os.environ.copy()
    if lean.is_file() and (pkgs/'mathlib').is_dir() and AUDIT.is_dir():
        cmd = [str(lean)]
        paths = [BUILD, AUDIT, *(p/'.lake/build/lib/lean' for p in sorted(pkgs.iterdir()) if p.is_dir())]
    else:
        pkgs = PROJECT/'.lake/packages'
        cmd = ['lean']
        paths = [BUILD, *subprocess.check_output(['lake','env','printenv','LEAN_PATH'], cwd=PROJECT,
                  encoding='utf8').strip().split(os.pathsep)]
        paths = [(PROJECT/p).resolve() for p in paths]
        env['PATH'] = subprocess.check_output(['lake','env','printenv','PATH'], cwd=PROJECT, encoding='utf8').strip()
    env['LEAN_PATH'] = os.pathsep.join(map(str,paths))
    version = subprocess.check_output([*cmd,'--version'],cwd=PROJECT,env=env,encoding='utf8')
    rev = subprocess.check_output(['git','-C',str(pkgs/'mathlib'),'rev-parse','HEAD'],encoding='utf8').strip()
    need('version 4.36.0' in version and rev == MATHLIB, f'{version} Mathlib {rev}')
    print(version.strip(), 'Mathlib',rev,flush=True)
    return cmd,env

LOCAL = 'GoldbachCollab.MajorBridge.'
IMPORT = re.compile(r'^import +([A-Za-z0-9_.]+) *$', re.M)
DECL = re.compile(r'^(?:theorem|lemma) +([^\s:{(]+)', re.M)
PRINT = re.compile(r'^#print axioms .+$', re.M)
AUDIT_LINE = re.compile(r"'([^']+)' (?:depends on axioms:\s*\[([^]]*)\]|does not depend on any axioms)")
BASES = ('BridgeBase', 'A19ExactSplit')

def sources(independent=False):
    src = {name: path.read_text(encoding='utf8') for path in sorted(HERE.glob('*.lean'))
           if (name := path.stem).isascii() and name.isidentifier()}
    if not independent:
        src['BridgeBase'] = base()
        src['A19ExactSplit'] = SIBLING.read_text(encoding='utf8')
    return src

def ordered(src, roots):
    result, active = [], set()
    def add(name):
        if name in result:
            return
        need(name not in active, f'import cycle at {name}')
        active.add(name)
        for dep in IMPORT.findall(src[name]):
            if dep in src:
                add(dep)
            else:
                need(dep.startswith('Mathlib.') or
                     dep == 'Conjectures.Goldbach.B13BilateralVaughanReduction',
                     f'unexpected import {dep} in {name}')
        active.remove(name)
        result.append(name)
    for root in roots:
        add(root)
    return result

def bundle(src, names):
    imports = dict.fromkeys(dep for name in names for dep in IMPORT.findall(src[name]) if dep not in src)
    sections = [''.join('import '+dep+'\n' for dep in imports)]
    for name in names:
        sections.append(f'-- {name}\nsection\n' + IMPORT.sub('', src[name]).strip() + '\nend\n')
    return '\n'.join(sections)

def compile_module(name, source, members, src, cmd, env):
    expected = [LOCAL + thm for m in members if m not in BASES for thm in DECL.findall(src[m])]
    need(len(set(expected)) == len(expected), 'duplicate theorem names')
    if name not in BASES:
        source = PRINT.sub('', source).rstrip()+'\n\n'
        source += ''.join('#print axioms '+thm+'\n' for thm in expected)
    need(not re.search(r'\b(sorry|admit|axiom|unsafe|sorryAx)\b',source), name+' contains unproved code')
    target = BUILD/(name+'.lean')
    target.write_text(source,encoding='utf8')
    print('Checking',name, flush=True)
    result = subprocess.run([*cmd,'-j2','-o',name+'.olean',name+'.lean'], cwd=BUILD,
             env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,encoding='utf8',errors='replace')
    out = result.stdout
    (BUILD/(name+'.log')).write_text(out,encoding='utf8')
    if result.returncode or re.search(r'\bsorryAx\b|:\s*(?:error|warning)(?:\(|:)', out):
        print(AUDIT_LINE.sub('', out).strip()[:6000])
        sys.exit(result.returncode or 1)
    found = {}
    for thm, body in AUDIT_LINE.findall(out):
        axioms = {v.strip() for v in body.split(',') if v.strip()}
        need(axioms <= STANDARD, f'{thm} depends on {axioms-STANDARD}')
        found[thm] = sorted(axioms)
    missing = set(expected) - found.keys()
    need(not missing, f'missing #print axioms results for {missing}')
    print(f'OK, {len(expected)} local theorems checked',flush=True)
    return {thm:found[thm] for thm in expected}

def main():
    sys.stdout.reconfigure(encoding='utf-8')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--separate',action='store_true', help='rebuild each dependency separately')
    parser.add_argument('--mertens', action='store_true', help='build only the Mathlib proof of the ordinary Mertens estimate')
    parser.add_argument('modules',nargs='*', help='check only named modules against existing .oleans')
    args = parser.parse_args()
    src = sources(args.mertens)
    need(set(args.modules) <= src.keys(), f'unknown modules: {set(args.modules)-src.keys()}')
    BUILD.mkdir(parents=True,exist_ok=True)
    cmd,env = environment()
    names = ordered(src,args.modules or ['MertensTheorem' if args.mertens else 'LogRows'])
    if args.separate or args.modules:
        counts = []
        for name in names if args.separate else args.modules:
            counts.append(len(compile_module(name,src[name],[name],src,cmd,env)))
        print(f'Checked {sum(counts)} local theorems in separate modules.')
    else:
        name = 'MertensStandalone' if args.mertens else 'BridgeStandalone'
        source = bundle(src,names)
        if args.mertens:
            need(all(dep.startswith('Mathlib.') for dep in IMPORT.findall(source)), 'non-Mathlib dependency')
        axioms = compile_module(name,source,names,src,cmd,env)
        audit = {'lean':'4.36.0','mathlib':MATHLIB,'tasks':[] if args.mertens else [TASK,OTHER],
                 'sources':{m:digest(src[m].encode()) for m in names},'axioms':axioms}
        (BUILD/(name+'.json')).write_text(json.dumps(audit,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
        print('Verified source and audit:', BUILD / (name+'.lean'), BUILD / (name+'.json'),flush=True)
    if not args.modules and not args.mertens:
        subprocess.run([sys.executable,'-B','-X','utf8',str(HERE/'check_bridge.py')], check=True)

if __name__ == '__main__':
    main()
