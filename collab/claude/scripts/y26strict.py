# Y26: coverage using ONLY estimates that are transferred to the original rows on paper:
#   EN/DM/DM2/DM3/DM4 with switched variables (D20,D21,D24,D25,D27 + D23 transfer),
#   DET with original j,k (I5 / codex/016) and DET2 (longest smooth pieces, via D23),
#   FOUR: four independent smooth lengths (two per side) summing to > 3/2 (D28).
# Untransferred tools (BV-switched, BOX via modulus pieces, SWAP, WIN, PII, FLEX, T2, T3, T3HB, NB) are NOT used.
import sys, itertools
sys.path.insert(0,'.')
import y22, y15
from y13d import det, det2, comps
STAT={}
TWO=False
L52=False
def strict(om,l,eta,al,r,cs,cd,bs,bd):
    ap=round(al-r,6)
    Wsm=sorted(cs+[1-om]+([ap] if ap>1e-9 else []),reverse=True)
    Vsm=sorted(bs+[1-l],reverse=True)
    if det(om,l) or det2(Wsm[0],Vsm[0]): return 'DET'
    if len(Wsm)>=2 and len(Vsm)>=2 and Wsm[0]+Wsm[1]+Vsm[0]+Vsm[1]>1.5+1e-6: return 'FOUR'
    if L52:
        # Lichtman Prop 5.2 with N = rough part of a subproduct of LEFT smooth atoms (claude/035, pending):
        # modulus v = right atoms (b pieces, e, dust) grouped into q1,q2,q3; x = A, a ~ x, theta=7/32.
        th=7/32; mod=[x for x in ([round(sum(bs),6)] if L52=='bwhole' else bs)+[eta,bd] if x>1e-9]; n=len(Wsm)
        nus=set()
        for msk in range(1,1<<n):
            nus.add(round(sum(Wsm[i] for i in range(n) if msk>>i&1),6))
        for nu in nus:
            if nu>=1: continue
            for asg in itertools.product(range(3),repeat=len(mod)):
                q=[0,0,0]
                for x,g in zip(mod,asg): q[g]+=x
                q1,q2,q3=q; m=1e-6
                if q1<nu-m and 2*nu+q2+2*q3<1-m and th+nu+q1+5*q2+2*q3<2-m and 2*th*(nu+q3-q2)+nu+q1+5*q2+2*q3<2-m:
                    return 'L52'
    if TWO:
        # D27 two-smooth elementary bound (codex/029, extended in codex/033): two smooth atoms N,K on one side,
        # modulus = the opposite modulus (length L), absolute values over modulus and cofactor.
        # saving = N+K - 3L/2 - (N-L)_+ - (K-L)_+ > 0
        for S_,L_ in ((Wsm,l),(Vsm,om)):
            for i in range(len(S_)):
                for j in range(i+1,len(S_)):
                    N,K=S_[i],S_[j]
                    if N+K-1.5*L_-max(N-L_,0)-max(K-L_,0)>1e-6: return 'TWO'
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
    TWO=len(sys.argv)>3 and 'two' in sys.argv[3]
    L52=(len(sys.argv)>3 and 'l52' in sys.argv[3]) and ('bwhole' if 'bwhole' in sys.argv[3] else True)
    oms=[float(x) for x in sys.argv[2].split(',')]
    run(t,eta,oms); print(STAT)
