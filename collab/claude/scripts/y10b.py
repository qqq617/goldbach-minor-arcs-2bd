# Y10b: all modulus-side Heath-Brown components x sequence-side components, continuous model.
# Modulus: e (eta, rigid, arbitrary), smooth pieces L1>=L2>=... (rigid), Mobius mass f (flexible). t = f + sum L.
# Sequence: smooth pieces s1>=s2>=... plus Mobius dust sigma.
# Tools:
#  RIGID (l = L1, c = rest, kappa = level - L1): WIN / SWAP / BOX / PII-fold     (claude/014, codex/011, codex/012, claude/015)
#  LICH  Lichtman Prop 5.2 (spectral, residue ~x), sequence subproduct N, modulus split into 3 bins (lich.py)
#  POLY  Polymath8a P1/P2/PII (Weil), modulus subproduct r in [N-delta(N), N] (claude/011)
# run from collab/claude/scripts
import sys, itertools, functools
sys.path.insert(0,'.')
from y3core import ok as wok
from lich import feasible
E=1e-9
@functools.lru_cache(None)
def Wd(kap,D):
    g=[i/1000 for i in range(1,700) if wok(kap,D,i/1000)]
    return max(g) if g else -1
def subsums(p):
    s={0.0}
    for x in p: s|={round(y+x,6) for y in s}
    return sorted(s)
def rigid_tools(level,Ls,seq,sig):
    if not Ls: return None
    L1=max(Ls); kap=level-L1; D=min(L1,1-level)
    p=sorted(seq,reverse=True)
    if len(p)>=2 and (1-p[0]-p[1])+kap<0.5-E: return 'BOX'
    if p and p[0]>=1/3+2*kap/3: return 'SWAP'
    W=Wd(round(kap,4),round(D,4)); ss=subsums(p)
    if any(s<=W+E and s+sig>kap+E for s in ss): return 'WIN'
    if 17*kap<1:
        lo=0.5-kap; hi=(1-kap)/2+(1-17*kap)/14-E
        if any(s<=hi and s+sig>=lo for s in ss): return 'PII'
    return None
# ---- POLY (from y6cont) ----
def S_intervals(h,Ls,f):
    out=[]
    for k in range(len(Ls)+1):
        for c in itertools.combinations(range(len(Ls)),k):
            base=sum(Ls[i] for i in c)
            for eh in (0,h): out.append((base+eh,base+eh+f,eh))
    return out
def pdelta(N,l,f_left,h_used,h):
    H=max(0.0,2*l-1); best=-1
    if N<=1-l+1e-12:
        best=max(best,(5*N-27*l+12)/15)
        if f_left>=H-1e-12 or (not h_used and h>=H): best=max(best,(4*N-28*l+13)/16)
    if N>=1-l-1e-12: best=max(best,(18-34*l)/14)
    return best
def poly_N(N,l,h,Ls,f):
    for lo,hi,eh in S_intervals(h,Ls,f):
        if lo>N+1e-12: continue
        r=min(hi,N); d=pdelta(N,l,f-(r-lo),eh>0,h)
        if d>=0 and N-r<=d+1e-12: return True
    return False
NG=[i/200 for i in range(1,101)]   # N grid in (0,1/2]
@functools.lru_cache(None)
def flexset(t,h,Ls,f):
    l=t+h; good=set()
    for N in NG:
        if poly_N(N,l,h,list(Ls),f) or (N<=0.34 and feasible(N,[h]+list(Ls),f,step=0.01)): good.add(N)
    return good
def flex_tools(t,h,Ls,f,seq,sig):
    good=flexset(t,h,tuple(Ls),f)
    for s in subsums(seq):
        for x in (s,):
            # subproduct can be anything in [s, s+sig]; also complement 1-s-[0,sig]
            for N in good:
                if (s-E<=N<=s+sig+E) or (1-s-sig-E<=N<=1-s+E): return 'FLEX'
    return None
def parts(n,mx,k):
    if n==0: yield []; return
    if k==0: return
    for x in range(min(n,mx),0,-1):
        for r in parts(n-x,x,k-1): yield [x]+r
def seq_shapes(step=0.02,maxk=6):
    n=round(1/step)
    for d in range(0,3):
        for pr in parts(n-d,n,maxk): yield [x*step for x in pr], d*step
def mod_shapes(t,step=0.02,maxk=4):
    n=round(t/step+1e-9)
    for fd in (0,1):
        for pr in parts(n-fd,n,maxk): yield [x*step for x in pr], fd*step
if __name__=='__main__':
    import time
    SEQ=list(seq_shapes())
    for t,h in [(float(a),float(b)) for a,b in (sys.argv[1].split(','),)] if len(sys.argv)>1 else [(0.46,0.0625)]:
        l=t+h; T0=time.time(); rep={}
        for Ls,f in mod_shapes(t):
            bad=[]
            for seq,sig in SEQ:
                if rigid_tools(l,Ls,seq,sig): continue
                if flex_tools(t,h,Ls,f,seq,sig): continue
                bad.append((tuple(round(x,2) for x in seq),sig))
            rep[(tuple(round(x,2) for x in Ls),f)]=bad
        nb=sum(1 for v in rep.values() if v)
        print(f't={t} eta={h} level={l:.4f}: modulus comps {len(rep)}, with gaps {nb}  ({time.time()-T0:.0f}s)')
        tot=sum(len(v) for v in rep.values())
        print(f'  total bad pairs {tot}; max L1 among gapped comps',max((max(k[0]) for k,v in rep.items() if v),default=None),
              '; min L1 among clean comps',min((max(k[0]) for k,v in rep.items() if not v),default=None))
        for k,v in sorted(rep.items(),key=lambda kv:-len(kv[1]))[:6]:
            if v: print('  mod',k,'kappa',round(l-max(k[0]),3),'#bad',len(v),'e.g.',v[:3])
        import pickle; pickle.dump(rep,open(f'/tmp/claude-0/-home-user-Artical/095940f3-7e32-54a2-ad18-2669777b3630/scratchpad/explore/y10b_{t}_{h}.pkl','wb'))
