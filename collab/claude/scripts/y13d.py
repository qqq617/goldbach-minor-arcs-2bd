# Y13: two-sided scan of the true C3 structure  N = (a*c)*j + (e*b)*k,  j,k free smooth.
#  W-side: a rigid arbitrary (alpha in (1/16,1/4]), c = mu_{>U}*Lambda_{>K} (HB: smooth pieces + dust), j smooth, |w|=omega=alpha+gamma, J=1-omega
#  V-side: e rigid arbitrary (eta), b prime (HB: smooth pieces + dust), k smooth, |v|=l=t+eta, |k|=1-l
#  wv > n  <=>  omega > 1-l.
# Option A: modulus e*b (level l), sequence a*c*j.   Option B: modulus a*c (level omega), sequence e*b*k.
# Tools per option (modulus M = (rigid special piece r0, smooth pieces Ls, dust f), level L; sequence = smooth S, rigid R, dust s):
#  BV  (L<=1/2), DET (Bettin-Chandee Cor.1, both sides arbitrary), BOX/SWAP/WIN/PII (main-type, l = longest smooth modulus piece),
#  POLY (Polymath P1/P2/PII), LICH (Lichtman Prop 5.2), T2/T3.
# NOT used: Maynard Thm 1.1 (stated for primes; transfer to these components is task D4/D12).
import sys, functools, itertools
sys.path.insert(0,'.')
from y3core import ok as wok
from lich import feasible
E=1e-9
@functools.lru_cache(None)
def Wd(kap,D):
    g=[i/500 for i in range(1,350) if wok(kap,D,i/500)]
    return max(g) if g else -1
def subsums(p):
    s={0.0}
    for x in p: s|={round(y+x,6) for y in s}
    return sorted(s)
def det(o,l):
    # codex/016 (3): keep the whole Poisson frequency block in Bettin-Chandee Thm 1
    m=max(o,l)
    return (0.85*(o+l)+m/4<1-E) or (3/20+0.7*(o+l)+m/4<1-E and 7/8*(o+l)+m/8<1-E)
# DET2: Bettin-Chandee with the smooth variables m1,m2 chosen as the LONGEST smooth factor on each side
# (default det() uses m1=j, m2=k).  n-lengths are 1-Sw and 1-Sv.
def det2(Sw,Sv):
    x,y=1-Sw,1-Sv
    return det(x,y)
# Polymath delta (y6cont) with special rigid piece h
def S_int(h,Ls,f):
    out=[]
    for k in range(len(Ls)+1):
        for c in itertools.combinations(range(len(Ls)),k):
            base=sum(Ls[i] for i in c)
            for eh in (0,h): out.append((base+eh,base+eh+f,eh))
    return out
def pdelta(N,l,fl,hu,h):
    H=max(0.0,2*l-1); best=-1
    if N<=1-l+1e-12:
        best=max(best,(5*N-27*l+12)/15)
        if fl>=H-1e-12 or (not hu and h>=H): best=max(best,(4*N-28*l+13)/16)
    if N>=1-l-1e-12: best=max(best,(18-34*l)/14)
    return best
def polyN(N,l,h,Ls,f):
    for lo,hi,eh in S_int(h,Ls,f):
        if lo>N+1e-12: continue
        r=min(hi,N); d=pdelta(N,l,f-(r-lo),eh>0,h)
        if d>=0 and N-r<=d+1e-12: return True
    return False
NG=[i/100 for i in range(1,51)]
@functools.lru_cache(None)
def flexset(L,h,Ls,f):
    return frozenset(N for N in NG if polyN(N,L,h,list(Ls),f) or (N<=0.34 and feasible(N,[h]+list(Ls),f,step=0.02)))
def tools(L,h,Ls,f,S,R,s):
    # modulus level L = h+sum(Ls)+f ; sequence smooth S, rigid R, dust s
    if L<=0.5+E: return 'BV'
    # NB: near-balanced convolution (Fouvry-Radziwill Thm 1.1, residue up to X; codex/021), absolute values over
    # moduli, so the modulus needs no structure.  Need a sequence subproduct T (containing a smooth piece, so
    # Siegel-Walfisz) of length nu with  L < nu < (23L+17)/56  [FR]  or  L < nu < (17+L)/34  [Wright II, conditional].
    if NB:
        hi=(17+L)/34 if NB=='wright' else (23*L+17)/56
        if hi>L+NBM:
            pcs=[(x,True) for x in S]+[(x,False) for x in R]
            for msk in range(1,1<<len(pcs)):
                sub=[pcs[i] for i in range(len(pcs)) if msk>>i&1]
                if not any(f for _,f in sub): continue
                x=sum(v for v,_ in sub)
                if x+s>L+NBM and x<hi-NBM: return 'NB'
    S=sorted(S,reverse=True); allp=S+R; ss=subsums(allp)
    if Ls:
        L1=max(Ls); kap=L-L1; D=min(L1,1-L)
        if len(S)>=2 and (1-S[0]-S[1])+kap<0.5-E: return 'BOX'
        if S and S[0]>=1/3+2*kap/3: return 'SWAP'
        W=Wd(round(kap,3),round(D,3))
        if any(x<=W+E and x+s>kap+E for x in ss): return 'WIN'
        if 17*kap<1:
            lo=0.5-kap; hi=(1-kap)/2+(1-17*kap)/14-E
            if any(x<=hi and x+s>=lo for x in ss): return 'PII'
    if S and S[0]>=L: return 'T3'
    # T3HB: Heath-Brown (1986) d3 in APs to an individual modulus, level 1/2+1/82 of the d3-length, uniform in the
    # residue; three smooth sequence pieces, the rest of the sequence is a multiplier summed trivially.
    if T3HB and len(S)>=3 and L<TH3*(S[0]+S[1]+S[2])-E: return 'T3HB'
    if len(S)>=2 and (L<=2/3-(1-S[0]-S[1]) or (T2NEW and L<2*(S[0]+S[1])/3-E)): return 'T2'
    g=flexset(round(L,4),h,tuple(Ls),f)
    for x in ss:
        for N in g:
            if (x-E<=N<=x+s+E) or (1-x-s-E<=N<=1-x+E): return 'FLEX'
    return None
def parts(n,mx,k):
    if n==0: yield []; return
    if k==0: return
    for x in range(min(n,mx),0,-1):
        for r in parts(n-x,x,k-1): yield [x]+r
def comps(total,step,maxk=3):
    n=round(total/step+1e-9); out=[]
    for d in (0,1):
        if n-d<0: continue
        for pr in parts(n-d,n,maxk): out.append(([x*step for x in pr],d*step))
    return out
DET2=True
NB='fr'
NBM=0.0005
T3HB=True
TH3=0.5+1/82
T2NEW=True
cnt={}
def run(t,eta,step=0.02):
    l=t+eta; res={}
    bcomps=comps(t,step)
    for oi in range(1,round(1/step)):
        om=oi*step
        if om<=1-l+E: continue
        if det(om,l): res[om]=('DET',0,0); continue
        if om<=0.5+E: res[om]=('B-BV',0,0); continue
        bad=tot=0
        for ai in range(round(1/16/step)+1,round(0.25/step)+1):
            al=ai*step; ga=om-al
            if ga<0.06-E: continue
            for cs,cd in comps(ga,step):
                for bs,bd in bcomps:
                    tot+=1
                    if DET2 and det2(max(cs+[1-om]),max(bs+[1-l])):
                        cnt['DET2']=cnt.get('DET2',0)+1; continue
                    A=tools(l,eta,tuple(bs),bd,cs+[1-om],[al],cd)            # modulus e*b ; sequence a*c*j
                    if A: continue
                    B=tools(om,al,tuple(cs),cd,bs+[1-l],[eta],bd)            # modulus a*c ; sequence e*b*k
                    if B: continue
                    bad+=1
        res[om]=('scan',bad,tot)
    return res
if __name__=='__main__':
    t,eta=map(float,sys.argv[1].split(','))
    if len(sys.argv)>2 and sys.argv[2]=='nodet2': DET2=False
    r=run(t,eta)
    print('DET2 hits',cnt)
    print(f't={t} eta={eta} level={t+eta:.4f}')
    for om,(k,b,tt) in sorted(r.items()):
        print(f'   omega={om:.2f} J={1-om:.2f}: {k} {"" if k!="scan" else f"uncovered {b}/{tt}"}',flush=True)
