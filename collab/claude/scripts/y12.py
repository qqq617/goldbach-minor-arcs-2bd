# Y12: rescan with the TRUE C3 structure (codex/004, codex/002 H2):
#   N = w*j + v*k,  w = a*c (sequence side), v = d*b (modulus side, b prime ~ x^t, d = e ~ x^eta), j,k free smooth.
#   sequence pieces: j smooth (size J), a rigid arbitrary (1/16 < alpha <= 1/4), c = mu_{>U} * Lambda_{>K}: smooth pieces + dust.
# Extra tools vs y10b:
#   MAY  Maynard I Thm 1.1 (absolute values, q1=e, q2=p): eta+2t<1, 12eta+7t<4, 20eta+19t<10 (uniformity in residue: D4)
#   DET  Bettin-Chandee Cor.1 determinant equation, arbitrary w,v:  0.85*(omega+nu) + max(omega,nu)/4 < 1
# run from collab/claude/scripts
import sys, functools, itertools
sys.path.insert(0,'.')
from y10b import Wd, subsums, flexset, parts, mod_shapes, E
from swap import orig, swapped
def maynard(t,h): return h+2*t<1 and 12*h+7*t<4 and 20*h+19*t<10
def det(omega,nu): return 0.85*(omega+nu)+max(omega,nu)/4<1-E
def covered(t,h,Ls,f,J,alpha,cs,sig):
    l=t+h
    if l<=0.5: return 'BV'
    if maynard(t,h): return 'MAY'
    if det(1-J,l): return 'DET'
    smooth=sorted([J]+cs,reverse=True); rigid=[alpha]
    allp=smooth+rigid
    # main-type tools with l=L1
    if Ls:
        L1=max(Ls); kap=l-L1; D=min(L1,1-l)
        if len(smooth)>=2 and (1-smooth[0]-smooth[1])+kap<0.5-E: return 'BOX'
        if smooth[0]>=1/3+2*kap/3: return 'SWAP'
        W=Wd(round(kap,4),round(D,4)); ss=subsums(allp)
        if any(s<=W+E and s+sig>kap+E for s in ss): return 'WIN'
        if 17*kap<1:
            lo=0.5-kap; hi=(1-kap)/2+(1-17*kap)/14-E
            if any(s<=hi and s+sig>=lo for s in ss): return 'PII'
    good=flexset(t,h,tuple(Ls),f); ss=subsums(allp)
    for s in ss:
        for N in good:
            if (s-E<=N<=s+sig+E) or (1-s-sig-E<=N<=1-s+E): return 'FLEX'
    # classical (orig needs smooth list; rigid a counted as non-smooth by passing it only via subsums is not supported -> conservative: skip T2/T3 use of a)
    if smooth[0]>=l: return 'T3'
    if len(smooth)>=2 and l<=2/3-(1-smooth[0]-smooth[1]): return 'T2'
    return None
def seqs(step=0.02):
    n=round(1/step)
    for ai in range(4,13):           # alpha in [0.08,0.24]
        for Ji in range(1,n-ai):
            rem=n-ai-Ji
            for d in range(0,3):
                if rem-d<0: continue
                for pr in parts(rem-d,rem,3):
                    yield Ji*step, ai*step, [x*step for x in pr], d*step
if __name__=='__main__':
    import time
    t,h=map(float,sys.argv[1].split(',')); l=t+h; T0=time.time()
    if l<=0.5 or maynard(t,h):
        print(f't={t} eta={h} level={l:.4f}: whole point covered by', 'BV' if l<=0.5 else 'MAY'); sys.exit()
    S=list(seqs()); rep={}; tags={}
    for Ls,f in mod_shapes(t):
        bad=0
        for J,al,cs,sig in S:
            r=covered(t,h,Ls,f,J,al,cs,sig)
            tags[r]=tags.get(r,0)+1
            if r is None: bad+=1
        rep[(tuple(round(x,2) for x in Ls),f)]=bad
    nb=sum(1 for v in rep.values() if v); tot=sum(rep.values())
    print(f't={t} eta={h} level={l:.4f}: comps with gaps {nb}/{len(rep)}, uncovered pairs {tot}/{len(S)*len(rep)} ({tot/len(S)/len(rep):.1%})  tags {tags}  ({time.time()-T0:.0f}s)')
    for k,v in sorted(rep.items(),key=lambda kv:-kv[1])[:4]: print('   ',k,v)
