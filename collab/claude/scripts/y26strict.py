# Y26: coverage using ONLY estimates that are transferred to the original rows on paper:
#   EN/DM/DM2/DM3/DM4 with switched variables (D20,D21,D24,D25,D27 + D23 transfer),
#   DET with original j,k (I5 / codex/016) and DET2 (longest smooth pieces, via D23),
#   FOUR: four independent smooth lengths (two per side) summing to > 3/2 (D28).
# Untransferred tools (BV-switched, BOX via modulus pieces, SWAP, WIN, PII, FLEX, T2, T3, T3HB, NB) are NOT used.
import sys
sys.path.insert(0,'.')
import y22, y15
from y13d import det, det2, comps
STAT={}
def strict(om,l,eta,al,r,cs,cd,bs,bd):
    ap=round(al-r,6)
    Wsm=sorted(cs+[1-om]+([ap] if ap>1e-9 else []),reverse=True)
    Vsm=sorted(bs+[1-l],reverse=True)
    if det(om,l) or det2(Wsm[0],Vsm[0]): return 'DET'
    if len(Wsm)>=2 and len(Vsm)>=2 and Wsm[0]+Wsm[1]+Vsm[0]+Vsm[1]>1.5+1e-6: return 'FOUR'
    return y22.energy(om,l,eta,al,r,cs,cd,bs,bd)
def run(t,eta,oms,step=0.02):
    l=t+eta; res={}
    bcomps=comps(t,step)
    for om in oms:
        bad=tot=0
        for ai in range(round(1/16/step)+1,round(0.25/step)+1):
            al=ai*step; ga=om-al
            if ga<0.06-1e-9: continue
            for cs,cd in comps(ga,step):
                for bs,bd in bcomps:
                    tot+=1
                    for r in y15.RS:
                        if r>al: continue
                        ok=strict(om,l,eta,al,r,cs,cd,bs,bd)
                        if not ok: bad+=1; break
                        STAT[ok]=STAT.get(ok,0)+1
        res[om]=(bad,tot)
        print(f'  l={l:.4f} omega={om:.2f}: uncovered {bad}/{tot} = {100*bad/tot:.2f}%',flush=True)
    return res
if __name__=='__main__':
    t,eta=map(float,sys.argv[1].split(','))
    oms=[float(x) for x in sys.argv[2].split(',')]
    run(t,eta,oms); print(STAT)
