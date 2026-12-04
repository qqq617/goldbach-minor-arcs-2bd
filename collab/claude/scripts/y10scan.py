# Y10: coverage of the main (rigid) modulus component c*l, c ~ x^kap, by
#  BOX  (codex/012, Voronoi + two-cusp Kuznetsov): two smooth seq factors b<=n, rest a, need size(a)+kap < 1/2
#  SWAP (codex/011, Selberg-Hooley after swap): a smooth seq factor >= 1/3+2kap/3
#  WIN  (claude/014 spectral window, arbitrary coeffs): a sub-product in (kap, W(kap)]
#  PII  (Polymath, Weil): sub-product in [D, D+delta], D in (1/2-kap,(1-kap)/2], 17kap+14delta<1
# shape = smooth pieces (grid) + dust mu (Mobius pieces, arbitrarily fine)
import itertools, sys
sys.path.insert(0,'.')  # run from collab/claude/scripts
from y3core import ok
def W(kap):
    D=(1-kap)/2; g=[i/2000 for i in range(1,1000) if ok(kap,D,i/2000)]
    return max(g) if g else kap
def subsums(p):
    s={0.0}
    for x in p: s|={y+x for y in s}
    return s
def covered(p,mu,kap,Wk,eps=1e-9):
    p=sorted(p,reverse=True); tags=[]
    if len(p)>=2 and (1-p[0]-p[1])+kap<0.5-eps: tags.append('BOX')
    if p and p[0]>=1/3+2*kap/3: tags.append('SWAP')
    ss=subsums(p)
    if any(s<=Wk+eps and s+mu>kap+eps for s in ss): tags.append('WIN')
    if 17*kap<1:
        dl=(1-17*kap)/14-eps
        lo=0.5-kap; hi=(1-kap)/2+dl
        if any(s<=hi and s+mu>=lo for s in ss): tags.append('PII')
    return tags
def shapes(step=0.02,maxk=6):
    n=round(1/step)
    def parts(rem,mx,k):
        if rem==0: yield []; return
        if k==0: return
        for x in range(min(rem,mx),0,-1):
            for r in parts(rem-x,x,k-1): yield [x]+r
    for dust in range(0,4):           # mu = dust*step  (<= 0.06)
        for pr in parts(n-dust,n,maxk):
            yield [x*step for x in pr], dust*step
if __name__=='__main__':
    for kap in (0.0,0.02,0.04,0.05,1/17,0.0625,0.07,0.08):
        Wk=W(kap); bad=[]
        for p,mu in shapes():
            if not covered(p,mu,kap,Wk): bad.append((tuple(round(x,2) for x in p),round(mu,2)))
        print(f'kap={kap:.4f} W={Wk:.3f} uncovered={len(bad)}')
        for b in bad[:40]: print('   ',b)
