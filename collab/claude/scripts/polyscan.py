# Coverage with Polymath8a Weil-only Type I/II (Thm 5.8 (i),(ii),(iv)) added to routes T1,T2,T3,T5.
# Modulus d = e * pcomp, level l = t+eta.  Pieces: e rigid (eta), smooth pcomp pieces rigid (sig), flexible mass.
# Polymath needs d = q*r with r in [N - delta, N] (N = SW-side subproduct of the sequence),
#   case (ii) also q = u*v with v in [H, H+delta], H = 2l-1.
# Per-N conditions (sigma = 1/2 - N, 2*varpi = l - 1/2), delta = slack actually used:
#   P1 (i):  N <= 1-l,           5N > 27l - 12 + 15 delta
#   P2 (ii): N <= 1-l,           4N > 28l - 13 + 16 delta
#   PII(iv): 1-l <= N <= 1/2,    34l - 17 + 14 delta < 1
import itertools, sys
sys.path.insert(0,'.')
from swap import orig, ashapes, subs
def rsplits(rigid,flex,N):
    # yield (delta_r, q_rigid, q_flex) for r <= N built from rigid subset + flexible mass
    n=len(rigid)
    for mask in range(1<<n):
        s=sum(rigid[i] for i in range(n) if mask>>i&1)
        if s>N+1e-9: continue
        fr=min(flex,N-s)
        qr=[rigid[i] for i in range(n) if not mask>>i&1]
        yield (N-s-fr, qr, flex-fr)
def vslack(qrigid,qflex,H):
    if qflex>=H-1e-9: return 0.0
    best=None
    for k in range(len(qrigid)+1):
        for c in itertools.combinations(qrigid,k):
            s=sum(c); need=H-s
            if need<=qflex+1e-9: d=0.0
            elif need<0: d=-need
            else: continue
            # s+min(flex,need) >= H case handled; s > H case gives slack s-H
            d=max(0.0,s-H) if s>=H else 0.0
            best=d if best is None else min(best,d)
    return best
def poly(t,eta,sig,ashape):
    l=t+eta; flex=max(0.0,t-sum(sig)); rigid=[eta]+list(sig); H=max(0.0,2*l-1)
    for N in subs(ashape):
        for Nn in (N,1-N):
            if Nn>0.5+1e-9 or Nn<=0: continue
            for dr,qr,qf in rsplits(rigid,flex,Nn):
                if Nn<=1-l+1e-9:
                    if 5*Nn>27*l-12+15*dr: return 'P1'
                    dv=vslack(qr,qf,H)
                    if dv is not None and 4*Nn>28*l-13+16*max(dr,dv): return 'P2'
                else:
                    if 34*l-17+14*dr<1: return 'PII'
    return None
if __name__=='__main__':
    A=list(ashapes())
    for (t,eta) in [(0.44,0.0625),(0.45,0.0625),(0.46,0.05),(0.48,0.03),(0.47,0.05),(0.5,0.0625),(0.49,0.0)]:
        l=t+eta
        print(f'== t={t} eta={eta} level={l:.4f}',flush=True)
        for sig in ([],[0.15],[t/2,t/2],[t]):
            bad=[a for a in A if not orig(t,eta,sig,a) and not poly(t,eta,sig,a)]
            print(f'  sig {[round(s,3) for s in sig]}: uncovered {len(bad)}/{len(A)} e.g. {bad[:4]}',flush=True)
