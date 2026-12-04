# Y15: y14 + the true weight on a.  lambda_N(a) = sum_{c|a, c>U} mu(c) = -(mu_{<=U} * 1)(a) for a>U,
# so a = r * a'  with r <= U = N^{1/16} (arbitrary, mu) and a' SMOOTH of length alpha - |r|.
# W side:  rigid r in [0,1/16],  smooth pieces  c-pieces + [j] + [a'].
import sys
sys.path.insert(0,'.')
from y13d import tools, comps, det, det2, E
from y14 import side_options
cnt={}
RS=(0.0,0.02,0.04,0.0625)
def covered(om,l,eta,al,r,cs,cd,bs,bd):
    ap=round(al-r,6)
    Wsm=sorted(cs+[1-om]+([ap] if ap>1e-9 else []),reverse=True)
    Vsm=sorted(bs+[1-l],reverse=True)
    if det2(max(Wsm),max(Vsm)): return 'DET2'
    Wr=[r] if r>0 else []
    Vr=[eta] if eta>0 else []
    for (L,h,Ls,f) in side_options(eta,Vsm,bd):
        ok=tools(round(L,6),h,Ls,f,Wsm,Wr,cd)
        if ok: return ok
    for (L,h,Ls,f) in side_options(r,Wsm,cd):
        ok=tools(round(L,6),h,Ls,f,Vsm,Vr,bd)
        if ok: return ok
    return None
def run(t,eta,step=0.02,oms=None):
    l=t+eta; res={}
    bcomps=comps(t,step)
    for oi in range(1,round(1/step)):
        om=oi*step
        if oms and round(om,2) not in oms: continue
        if om<=1-l+E: continue
        if det(om,l) or om<=0.5+E: continue
        bad=tot=0
        for ai in range(round(1/16/step)+1,round(0.25/step)+1):
            al=ai*step; ga=om-al
            if ga<0.06-E: continue
            for cs,cd in comps(ga,step):
                for bs,bd in bcomps:
                    tot+=1
                    worst=None
                    for r in RS:
                        if r>al: continue
                        ok=covered(om,l,eta,al,r,cs,cd,bs,bd)
                        if not ok: worst=r; break
                        cnt[ok]=cnt.get(ok,0)+1
                    if worst is not None:
                        bad+=1
                        if bad<=2: print('   gap om',om,'a',al,'r',worst,'c',cs,cd,'b',bs,bd,flush=True)
        res[om]=(bad,tot)
        print(f'   omega={om:.2f}: uncovered {bad}/{tot}',flush=True)
    return res
if __name__=='__main__':
    t,eta=map(float,sys.argv[1].split(','))
    oms=None
    if len(sys.argv)>2: oms=set(float(x) for x in sys.argv[2].split(','))
    print(f't={t} eta={eta} level={t+eta:.4f}',flush=True)
    r=run(t,eta,oms=oms)
    b=sum(v[0] for v in r.values()); T=sum(v[1] for v in r.values())
    print('TOTAL uncovered',b,T,f'{100*b/max(T,1):.3f}%'); print('tools',cnt)
