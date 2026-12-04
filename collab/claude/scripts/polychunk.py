# Modulus p-component = equal rigid chunks of size s (+remainder), plus rigid e (eta). Weil-only tools.
# Fast: subsets enumerated as multisets.  Level <= 1/2 is Bombieri-Vinogradov and is not scanned.
import sys, itertools
from collections import Counter
sys.path.insert(0,'.')
import swap, polyscan
def msubsets(rigid):
    c=sorted(Counter(round(x,6) for x in rigid).items())
    for ks in itertools.product(*[range(n+1) for _,n in c]):
        s=sum(v*k for (v,_),k in zip(c,ks))
        rest=[v for (v,n),k in zip(c,ks) for _ in range(n-k)]
        yield s,rest
def packs(rigid,flex,u,v,tol=1e-9):
    T=sum(rigid)
    for s1,_ in msubsets(rigid):
        if s1<=u+tol and T-s1<=v+tol and T+flex<=u+v+tol: return True
    return False
def rsplits(rigid,flex,N):
    for s,qr in msubsets(rigid):
        if s>N+1e-9: continue
        fr=min(flex,N-s); yield (N-s-fr,qr,flex-fr)
def vslack(qrigid,qflex,H):
    if qflex>=H-1e-9: return 0.0
    best=None
    for s,_ in msubsets(qrigid):
        if s+qflex>=H-1e-9:
            d=max(0.0,s-H); best=d if best is None else min(best,d)
    return best
swap.packs=packs; polyscan.rsplits=rsplits; polyscan.vslack=vslack
A=list(swap.ashapes())
def chunks(t,s):
    k=int(t//s+1e-9); r=round(t-k*s,6)
    return [s]*k+([r] if r>1e-6 else [])
for (t,eta) in [(0.45,0.0625),(0.46,0.05),(0.48,0.03),(0.47,0.045),(0.47,0.05)]:
    l=t+eta; row=[]
    for s in (0.02,0.03,0.04,0.05,0.06,0.07,0.08,0.1,0.12,0.15,0.2):
        sig=chunks(t,s)
        bad=[a for a in A if not swap.orig(t,eta,sig,a) and not polyscan.poly(t,eta,sig,a)]
        row.append(f'{s}:{len(bad)}')
    print(f't={t} eta={eta} level={l:.4f}  ',' '.join(row),flush=True)
